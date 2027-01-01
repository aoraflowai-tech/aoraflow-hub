# 02 — Sprint 7 UTM Matrix — one campaign+content ID per platform AND offer

Namespace: `sprint7_jan` (new for this sprint — separate from `cclaunch_w1` and `growth_w1` so Day-1 traffic is attributable on its own).
Base: `https://aoraflowai-tech.github.io/aoraflow-hub/campaigns/creativecornerla/`

Rule from the directive: a different UTM campaign/content identifier for every platform and every offer. Content ID pattern: `{platform}-v{n}-{offer-slug}`.

Offer slugs (prices corrected 2027-01-01 evening vs the live Ko-fi catalog — see 00-sprint-plan.md Day-2 correction): `aiguides` (25 Free AI Tools Guide — FREE lead magnet, $0), `ffkit` (Freelancer AI Client & Content System: 31 Prompts & Tracker, $5), `canva` (All-in-One 43 Canva Templates Mega Bundle, $5), `svc` (digital services), `office` (AliExpress affiliate list — routes to partners.html).

## Campaign page links (videos v1–v4)

| Platform | Video / placement | Offer | Full URL (after base) |
|---|---|---|---|
| TikTok | v1 caption | aiguides | ?utm_source=tiktok&utm_medium=video&utm_campaign=sprint7_jan&utm_content=tt-v1-aiguides |
| TikTok | v2 caption | ffkit | ?utm_source=tiktok&utm_medium=video&utm_campaign=sprint7_jan&utm_content=tt-v2-ffkit |
| TikTok | v3 caption | canva | ?utm_source=tiktok&utm_medium=video&utm_campaign=sprint7_jan&utm_content=tt-v3-canva |
| TikTok | v4 caption | svc | ?utm_source=tiktok&utm_medium=video&utm_campaign=sprint7_jan&utm_content=tt-v4-svc |
| YouTube | Shorts v1 description | aiguides | ?utm_source=youtube&utm_medium=shorts&utm_campaign=sprint7_jan&utm_content=yt-v1-aiguides |
| YouTube | Shorts v2 description | ffkit | ?utm_source=youtube&utm_medium=shorts&utm_campaign=sprint7_jan&utm_content=yt-v2-ffkit |
| YouTube | Shorts v3 description | canva | ?utm_source=youtube&utm_medium=shorts&utm_campaign=sprint7_jan&utm_content=yt-v3-canva |
| YouTube | Shorts v4 description | svc | ?utm_source=youtube&utm_medium=shorts&utm_campaign=sprint7_jan&utm_content=yt-v4-svc |
| LinkedIn | kickoff post (Day 1) | aiguides | ?utm_source=linkedin&utm_medium=social&utm_campaign=sprint7_jan&utm_content=li-kickoff-aiguides |
| LinkedIn | day-2 post | ffkit | ?utm_source=linkedin&utm_medium=social&utm_campaign=sprint7_jan&utm_content=li-d2-ffkit |
| LinkedIn | day-3 post | canva | ?utm_source=linkedin&utm_medium=social&utm_campaign=sprint7_jan&utm_content=li-d3-canva |
| LinkedIn | day-4 post | svc | ?utm_source=linkedin&utm_medium=social&utm_campaign=sprint7_jan&utm_content=li-d4-svc |

## partners.html link (v5 affiliate video — AliExpress list, disclosure on screen and in description)

| Platform | Video / placement | Offer | Full URL |
|---|---|---|---|
| TikTok | v5 caption | office | https://aoraflowai-tech.github.io/aoraflow-hub/partners.html?utm_source=tiktok&utm_medium=video&utm_campaign=sprint7_jan&utm_content=tt-v5-office |
| YouTube | Shorts v5 description | office | https://aoraflowai-tech.github.io/aoraflow-hub/partners.html?utm_source=youtube&utm_medium=shorts&utm_campaign=sprint7_jan&utm_content=yt-v5-office |

## TikTok / YouTube bio links (evergreen for the sprint week)

- TikTok bio: base + `?utm_source=tiktok&utm_medium=bio&utm_campaign=sprint7_jan&utm_content=tt-bio`
- YouTube channel bio: base + `?utm_source=youtube&utm_medium=bio&utm_campaign=sprint7_jan&utm_content=yt-bio`

## Kiddo namespace — fully isolated (never used by CC)

Campaign `kiddo_acq_2027_01`, content IDs `kdd-YYYYMMDD-vN`, base `https://payhip.com/KiddoEnglish4kids` — see `kiddoenglish4kids/sprint7/00-kiddo-sprint-plan.md`. No `sprint7_jan` tag ever appears on a Kiddo asset; no `kiddo_` tag ever appears on a CC asset.

## Measurement status (Day 1)

UTM rows above are documented in files only. No traffic, click, lead or revenue number is claimed — reads happen from PostHog (views), track.js cta_click (clicks), Ko-fi dashboard (sales) when available, and are written to data/metrics.csv then.
