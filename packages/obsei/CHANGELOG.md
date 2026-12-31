# Changelog

## [1.1.2](https://github.com/obsei/obsei/compare/v1.1.1...v1.1.2) (2026-12-31)


### Bug Fixes

* leave temperature out for OpenAI reasoning models ([#494](https://github.com/obsei/obsei/issues/494)) ([cd3e51c](https://github.com/obsei/obsei/commit/cd3e51cdc382ee936a81c5d4387efbae75d63f8a))
* **package:** mark obsei Production/Stable and say installs need Python 3.11 ([#480](https://github.com/obsei/obsei/issues/480)) ([392e182](https://github.com/obsei/obsei/commit/392e182a58af76f82a8c9238264f2ccc9f31b693))
* update dependencies for the opentelemetry-api CVE and reject deeply nested YAML ([#516](https://github.com/obsei/obsei/issues/516)) ([e7afdd2](https://github.com/obsei/obsei/commit/e7afdd26a623ad6523e473ad9deda7ab217bdeab))

## [1.1.1](https://github.com/obsei/obsei/compare/v1.1.0...v1.1.1) (2026-10-17)


### Bug Fixes

* **models:** download only the PyTorch weights of the local classifier ([#473](https://github.com/obsei/obsei/issues/473)) ([6278e2a](https://github.com/obsei/obsei/commit/6278e2ab740dc7de968bd1f4433c957719486117))


### Documentation

* one description everywhere, and a headline about customers ([#475](https://github.com/obsei/obsei/issues/475)) ([b2f9a5a](https://github.com/obsei/obsei/commit/b2f9a5a46acbc3e06fb5e34865a9ecd9a6fd568b))

## [1.1.0](https://github.com/obsei/obsei/compare/v1.0.1...v1.1.0) (2026-10-15)


### Features

* **demo:** label the demo with the local default model ([#468](https://github.com/obsei/obsei/issues/468)) ([413de37](https://github.com/obsei/obsei/commit/413de374f2f234113e72a299fb8b835967eba131))


### Bug Fixes

* **github:** drop issue-template boilerplate so themes see what users wrote ([#466](https://github.com/obsei/obsei/issues/466)) ([13a1708](https://github.com/obsei/obsei/commit/13a1708d920dc689c5fe9a6809ac590c45948ecf))
* **themes:** keyword labels from distinctive words, without stopwords ([#467](https://github.com/obsei/obsei/issues/467)) ([ce4d1d4](https://github.com/obsei/obsei/commit/ce4d1d47d2e51c163e9a781df92d2d88df703aa9))


### Performance Improvements

* **classify:** run the local classifier on the GPU when there is one, and cap long inputs ([#469](https://github.com/obsei/obsei/issues/469)) ([1f8d973](https://github.com/obsei/obsei/commit/1f8d97397ac33c717e65d9a36e051471738cdeed))


### Documentation

* claim only what ships, and say how the AI tool plugins install ([#461](https://github.com/obsei/obsei/issues/461)) ([87a0208](https://github.com/obsei/obsei/commit/87a0208a2107b490c28a285f73f0464477c6f10a))

## [1.0.1](https://github.com/obsei/obsei/compare/v1.0.0...v1.0.1) (2026-10-15)


### Bug Fixes

* **cli:** say when audit, approvals and alerts are empty, and drop pre-release install pins ([#449](https://github.com/obsei/obsei/issues/449)) ([c2a92aa](https://github.com/obsei/obsei/commit/c2a92aa7f604d20eadb1980c2edfb34f7d7763c4))
* **cli:** show the extra names in init, demo and models download help ([#458](https://github.com/obsei/obsei/issues/458)) ([36a6760](https://github.com/obsei/obsei/commit/36a6760092d2197e809a1c0c516b551bc26fcc4a))

## [1.0.0](https://github.com/obsei/obsei/compare/v1.0.0-rc.5...v1.0.0) (2026-10-15)


### Features

* **config:** guided setup with obsei add, obsei check and an integration catalog ([#444](https://github.com/obsei/obsei/issues/444)) ([8e2dbf4](https://github.com/obsei/obsei/commit/8e2dbf49758bfe09fe6b628e0590029a89776265))


### Bug Fixes

* **appstore:** read Apple's XML review feed, since the JSON feed comes back empty ([#443](https://github.com/obsei/obsei/issues/443)) ([ee4c6e3](https://github.com/obsei/obsei/commit/ee4c6e35095d8c6a45d33caaa0716b13cd5abea2))
* **appstore:** try other spellings of Apple's review feed, and skip the live check during outages ([#448](https://github.com/obsei/obsei/issues/448)) ([1f19195](https://github.com/obsei/obsei/commit/1f1919599835feb4232604126c8798e1107ecd3c))

## [1.0.0-rc.5](https://github.com/obsei/obsei/compare/v1.0.0-rc.4...v1.0.0-rc.5) (2026-10-15)


### Features

* **alerts:** theme spikes, new themes, digests and health alerts ([#433](https://github.com/obsei/obsei/issues/433)) ([ddcd970](https://github.com/obsei/obsei/commit/ddcd970628ec27f4a7c27528104476cdaaba071f))
* **cli:** a first five minutes that shows value ([#434](https://github.com/obsei/obsei/issues/434)) ([98a10a1](https://github.com/obsei/obsei/commit/98a10a1907908e155002d79834d9dda94e2b1141))
* **eval:** obsei eval, reprocess and corrections ([#436](https://github.com/obsei/obsei/issues/436)) ([ad1baa3](https://github.com/obsei/obsei/commit/ad1baa31ee182c5393ff4a76ffba6388db044a2d))
* **integrations:** obsei for Claude, Codex, Copilot, Cursor, Gemini and other AI tools ([#431](https://github.com/obsei/obsei/issues/431)) ([c9044c7](https://github.com/obsei/obsei/commit/c9044c780b573b98a791dfdfc4b5f2d9271701e5))
* **mcp:** mark customer text as untrusted and queue agent writes for approval ([#437](https://github.com/obsei/obsei/issues/437)) ([7e66d34](https://github.com/obsei/obsei/commit/7e66d346fb660daac003027130829f424920715c))


### Bug Fixes

* **config:** report YAML that PyYAML cannot decode as a config error ([#432](https://github.com/obsei/obsei/issues/432)) ([468de17](https://github.com/obsei/obsei/commit/468de17ed14625195dc87f2e0a1d4891b6145e9d))

## [1.0.0-rc.4](https://github.com/obsei/obsei/compare/v1.0.0-rc.3...v1.0.0-rc.4) (2026-10-14)


### Features

* **classify:** run the default classifier in process ([#424](https://github.com/obsei/obsei/issues/424)) ([3c45adf](https://github.com/obsei/obsei/commit/3c45adfcd0cd6652f8d4d0da077eca673ba98a59))
* **sinks:** signed event webhooks with retries, and a notify sink ([#423](https://github.com/obsei/obsei/issues/423)) ([5d14ecd](https://github.com/obsei/obsei/commit/5d14ecda4fd8bfda64e95a706958cd813e2286ac))


### Bug Fixes

* **studio:** measure graph label height so labels never touch ([#425](https://github.com/obsei/obsei/issues/425)) ([1cfb6c2](https://github.com/obsei/obsei/commit/1cfb6c2c8d49f77e382356761d56db751b3c3fd2))
* **teams:** accept the full routing conditions in when ([#419](https://github.com/obsei/obsei/issues/419)) ([b023999](https://github.com/obsei/obsei/commit/b02399946a8994f372e899e0a33bb246fc623ef7))


### Documentation

* positioning, docs for coding agents, governance and docker compose ([#421](https://github.com/obsei/obsei/issues/421)) ([2357581](https://github.com/obsei/obsei/commit/2357581e9a5eb78dbc27c471aabaebef2a816051))

## [1.0.0-rc.3](https://github.com/obsei/obsei/compare/v1.0.0-rc.2...v1.0.0-rc.3) (2026-10-04)


### Bug Fixes

* **cli:** install DuckDB's encryption extension in obsei init and point / at Studio ([#412](https://github.com/obsei/obsei/issues/412)) ([0ef6323](https://github.com/obsei/obsei/commit/0ef63239f45ac78b7f128e34c7f7011147a2e69b))

## [1.0.0-rc.2](https://github.com/obsei/obsei/compare/v1.0.0-rc.1...v1.0.0-rc.2) (2026-10-04)


### Bug Fixes

* **serve:** sign webhook timestamps and refuse replays outside a five-minute window ([#406](https://github.com/obsei/obsei/issues/406)) ([b21a415](https://github.com/obsei/obsei/commit/b21a415e3ee766ca4e332d080f077ae9eba00962))


### Documentation

* point installs at 1.0.0rc1 and document decision models and routing everywhere ([#401](https://github.com/obsei/obsei/issues/401)) ([96f6b23](https://github.com/obsei/obsei/commit/96f6b233820bfc35c439ba9c69af46953de7bdd8))

## [1.0.0-rc.1](https://github.com/obsei/obsei/compare/v1.0.0-alpha.1...v1.0.0-rc.1) (2026-10-04)


### Features

* **blog:** add blog.obsei.com with the first post, and SEO across the sites ([#397](https://github.com/obsei/obsei/issues/397)) ([f98dfc0](https://github.com/obsei/obsei/commit/f98dfc046b1199c3550e331fc21657555d4e3a1c))
* brand the website, docs and Studio with the logo colours ([#373](https://github.com/obsei/obsei/issues/373)) ([a3e96ca](https://github.com/obsei/obsei/commit/a3e96ca61e1db722218f535e3dc1585b2bc05abf))
* decision models for classify, a filter enricher and an ask grounding judge ([#393](https://github.com/obsei/obsei/issues/393)) ([5896826](https://github.com/obsei/obsei/commit/58968265f8a3014024379b367d9c0675d7e4778f))
* **demo:** stable theme labels, a clearer demo story and a multilingual demo option ([#385](https://github.com/obsei/obsei/issues/385)) ([d916cde](https://github.com/obsei/obsei/commit/d916cde3dddd874cbce9665acf10a45f16168dba))
* ordered routes and richer conditions on decision-model outputs ([#395](https://github.com/obsei/obsei/issues/395)) ([a2f030d](https://github.com/obsei/obsei/commit/a2f030df7a577065c432b15cec10744f8f656fb6))
* **studio:** privacy, decisions and trends panels with a demo that shows them off ([#396](https://github.com/obsei/obsei/issues/396)) ([4f67c4b](https://github.com/obsei/obsei/commit/4f67c4baa609dd214f11903510fa8bdb22fe5275))


### Bug Fixes

* build the image from uv.lock, normalise the version and tighten plugin pins ([#380](https://github.com/obsei/obsei/issues/380)) ([e39bfa0](https://github.com/obsei/obsei/commit/e39bfa04656d9dd88779751a8795c602658988ab))
* close privacy and egress gaps found in the 1.0.0a1 review ([#383](https://github.com/obsei/obsei/issues/383)) ([7cea91d](https://github.com/obsei/obsei/commit/7cea91d2e73ce838ea2f3c35d71906f1ce5f9a44))
* isolate pipeline failures and keep the store lock off network calls ([#382](https://github.com/obsei/obsei/issues/382)) ([3e5e721](https://github.com/obsei/obsei/commit/3e5e721dbafb1e397e7dd54ea413cc260d037063))
* **studio:** compute theme summaries once per snapshot ([#399](https://github.com/obsei/obsei/issues/399)) ([aaa6bed](https://github.com/obsei/obsei/commit/aaa6bed10106f3a024d19e7bd946f9a2abfa0901))
* **studio:** harden Studio and fix live-mode UX, with browser tests ([#381](https://github.com/obsei/obsei/issues/381)) ([6b7a790](https://github.com/obsei/obsei/commit/6b7a790db909c32298c4bdd663c7c56347b2f89d))


### Documentation

* add an examples gallery, REST recipes and HTML text support ([#387](https://github.com/obsei/obsei/issues/387)) ([de029a2](https://github.com/obsei/obsei/commit/de029a20703bdc4344044264acc99df0aece3b26))
* fix installation, Docker and reference docs found in the 1.0.0a1 review ([#379](https://github.com/obsei/obsei/issues/379)) ([5855aab](https://github.com/obsei/obsei/commit/5855aabaed4de5cdc85ccbe193db891b493f3105))

## [1.0.0-alpha.1](https://github.com/obsei/obsei/compare/v0.0.15...v1.0.0-alpha.1) (2026-10-04)


### Features

* add encrypted DuckDB feedback store ([#358](https://github.com/obsei/obsei/issues/358)) ([28251bd](https://github.com/obsei/obsei/commit/28251bdc969e733aee395259aaf04be125c16182))
* add local multilingual embeddings for themes ([#371](https://github.com/obsei/obsei/issues/371)) ([1245c40](https://github.com/obsei/obsei/commit/1245c400013f9b6945892f635784b68f3912f372))
* add optional person-name redaction ([#368](https://github.com/obsei/obsei/issues/368)) ([549d5f5](https://github.com/obsei/obsei/commit/549d5f5eb8325e911d7198d1d1654f21720e99c4))
* add role-based access and SSO proxy support to obsei serve ([#372](https://github.com/obsei/obsei/issues/372)) ([0061924](https://github.com/obsei/obsei/commit/0061924266dd6eca941b3d721481f0194fd6e451))
* phase 0.1 private core (1.0.0a1) ([#359](https://github.com/obsei/obsei/issues/359)) ([f94a15c](https://github.com/obsei/obsei/commit/f94a15cb1249e06153a4e731def20b88eb12abdb))
* phase 0.2 MCP and Claude plugin (1.0.0a2) ([#360](https://github.com/obsei/obsei/issues/360)) ([5eb50bb](https://github.com/obsei/obsei/commit/5eb50bb1f77e7a2609180040d6ec215e867a8ed9))
* phase 0.3 enterprise bring-your-own (1.0.0b1) ([#361](https://github.com/obsei/obsei/issues/361)) ([0d3aa49](https://github.com/obsei/obsei/commit/0d3aa4988a22571b762255307602ba474ce4197c))
* phase 0.4 themes and Studio (1.0.0rc1) ([#362](https://github.com/obsei/obsei/issues/362)) ([df3b172](https://github.com/obsei/obsei/commit/df3b17216e5bf47326087c501b24b4790741678a))
* schedule pipelines in obsei serve and isolate pipeline failures ([#365](https://github.com/obsei/obsei/issues/365)) ([4df012f](https://github.com/obsei/obsei/commit/4df012f2a5d9f56379f549265b12e3fcdd44cc9e))
* start the obsei rebuild with new core skeleton and automation ([#354](https://github.com/obsei/obsei/issues/354)) ([55eae7d](https://github.com/obsei/obsei/commit/55eae7d297c473930e5c03796c32d8ac05c35c13))


### Bug Fixes

* release the exact pre-release version ([#364](https://github.com/obsei/obsei/issues/364)) ([d325377](https://github.com/obsei/obsei/commit/d32537722bfaa9231535be136414e1a4e30ea56c))
