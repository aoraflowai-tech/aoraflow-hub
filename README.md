# AoraFlow Hub

Static hub for the AoraFlow independent projects. GitHub Pages serves the `main` branch root. No build framework: `.nojekyll` is committed, so Jekyll is skipped and every file is served as-is.

## Live pages

| Page | Purpose |
|---|---|
| `index.html` | Hub home: CreativeCornerLA and KiddoEnglish4Kids cards, free resources, games section, services, partner resources, launch campaign, growth dashboard |
| `services.html` | Custom digital setup service lane (quote-first) |
| `partners.html` | Disclosed affiliate / partner picks |
| `dashboard.html` | Growth KPI dashboard — real recorded values only, pending sources marked |
| `games/index.html` | Games directory ("Play something." lane) — free browser games |
| `games/aqool-daily-word.html` | AQOOL Daily Word landing page — in-page play embed (GameMonetize ID preserved), outbound window link, how-to-play, language/device info, status disclosure |
| `campaigns/creativecornerla/` | Week-1 global launch campaign landing page with consent-based signup |
| `assets/js/track.js` | Client-side UTM capture (first/latest touch), newsletter attribution, PostHog `utm_touch` + `cta_click`, games events (`game_visit`, `game_play_click`, `game_session_outbound`) |

Analytics: PostHog snippet is installed on `index.html`, `dashboard.html`, the campaign page and the games pages. Game events are a separate lane — never merged with CC or Kiddo metrics.

## Content library

- `content/daily/YYYY-MM-DD/` — daily TikTok production packs (ideas scored /100, 2 scripts, 2 publish packs with disclosure line)
- `content/weekly/` — weekly performance reports (fill-in format until the first measured cycle)
- `content/campaigns/cclaunch-w1/` — CreativeCornerLA global launch week: LinkedIn post, 10 Pinterest pins, 5 short-form scripts, welcome email, UTM table
- `aliexpress-affiliate/` — BayDeep affiliate line (live tracked AliExpress links, kept behind clear disclosure)
- `docs/aqool-integration.md` — AQOOL Games integration & claims record (SDK/activation PENDING until dashboard-verified)
- `docs/platform-expansion-map.md` — nine-module implementation map + dependency list

## Projects stay separated

CreativeCornerLA (Ko-fi store, creators/freelancers), KiddoEnglish4Kids (Payhip store, ages 4-8) and the Games lane never share audiences, links or analytics events.

## Pages deployment notes

If the served site lags behind `main`: check the **Actions** tab run named `pages build and deployment` (or Settings → Pages → Source). Since `.nojekyll` landed, builds run as plain static upload; a failed run there is the only remaining reason for stale output.

## Contact

aoraflowai@gmail.com
