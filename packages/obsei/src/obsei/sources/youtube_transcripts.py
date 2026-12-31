"""YouTube video transcripts, using the optional youtube-transcript-api package."""

from __future__ import annotations

import importlib
import re
from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any, ClassVar
from urllib.parse import parse_qs, urlparse

from pydantic import BaseModel, ConfigDict, Field, model_validator

from obsei.core.context import Context
from obsei.core.protocols import Cursor
from obsei.core.record import Record, SourceRef

_VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


class YouTubeTranscriptConfig(BaseModel):
    """Videos to transcribe and preferred transcript languages."""

    model_config = ConfigDict(extra="forbid")

    videos: list[str] = Field(
        min_length=1,
        description="YouTube video IDs or URLs (watch, youtu.be, Shorts, embed, or live).",
    )
    languages: list[str] = Field(
        default_factory=lambda: ["en"],
        min_length=1,
        description="Preferred language codes, in priority order (for example ['en', 'de']).",
    )

    @model_validator(mode="after")
    def _validate_videos(self) -> YouTubeTranscriptConfig:
        normalized = [YouTubeTranscriptSource.video_id(value) for value in self.videos]
        if len(set(normalized)) != len(normalized):
            raise ValueError("videos must not contain duplicate video IDs")
        return self


class YouTubeTranscriptError(RuntimeError):
    """A transcript could not be loaded or converted into an Obsei record."""


class YouTubeTranscriptSource:
    name: ClassVar[str] = "youtube_transcripts"

    def __init__(self, config: YouTubeTranscriptConfig, ctx: Context) -> None:
        self.config = config
        self.ctx = ctx

    @staticmethod
    def video_id(value: str) -> str:
        """Accept a raw ID or common YouTube URL forms and return its video ID."""
        value = value.strip()
        if _VIDEO_ID.fullmatch(value):
            return value
        parsed = urlparse(value if "://" in value else f"https://{value}")
        host = (parsed.hostname or "").lower()
        video_id: str | None = None
        if host in {"youtu.be", "www.youtu.be"}:
            video_id = parsed.path.strip("/").split("/")[0]
        elif host == "youtube.com" or host.endswith(".youtube.com"):
            if parsed.path == "/watch":
                video_id = parse_qs(parsed.query).get("v", [None])[0]
            else:
                parts = [part for part in parsed.path.split("/") if part]
                if len(parts) >= 2 and parts[0] in {"shorts", "embed", "live"}:
                    video_id = parts[1]
        if not video_id or not _VIDEO_ID.fullmatch(video_id):
            raise ValueError(f"invalid YouTube video ID or URL: {value!r}")
        return video_id

    @staticmethod
    def _api() -> Any:
        try:
            module = importlib.import_module("youtube_transcript_api")
        except ImportError as ex:
            raise YouTubeTranscriptError(
                "YouTube transcripts require the optional dependency; install obsei[youtube]"
            ) from ex
        return module.YouTubeTranscriptApi()

    def fetch(self, cursor: Cursor | None) -> Iterator[tuple[Record, Cursor]]:
        state: Cursor = dict(cursor or {})
        pending = [
            video_id
            for video_id in (self.video_id(value) for value in self.config.videos)
            if state.get(video_id) != "fetched"
        ]
        if not pending:
            return
        api = self._api()
        for video_id in pending:
            try:
                transcript = api.fetch(video_id, languages=self.config.languages)
            except Exception as ex:
                raise YouTubeTranscriptError(
                    f"could not fetch transcript for YouTube video {video_id}: {ex}"
                ) from ex

            snippets = list(transcript)
            text = "\n".join(
                snippet.text.strip() for snippet in snippets if snippet.text.strip()
            )
            if not text:
                raise YouTubeTranscriptError(
                    f"YouTube video {video_id} returned an empty transcript"
                )

            language_code = str(getattr(transcript, "language_code", "")) or None
            language = str(getattr(transcript, "language", "")) or None
            is_generated = bool(getattr(transcript, "is_generated", False))
            context = {
                "video_id": video_id,
                "segment_count": str(len(snippets)),
                "is_generated": str(is_generated).lower(),
            }
            if language_code:
                context["language_code"] = language_code
            if language:
                context["language"] = language

            record = Record(
                source=SourceRef(
                    type=self.name,
                    instance=video_id,
                    native_id=video_id,
                    url=f"https://www.youtube.com/watch?v={video_id}",
                ),
                text=text,
                # The transcript API does not expose the video's publication date.
                # Use fetch time rather than inventing a publication timestamp.
                created_at=datetime.now(UTC),
                lang=language_code,
                context=context,
            )
            state[video_id] = "fetched"
            yield record, dict(state)
