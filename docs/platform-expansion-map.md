# AoraFlow Platform Expansion — Implementation Map & Dependency List

Created: 2027-01-02 (master platform expansion directive, sections B + G.1–G.3).
Sources of truth audited: local `download/` workspace + GitHub `aoraflowai-tech/aoraflow-hub` @ `177e4d0` (main).

## 1. Nine-module ecosystem — current state map

| # | Module | Production assets that exist today | Hub surface | Gaps / next step |
|---|---|---|---|---|
| 1 | Games Studio | AQOOL Daily Word via GameMonetize (ID preserved) | `games/index.html`, `games/aqool-daily-word.html` + hub section (this branch) | SDK/activation verification in GameMonetize dashboard; more games only after they exist |
| 2 | Media & Content Studio | Daily production pipeline: `daily-packs/YYYY-MM-DD/` (ideas → scripts → render manifests → publish packs), CC sprint videos v1–v5, Kiddo videos K1/K2 (ffprobe-verified) | n/a (content ops) | Distribution first: publish rendered-but-unpublished videos through existing manual packs |
| 3 | Digital Products | Ko-fi store (CC, 7 SKUs verified live 2027-01-01, all $5), Payhip store (Kiddo, 11 SKUs verified live, $1.99–$3.99) | `index.html` store cards | No new products until the 20/10/5 demand gates pass |
| 4 | CreativeCornerLA (independent) | Sprint 7 acquisition kit, demand-research kit (06/07 + empty tracker), communities rules | store card + campaign page | Demand validation in progress; 0 fabricated responses |
| 5 | KiddoEnglish4Kids (independent) | Sprint 7 plan + demand-research kit verified present (`06-demand-research-kiddo.md`, 20 questions + scripts + gates), communities file, empty tracker | store card | FB group admin-permission flow before any post; videos K1/K2 manual upload |
| 6 | Affiliate Marketing | AliExpress affiliate line (`aliexpress-affiliate/`), UTM-wrapped disclosed links | `partners.html` | Verified commissions only from provider dashboards |
| 7 | Advertising & Partnerships | Partner picks with disclosure page | `partners.html` section | No paid ads without explicit approval |
| 8 | Digital Services | Quote-first service lanes documented | `services.html` | Leads → proposals flow (manual, honest log) |
| 9 | Audience & Acquisition Analytics | PostHog on hub pages, `track.js` (utm_touch, cta_click, newsletter attribution), `dashboard.html` KPI board, weekly reports | `dashboard.html` | Add games-lane insights (this branch wires `game_*` events); dashboards stay per-business, never merged |

## 2. Dependency list (what the games lane depends on)

| Dependency | Type | Owner-side action needed |
|---|---|---|
| GameMonetize embed + game ID `k1954l1f65wmqe3ohvj5c4j2x3f41p6h` | External hosting | Keep the game listed; later: read dashboard for SDK/activation status |
| GitHub Pages (`main` branch, `.nojekyll`) | Hosting | Approve merge of `feature/aqool-games` |
| PostHog free tier | Analytics | None (events wire automatically) |
| `track.js` | On-repo | None |
| UTM namespace `games_launch` | Convention | Reserved, unused until a games promotion is approved |

## 3. Funnel mapping (directive E) — games lane

Game visit (`game_visit`) → player engagement (`game_play_click`, outbound session `game_session_outbound`) → returning visitor (repeat `game_visit` by distinct visitor) → **qualified ad revenue: NOT claimed until verified in the GameMonetize dashboard** (directive A.5). No claims of impressions, revenue or activation are written anywhere before a dashboard read exists.

## 4. Execution order honored (directive G + priorities)

1. Audit of repo + production state (this file, §1) — done 2027-01-02.
2. AQOOL integration built on a feature branch — done, pending approval.
3. Platform navigation + acquisition infrastructure — games section added to hub navigation; distribution/validation lanes untouched (CC/Kiddo sprint assets in `download/`).
4. No new products generated before distribution and demand validation — honored (store SKUs untouched; videos remain rendered-not-published until their gates).

## 5. Isolation check (directive B + standing rule)

- Games pages: no `ko-fi.com` / `payhip.com` / CC / Kiddo links or branding — verified by assertion script.
- CC pages: unchanged by this branch except the hub index gaining one games section (no CC content modified).
- Kiddo pages: unchanged; `06-demand-research-kiddo.md` verified present and complete (2027-01-01 21:25) — no rebuild performed.
