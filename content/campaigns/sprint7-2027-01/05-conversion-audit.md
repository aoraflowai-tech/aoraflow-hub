# 05 — Conversion Audit — Sprint Day 1 (2027-01-01, Africa/Algiers UTC+1)

P3 of the directive: audit every landing page and checkout destination, test all product and affiliate links, add clear CTAs, track visitors → clicks → leads → orders → revenue — honestly.

## 1. Link test results (live checks today ~18:55–19:45 Algiers)

| Destination | Test | Result |
|---|---|---|
| Hub home / free-resources / partners / services / campaign page | curl -L | HTTP 200 ×5 |
| Campaign page with sprint7 kickoff UTM | curl -L | HTTP 200 (destination of the live LinkedIn post) |
| LinkedIn post 7544835863436914689 (public, no login wall) | curl -L | HTTP 200 |
| Whosprinting with fixed referral ID sa0289429317ed9f1eae15259ac644e811d2cc2f17 | curl -L | HTTP 200 |
| 6 AliExpress s.click affiliate links | curl -L | HTTP 200 ×6 (bot CAPTCHA expected on arrival — links resolve) |
| ko-fi.com/creativecornerla | curl -L | 403 (bot protection blocks scripted clients — store confirmed reachable in browser earlier; manual browser check remains the checkout truth) |
| payhip.com/KiddoEnglish4kids | curl -L | 403 (same bot-protection pattern) |

## 2. CTA coverage (per asset, Day 1)

| Asset | CTA | Destination |
|---|---|---|
| LinkedIn kickoff post (LIVE) | "Start here:" | campaign page + li-kickoff-aiguides |
| CC videos v1–v4 | "Link in bio" + specific offer line | TikTok/YouTube bio → campaign page (per-offer UTM rows) |
| CC video v5 | "Full list in bio" + on-screen disclosure | partners.html (tt/yt-v5-office) |
| Kiddo K1/K2 | "Print tonight — Link in bio" / "Start the rescue — Link in bio" | Payhip storefront (kdd-20270101-v1/v2) |

## 3. Tracking chain state

- Visitor → click: PostHog installed and active on hub pages (verified 2026-12-31); UTM params carried on every outbound link; track.js attaches UTMs to newsletter signups (cta_click events).
- Click → lead: newsletter signups land via free resources (no gate). Lead counts read from the form backend/PostHog — none reported yet.
- Lead → order: Ko-fi (CC) and Payhip (Kiddo) dashboards are manual-read; affiliate orders arrive via BayDeep affiliate_orders ~48h after first click.
- **Zero documented numbers today** for: PostHog page_views (dashboard access pending), clicks, leads, orders, revenue. Nothing is estimated or claimed.

## 4. Discipline rules enforced

1. Impressions are never reported as customers; clicks are never reported as sales — the daily report states "no data yet" where a dashboard read is still pending.
2. Every future publish adds its own UTM row to the matrix BEFORE posting (proven again today with li-kickoff-aiguides).
3. No duplicate posts: today's kickoff post uses a new angle + new namespace (sprint7_jan), distinct from all cclaunch_w1/growth_w1 posts of 2026-12-31 and the 14:10 corner-1 post of today.
4. Pillar isolation verified in every artifact: no `kiddo_` tag in CC files; no CC/Ko-fi reference in Kiddo files.

## 5. Blockers (honest, unactionable without owner)

1. PostHog dashboard access needed to read real visitor/click numbers.
2. Ko-fi/Payhip machine checks blocked by bot protection — keep manual browser spot-checks weekly.
3. BayDeep affiliate_orders not connected yet — first 48h attribution window starts after the first s.click placements go live on TikTok/YouTube (manual upload pending).
4. TikTok/YouTube/Kiddo-YouTube handles have no publish API — manual uploads from the ready packs (2 min/video).
