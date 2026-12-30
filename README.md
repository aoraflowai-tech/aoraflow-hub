# AoraFlow Hub

Static hub for the AoraFlow independent projects. GitHub Pages serves the `main` branch root. No build framework: `.nojekyll` is committed, so Jekyll is skipped and every file is served as-is.

## Live pages

| Page | Purpose |
|---|---|
| `index.html` | Hub home: CreativeCornerLA and KiddoEnglish4Kids cards, services, partner resources, launch campaign, growth dashboard |
| `services.html` | Custom digital setup service lane (quote-first) |
| `partners.html` | Disclosed affiliate / partner picks |
| `dashboard.html` | Growth KPI dashboard — real recorded values only, pending sources marked |
| `campaigns/creativecornerla/` | Week-1 global launch campaign landing page with consent-based signup |
| `assets/js/track.js` | Client-side UTM capture (first/latest touch), attribution attached to the newsletter mailto, PostHog `utm_touch` event |

Analytics: PostHog snippet is installed on `index.html`, `dashboard.html` and the campaign page.

## Content library

- `content/daily/YYYY-MM-DD/` — daily TikTok production packs (ideas scored /100, 2 scripts, 2 publish packs with disclosure line)
- `content/weekly/` — weekly performance reports (fill-in format until the first measured cycle)
- `content/campaigns/cclaunch-w1/` — CreativeCornerLA global launch week: LinkedIn post, 10 Pinterest pins, 5 short-form scripts, welcome email, UTM table
- `aliexpress-affiliate/` — BayDeep affiliate line (live tracked AliExpress links, kept behind clear disclosure)

## Projects stay separated

CreativeCornerLA (Ko-fi store, creators/freelancers) and KiddoEnglish4Kids (Payhip store, ages 4-8) never share audiences, links or analytics.

## Pages deployment notes

If the served site lags behind `main`: check the **Actions** tab run named `pages build and deployment` (or Settings → Pages → Source). Since `.nojekyll` landed, builds run as plain static upload; a failed run there is the only remaining reason for stale output.

## Contact

aoraflowai@gmail.com
