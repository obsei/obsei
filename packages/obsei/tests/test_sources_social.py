import json
import sys
from collections.abc import Callable
from types import SimpleNamespace

import httpx
import jwt
import pytest
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec

from obsei.core.context import Context
from obsei.core.protocols import Source
from obsei.core.record import Record
from obsei.core.registry import Registry
from obsei.sources import register

Handler = Callable[[httpx.Request], httpx.Response]


def build(name: str, config: dict[str, object], handler: Handler) -> Source:
    registry = Registry()
    register(registry)
    context = Context(
        http=httpx.Client(transport=httpx.MockTransport(handler)), salt=b"0123456789abcdef-t"
    )
    return registry.source(name).create(json.loads(json.dumps(config)), context)


def records(source: Source) -> list[Record]:
    return [r for r, _ in source.fetch(None)]


def test_hackernews_stories_and_comments() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.params["numericFilters"] == "created_at_i>0"
        hits = [
            {
                "objectID": "2",
                "comment_text": "<p>Switched to obsei &amp; never looked back</p>",
                "story_id": 1,
                "author": "pg",
                "created_at_i": 1788000100,
            },
            {"objectID": "1", "title": "Show HN: obsei", "author": "x", "created_at_i": 1788000000},
        ]
        return httpx.Response(200, json={"hits": hits, "nbPages": 1})

    result = records(build("hackernews", {"query": "obsei"}, handler))
    assert [r.text for r in result] == ["Show HN: obsei", "Switched to obsei & never looked back"]
    assert result[1].context == {"kind": "comment", "story_id": "1"}


def test_hackernews_one_story_and_its_comments() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.params["tags"] == "(story,comment),story_7"
        assert request.url.params["query"] == ""
        hit = {"objectID": "8", "comment_text": "Same here", "story_id": 7, "created_at_i": 1}
        return httpx.Response(200, json={"hits": [hit], "nbPages": 1})

    (record,) = records(build("hackernews", {"story_id": 7}, handler))
    assert record.source.instance == "story_7"
    with pytest.raises(ValueError, match="query, story_id"):
        build("hackernews", {}, handler)


def test_bluesky_hides_urls_by_default() -> None:
    post = {
        "uri": "at://did:plc:abc/app.bsky.feed.post/3k",
        "author": {"did": "did:plc:abc", "handle": "ana.bsky.social"},
        "record": {"text": "obsei es genial", "createdAt": "2026-09-01T00:00:00Z", "langs": ["es"]},
    }

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.params["lang"] == "es"
        return httpx.Response(200, json={"posts": [post]})

    (hidden,) = records(build("bluesky", {"query": "obsei", "lang": "es"}, handler))
    assert hidden.source.url is None
    assert hidden.lang == "es"
    assert hidden.author is not None
    (shown,) = records(
        build("bluesky", {"query": "obsei", "lang": "es", "include_urls": True}, handler)
    )
    assert shown.source.url == "https://bsky.app/profile/did:plc:abc/post/3k"


def test_youtube_channel_comments(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("YOUTUBE_API_KEY", "k")

    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.params["allThreadsRelatedToChannelId"] == "UC1"
        comment = {
            "id": "c1",
            "snippet": {
                "textOriginal": "Tutorial muito bom",
                "publishedAt": "2026-09-01T00:00:00Z",
                "videoId": "v1",
                "likeCount": 3,
                "authorChannelId": {"value": "UCfan"},
            },
        }
        return httpx.Response(200, json={"items": [{"snippet": {"topLevelComment": comment}}]})

    (comment,) = records(build("youtube", {"channel_id": "UC1"}, handler))
    assert comment.context == {"video_id": "v1", "likes": "3"}
    assert comment.source.url == "https://www.youtube.com/watch?v=v1&lc=c1"


def test_youtube_transcript_source(monkeypatch: pytest.MonkeyPatch) -> None:
    class Snippet:
        def __init__(self, text: str) -> None:
            self.text = text

    class Transcript:
        language = "English"
        language_code = "en"
        is_generated = True

        def __iter__(self):
            return iter([Snippet("Hello"), Snippet("from YouTube")])

    class Api:
        def fetch(self, video_id: str, languages: list[str]) -> Transcript:
            assert video_id == "dQw4w9WgXcQ"
            assert languages == ["en", "de"]
            return Transcript()

    monkeypatch.setitem(
        sys.modules, "youtube_transcript_api", SimpleNamespace(YouTubeTranscriptApi=Api)
    )
    (record,) = records(
        build(
            "youtube_transcripts",
            {"videos": ["https://youtu.be/dQw4w9WgXcQ"], "languages": ["en", "de"]},
            lambda _: httpx.Response(200),
        )
    )
    assert record.text == "Hello\nfrom YouTube"
    assert record.source.type == "youtube_transcripts"
    assert record.source.instance == "dQw4w9WgXcQ"
    assert record.source.url == "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
    assert record.lang == "en"
    assert record.context == {
        "video_id": "dQw4w9WgXcQ",
        "segment_count": "2",
        "is_generated": "true",
        "language_code": "en",
        "language": "English",
    }


def test_youtube_transcript_supports_common_url_forms() -> None:
    from obsei.sources.youtube_transcripts import YouTubeTranscriptSource

    expected = "dQw4w9WgXcQ"
    for value in (
        expected,
        "https://www.youtube.com/watch?v=" + expected,
        "https://youtu.be/" + expected,
        "https://www.youtube.com/shorts/" + expected,
        "https://www.youtube.com/embed/" + expected,
        "https://www.youtube.com/live/" + expected,
    ):
        assert YouTubeTranscriptSource.video_id(value) == expected


def test_youtube_transcript_rejects_invalid_video_url() -> None:
    from obsei.sources.youtube_transcripts import YouTubeTranscriptConfig

    with pytest.raises(ValueError, match="invalid YouTube video ID or URL"):
        YouTubeTranscriptConfig(videos=["https://example.com/not-youtube"])


def test_youtube_transcript_wraps_upstream_errors(monkeypatch: pytest.MonkeyPatch) -> None:
    from obsei.sources.youtube_transcripts import YouTubeTranscriptError

    class Api:
        def fetch(self, *_: object, **__: object) -> object:
            raise RuntimeError("captions are disabled")

    monkeypatch.setitem(
        sys.modules, "youtube_transcript_api", SimpleNamespace(YouTubeTranscriptApi=Api)
    )
    source = build(
        "youtube_transcripts", {"videos": ["dQw4w9WgXcQ"]}, lambda _: httpx.Response(200)
    )
    with pytest.raises(YouTubeTranscriptError, match="captions are disabled"):
        list(source.fetch(None))


def test_youtube_transcript_cursor_skips_already_fetched_video(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    class Api:
        def fetch(self, *_: object, **__: object) -> object:
            raise AssertionError("fetched video should be skipped")

    monkeypatch.setitem(
        sys.modules, "youtube_transcript_api", SimpleNamespace(YouTubeTranscriptApi=Api)
    )
    source = build(
        "youtube_transcripts", {"videos": ["dQw4w9WgXcQ"]}, lambda _: httpx.Response(200)
    )
    assert list(source.fetch({"dQw4w9WgXcQ": "fetched"})) == []


def test_youtube_needs_a_target() -> None:
    with pytest.raises(ValueError, match="video_ids or channel_id"):
        build("youtube", {}, lambda _: httpx.Response(200))


def test_appstoreconnect_signs_es256(monkeypatch: pytest.MonkeyPatch) -> None:
    key = ec.generate_private_key(ec.SECP256R1())
    pem = key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ).decode()
    monkeypatch.setenv("ASC_KEY", pem)
    monkeypatch.setenv("ASC_ISSUER_ID", "issuer")
    monkeypatch.setenv("ASC_KEY_ID", "KEY123")

    def handler(request: httpx.Request) -> httpx.Response:
        token = request.headers["Authorization"].removeprefix("Bearer ")
        claims = jwt.decode(
            token, key.public_key(), algorithms=["ES256"], audience="appstoreconnect-v1"
        )
        assert claims["iss"] == "issuer"
        assert jwt.get_unverified_header(token)["kid"] == "KEY123"
        assert request.url.params["filter[territory]"] == "DEU,JPN"
        review = {
            "id": "r1",
            "attributes": {
                "rating": 2,
                "title": "Zu langsam",
                "body": "Seit dem Update sehr langsam.",
                "reviewerNickname": "max",
                "createdDate": "2026-09-01T10:00:00-07:00",
                "territory": "DEU",
            },
        }
        return httpx.Response(200, json={"data": [review], "links": {}})

    config: dict[str, object] = {
        "app_id": "123",
        "private_key_env": "ASC_KEY",
        "territories": ["DEU", "JPN"],
    }
    (review,) = records(build("appstoreconnect", config, handler))
    assert review.text == "Zu langsam\n\nSeit dem Update sehr langsam."
    assert review.context == {"territory": "DEU", "title": "Zu langsam"}
    assert review.rating == 2.0
