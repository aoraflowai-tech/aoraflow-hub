# 00 — Sprint Plan — AoraFlow AI Customer Acquisition Sprint (Day 1 of 7)

Campaign window: 2027-01-01 → 2027-01-07 (Africa/Algiers, UTC+1).
Owner: AoraFlow AI (CEO/COO/CTO/CMO roles). Written: 2027-01-01 ~19:15 Algiers.

## Hard rules (from the directive + standing EO rules)

- Free-first: no paid ads, no subscriptions, no API credits purchased.
- No duplicate posts, no artificial traffic, no fabricated metrics.
- A video or post is "published" ONLY when the platform confirms it (live URL). Drafts and renders never count.
- CreativeCornerLA and KiddoEnglish4Kids identities, audiences, channels and links are strictly isolated. CC never uses `kiddo_` tags or Payhip links; Kiddo never uses Ko-fi links or CC tags.
- Impressions are never reported as customers; clicks are never reported as sales.
- Whosprinting referral ID is fixed: `sa0289429317ed9f1eae15259ac644e811d2cc2f17` (never modified).

## P1 — 3 strongest offers (based on buyer problem × actual product readiness)

| # | Offer | Price | Buyer problem | Readiness evidence (verified 2027-01-01) |
|---|---|---|---|---|
| 1 | Freelancer Client Kit | $19 | Freelancers lose clients to improvised offers and contracts | Product file exists (`upload/Freelancer_Client_Kit_Canva_Import.pdf`); Ko-fi store live (ko-fi.com/creativecornerla); pin assets in `campaigns/cc-revenue-w1/` |
| 2 | 25 Free AI Tools Guide | $9 | $48/month tool stack can be free | PDF + HTML exist in `download/`; live on free-resources.html (HTTP 200 today) with download buttons |
| 3 | 12,000+ Canva Editable Templates Bundle | bundled | Creators lose hours to production | Ko-fi/Etsy listing documented in account-links.txt; store reachable in browser |

Non-offer revenue slot: custom digital services (services.html, HTTP 200 today) and affiliate content (Whosprinting + 6 AliExpress links, all HTTP 200 today).

## P1 — 5 English short-form videos (Day 1 production)

One per campaign corner, each with a first-2-second hook, one problem→solution→CTA arc, unique UTM (see 02-utm-matrix.md):

1. v1 — "Stop paying $48/month" → 25 Free AI Tools Guide
2. v2 — "I lost a client over one PDF" → Freelancer Client Kit
3. v3 — "2 minutes to look professional" → Canva Templates
4. v4 — "Your one-page production table" → services/lead magnet
5. v5 — "Home office under $15" → AliExpress affiliate (mandatory disclosure on screen)

Status: scripts in 04-video-scripts-en.md; renders in `render/`; publish packs for TikTok/YouTube Shorts in 03-platform-content.md. Nothing is marked published until a live URL exists.

## P1 — Platform distribution (Day 1 → Day 7)

| Platform | Action | Gate before publish |
|---|---|---|
| TikTok @creativecornerla | Manual upload from ready packs (2 min/video) | Pack + cover + caption with UTM ready |
| YouTube Shorts @mimochin2012 | Manual upload from ready packs | Same |
| LinkedIn (Creative Corner account) | Via connected tool, max 1–2/day (429 limit history for unverified member) | Identity verified + UTM row added BEFORE posting |
| Ko-fi store | Update product descriptions with UTM back-links | — |

LinkedIn account identity checked 2027-01-01 18:52 Algiers via connected tool: "Creative Corner" (aoraflowai@gmail.com) — matches publish-log. No new restriction or verification notice observed via available tools; the last official LinkedIn message on record stays the 429 "share limit reached for unverified members" (2026-12-31), which was followed by successful posts.

## P2 — KiddoEnglish4Kids (separate sprint, same 7-day window)

Full pack: `kiddoenglish4kids/sprint7/` — 7-day calendar for parents/teachers/caregivers, English-only, ages 4–8, Bibi (golden lion) and Lolo (blue dragon) designs preserved by name and description, no re-design, no generated character art. Payhip products only ($1.99–$3.99 verified catalog) + YouTube channel. Kiddo UTM namespace `kiddo_acq_2027_01` + `kdd-YYYYMMDD-vN`. Zero CC references.

## P3 — Conversion

- 13 live links tested 2027-01-01 (results in 01-audit-2027-01-01.md).
- Every video/post has one CTA and one tracked destination.
- Metrics discipline: report only what an actual tool or platform read returns; "no data yet" is an allowed answer.

## Day 1 evidence checklist

- [x] Asset audit with live link tests
- [x] 3 offers identified with readiness evidence
- [x] 5 English video scripts written
- [x] 5 English videos rendered (see render/manifest-sprint7.md)
- [x] UTM matrix (unique per platform + offer)
- [x] Kiddo 7-day pack + 2 Kiddo videos rendered
- [ ] LinkedIn sprint kickoff post — attempted, result recorded honestly in publish-log.md
- [x] Commit to GitHub + GitLab with commit IDs recorded

## Day 2 correction (2027-01-01 evening Algiers) — offer table vs live storefront

Day-1 §P1 carried two price errors against the verified live catalog (evidence in 06-demand-research-cc.md §1; checkout verification in 05-conversion-audit.md §6):

1. "Freelancer Client Kit $19" → the LIVE product is "Freelancer AI Client & Content System: 31 Prompts & Tracker" at **$5** (Ko-fi shop fetched ~22:20 Algiers).
2. "25 Free AI Tools Guide $9" → it is a **free** resource on free-resources.html ($0 lead magnet), not a paid SKU.
3. Canva bundle: the Ko-fi live SKU is "All-in-One 43 Canva Templates Mega Bundle" $5; the Etsy "12,000+" listing is a separate SKU (account-links.txt) and is excluded from this sprint's demand test.

Standing rule added: prices are never quoted from memory — only from a storefront fetch recorded with its timestamp. The demand test presents only live-verified SKUs.
