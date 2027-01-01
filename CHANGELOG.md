# Changelog — AoraFlow Hub

All notable changes to the hub. Newest first. Values and claims follow the project honesty rules: nothing is claimed as published/verified without evidence; pending checks are written as pending.

## 2027-01-02 — Post-merge completion: live verification + test/real separation

### Changed
- PR #7 (`feature/aqool-games`) merged into `main` after owner approval of the Jan-2 execution list (merge commit `e01e94e1eae14cf5ccf010bba9aba8d87188526e`) — GitHub Pages build live the same hour.
- `assets/js/track.js` — appended test-mode separation block: sessions opened with `?test=1` (or `?posthog_test=1`) register a persistent `test_mode` super property, tagging every event in that session (utm_touch, cta_click, newsletter attribution, `game_*`) and excluding it from real-traffic dashboards. Backward compatible; no event shape changes; real sessions are never tagged.
- `dashboard.html` — new "Games lane" section: `game_visit` / `game_play_click` / `game_session_outbound` rows (zero recorded until first PostHog read) + GameMonetize ad-revenue row pending the owner dashboard read.
- `docs/aqool-integration.md` — embed row updated to live-verified with post-merge evidence; new §7 merge & post-merge record.

### Verified post-merge (2027-01-02 ~00:08 Algiers, UTC+1)
- `games/aqool-daily-word.html` HTTP 200, 9,247 bytes; game ID `k1954l1f65wmqe3ohvj5c4j2x3f41p6h` present twice; `data-game` declaration + honest status box present.
- `games/index.html` and hub home: "Play something." Games section live.
- No PostHog test session fired; `game_*` counts stay at documented zero until the first dashboard read.

## 2027-01-02 — Platform expansion: AQOOL Games integration (merged to main via PR #7, 2027-01-02)

### Added
- `games/index.html` — games directory page ("Play something." lane, AoraFlow-brand only).
- `games/aqool-daily-word.html` — AQOOL Daily Word landing page: in-page play button that lazy-loads the original GameMonetize embed, outbound "Open in a new window" link, verified how-to-play facts, Arabic/English language info, HTML5 desktop/mobile device info, integration-status disclosure box, no-children-data privacy note.
- `docs/aqool-integration.md` — integration + claims record: embed/SDK/activation/revenue status with explicit PENDING markers until the GameMonetize dashboard is verified.
- `docs/platform-expansion-map.md` — nine-module implementation map + dependency list + games-lane funnel mapping.
- `CHANGELOG.md` — this file.

### Changed
- `index.html` — new "Play something." Games section (cards → landing page + games directory), footer "Games" link, meta/og descriptions mention free browser games. Existing sections and CTAs untouched.
- `assets/js/track.js` — appended games tracking block (backward compatible): `game_visit` (auto on `data-game` pages), `game_play_click`, `game_session_outbound` events with `game_key/game_id/game_title/game_provider` properties. Existing `utm_touch` / `cta_click` / newsletter attribution logic unchanged.
- `sitemap.xml` — added `/games/` and `/games/aqool-daily-word.html`.
- `README.md` — live-pages table and analytics note updated for the games lane.

### Preserved (directive A)
- GameMonetize game ID `k1954l1f65wmqe3ohvj5c4j2x3f41p6h` and the existing game: used as-is, no rebuild, no new ID.
- No monetization/ad-revenue claims anywhere: SDK verification and activation marked PENDING until a GameMonetize dashboard read is recorded.
- CC and Kiddo lanes untouched: no cross-links, no shared UTM namespaces, no merged analytics.
