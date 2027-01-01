# Changelog — AoraFlow Hub

All notable changes to the hub. Newest first. Values and claims follow the project honesty rules: nothing is claimed as published/verified without evidence; pending checks are written as pending.

## 2027-01-02 — Platform expansion: AQOOL Games integration (branch `feature/aqool-games`, pending approval)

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
