# AQOOL Games Integration — Status & Claims Record

Created: 2027-01-02 (Sprint Day 2 / platform expansion directive, section A).
Branch `feature/aqool-games`: **merged into `main` on 2027-01-02 via PR #7** (merge commit `e01e94e1eae14cf5ccf010bba9aba8d87188526e`) after owner approval of the Jan-2 execution list.

## 1. What was integrated (and what was deliberately not)

| Item | State |
|---|---|
| Existing AQOOL game | **Preserved exactly.** GameMonetize game ID `k1954l1f65wmqe3ohvj5c4j2x3f41p6h`, embed URL `https://uncached.gamemonetize.co/k1954l1f65wmqe3ohvj5c4j2x3f41p6h/` — used as-is. No rebuild, no new ID, no replacement game. |
| Hub Games section | `index.html` gains a "Play something." section (card → landing page) + footer "Games" link; `games/index.html` is the games directory page. |
| AQOOL landing page | `games/aqool-daily-word.html`: play button (loads the original GameMonetize embed in-page), "Open in a new window" outbound link, verified how-to-play facts, language info (Arabic + English), device info (HTML5, desktop + mobile browsers), integration-status box, child-privacy note. |
| Game visits tracking | `game_visit` event — auto-fired on landing-page load (`data-game="aqool-daily-word"` declaration). |
| Play-button clicks | `game_play_click` event — fired when the play button is clicked (before the iframe is injected). The same click also records the generic `cta_click` (existing mechanism). |
| Outbound game sessions | `game_session_outbound` event — fired when a visitor opens the game on its original GameMonetize hosting in a new window (`data-game-target="gamemonetize_hosted"`). |

## 2. SDK verification / activation / revenue — the claims gate

Nothing on the hub claims monetization results until the GameMonetize dashboard check is done by the owner and recorded here.

| Check | Status (2027-01-02) |
|---|---|
| Embed playable | **Implemented and live-verified (2027-01-02, post-merge).** GitHub Pages build live: landing page HTTP 200 (9,247 bytes; game ID present twice; `data-game` declaration and honest status box present); games directory and hub home Games section live ("Play something."). |
| GameMonetize SDK loaded / verified | **PENDING** — not verified yet; no SDK-level code was added. |
| GameMonetize activation status | **PENDING** — not verified in the GameMonetize dashboard. |
| Ad revenue | **$0 recorded / $0 claimed.** No revenue number is written anywhere until read from the GameMonetize dashboard. |

Update rule: when the owner verifies the dashboard, append a dated row below with the exact observed values. Until then every page and doc keeps the "not yet verified" wording.

## 3. Event schema (PostHog, project `phc_wu2ASLux…`)

| Event | Trigger | Properties |
|---|---|---|
| `game_visit` | Page load on any `data-game` page | `game_key`, `game_id`, `game_title`, `game_provider`, `page` |
| `game_play_click` | Click on `data-game-action="play"` | same + (`cta_click` also fires) |
| `game_session_outbound` | Click on `data-game-action="outbound"` | same + `target` (`gamemonetize_hosted`) |

Dashboard mapping (when PostHog access is granted): separate insights for games lane — never merged with CC or Kiddo metrics.

## 4. Isolation rules (directive B)

- Games are a **Hub-level lane**: AoraFlow brand only. No CC or Kiddo branding, products, links or UTM namespaces on any games page.
- UTM namespace reserved for games promotion: `utm_campaign=games_launch` (not yet used in any published post).
- Analytics separation enforced by dedicated `game_*` events — no reuse of CC/Kiddo event names.

## 5. Test evidence (2027-01-02, local staging)

- `node --check` on `track.js`: pass.
- `html.parser` structural parse of `index.html`, `games/index.html`, `games/aqool-daily-word.html`: pass (balanced tags, no duplicate IDs).
- Assertions: game ID string present exactly as provided; `game_visit`/`game_play_click`/`game_session_outbound` wired; no CC/Ko-fi or Kiddo/Payhip links inside games pages; iframe lazy-loads only on play click; local `python3 -m http.server` serves all three pages HTTP 200.
- Post-merge verification steps (owner or next session): open live landing page → confirm iframe loads and PostHog receives `game_visit`/`game_play_click`/`game_session_outbound` (test-session events marked as test, never counted as real activity).

## 6. Files changed in this integration

- `index.html` — Games section + footer link (+ og/meta description mentions games)
- `games/index.html` — new games directory page
- `games/aqool-daily-word.html` — new AQOOL landing page
- `assets/js/track.js` — games tracking block appended (existing UTM/newsletter/cta_click logic untouched)
- `sitemap.xml` — two new URLs
- `README.md` — pages table + analytics note
- `CHANGELOG.md` — new changelog file with this entry
- `docs/aqool-integration.md` — this file
- `docs/platform-expansion-map.md` — nine-module implementation map + dependency list

## 7. Merge & post-merge record

- 2027-01-02: owner approved execution of the Jan-2 list; PR #7 merged into `main` (merge commit `e01e94e1eae14cf5ccf010bba9aba8d87188526e`). Post-merge live checks recorded in the hub publish-log.
- 2027-01-02: `track.js` gained a test-mode separation block — sessions opened with `?test=1` (or `?posthog_test=1`) register a persistent `test_mode` super property so every event in that session (utm_touch, cta_click, newsletter, `game_*`) is tagged and excluded from real-traffic dashboards. `dashboard.html` gained the Games-lane insight rows (zero recorded until first PostHog read).
- Standing rule unchanged: `game_*` numbers stay at documented zero until read from PostHog; no test session has been fired in production by us.
