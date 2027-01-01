# 06 — Demand Research Kit — CreativeCornerLA (Sprint Day 2; prepared 2027-01-01 evening, Africa/Algiers UTC+1)

Operating principle (directive): distribution and demand validation BEFORE product creation. The documented case-study patterns are hypotheses to test, not guaranteed outcomes: demand identified through questions and direct conversations (Harry pattern); group-admin permission + genuine free educational value (Faye pattern); a small number of free samples in exchange for honest feedback (Dana pattern); useful free content attracts relevant readers to an existing offer (Medium/Gumroad/Payhip pattern); niche demand and differentiation instead of generic republishing (Etsy pattern).

No testimonials, customer interest, sales, or case-study results are claimed anywhere in this file. Every counter starts at zero and is updated only from real, logged interactions in `demand-tracker-cc.csv`.

## 1. Corrected offer catalog (live-verified 2027-01-01 ~22:20–22:30 Algiers)

The Day-1 plan table (00-sprint-plan.md §P1) contained price/title errors against the real storefront. Corrections are recorded here; the demand test presents ONLY the offers below, exactly as they are live:

| # | Offer (exact live title) | Price | Verification | Role in the demand test |
|---|---|---|---|---|
| O-FREE | "25 Free AI Tools" guide + 4 free resources (free-creator-toolkit.pdf, free-content-planner.xlsx, free-ai-prompt-pack.pdf, free-budget-tracker.xlsx) | $0 | free-resources.html HTTP 200, curl ~22:25 Algiers 2027-01-01 | Free-value hook + consent-based email capture (newsletter form live on the campaign page) |
| O-1 | "Freelancer AI Client & Content System: 31 Prompts & Tracker" | **$5** (Day-1 table said $19 — corrected) | Ko-fi shop page fetched ~22:20 Algiers 2027-01-01 | Primary paid offer for the freelancer audience |
| O-2 | "All-in-One 43 Canva Templates Mega Bundle" | $5 | same Ko-fi shop fetch | Creator/production-time angle |

Also live on the same shop page (do not confuse with the Day-1 "12,000+ Canva … Etsy" wording — that Etsy listing is a separate SKU documented in account-links.txt and is EXCLUDED from this sprint's demand test): Social Media Content Kit $5, 30 Pinterest Pin Templates $5, Small Business Content Planner + 50 AI Prompts $5, Small Business Bookkeeping & Profit Tracker $5, All-in-One Budget & Life Planner Bundle $5. All 7 SKUs verified at $5 on one page fetch.

Non-offer revenue slots (unchanged): custom digital services (services.html HTTP 200) and the affiliate list (partners.html HTTP 200; Whosprinting referral ID `sa0289429317ed9f1eae15259ac644e811d2cc2f17` untouched).

## 2. Primary distribution channel (one channel for the initial demand test)

**LinkedIn — Creative Corner account.** Publish path proven twice on Day 1 with exact share IDs (`urn:li:share:7544721491762782208`, `urn:li:share:7544835863436914689`); identity re-verified 2027-01-01 22:19 Algiers ("Creative Corner", aoraflowai@gmail.com) before any publish action. Cap discipline: max 1–2 posts/day (429 history for unverified member) — Day 2 gets exactly ONE post (the d2 pack in 03-platform-content.md).

Listening-only secondary: Reddit in-context replies, governed by the verified rules in 07-communities-cc.md.

## 3. The 20 demand-research questions (freelancers, creators, small-business owners)

Asked one at a time, in conversation — never as a survey dump (surveys get removed and produce fake answers):

1. What takes the longest when you win a new client — the proposal, the contract, or the first invoice?
2. Which document do you rebuild from scratch most often?
3. Have you ever delayed sending an invoice? What held it up?
4. How do you price a small project today?
5. Which tool subscription do you pay for and barely use?
6. Which free tool has actually replaced a paid one for you?
7. How much time per week goes into making posts look professional?
8. Do you design from blank canvases or templates — and why?
9. What stops you from invoicing the same day the work is done?
10. How do you track who owes you what?
11. What is the hardest part of onboarding a new client?
12. Which client question do you answer most often by email?
13. How do you follow up without feeling pushy?
14. What content do you want to post but never get to?
15. Which platform actually brings you clients?
16. What does your client-file setup look like today — folders, tools, or chaos?
17. If one workflow could be automated this month, which one?
18. What part of freelance work drains you the most?
19. Have you bought a template or prompt kit before? What made it worth it — or not?
20. What must a $5 digital tool do on day one to feel worth buying?

## 4. Where answers come from + scripts

- LinkedIn comments on our own posts (public demand-test post goes out Day 2) → reply with a follow-up question. Never mass-DM.
- DMs only AFTER the person voluntarily replies, comments, or asks about the work.
- Reddit: reply only where someone is already asking; disclosure required when mentioning own work (rules in 07-communities-cc.md).

**Script A — comment follow-up:** "That's a real pain point — which part eats the most time for you, drafting or revising? We're collecting freelancer answers this week for a free summary."

**Script B — DM only after voluntary interest:** "Thanks for replying — since you mentioned [their problem], the thing that maps to it is the Freelancer AI Client & Content System (31 prompts + tracker), $5 on our Ko-fi shop. If you'd rather start free, the 25-tool guide is here with no signup wall: [free-resources.html link]. Either way your answer goes into the sprint summary."

**Script C — Reddit contextual reply (r/smallbusiness pattern):** answer the person's actual question with substance first; only if it is directly relevant, add one disclosure line: "Full disclosure — I make a small template kit for this; happy to share details if useful." Under the 90/10 participation rule.

## 5. What counts as explicit purchase intent (and what does not)

COUNTS: asking where to buy or for the link; asking the price; asking to see the product then asking to buy it; saying "I'll take it" / "send it".
DOES NOT COUNT: likes, hearts, follows, "great post", "nice", "interesting", general curiosity, requests for more free stuff only.

Gates BEFORE any new product is considered: 20 genuine responses collected → 10 prospects presented with an existing offer → 5 explicit purchase-intent signals recorded. Likes and compliments are logged separately and never counted toward the 5.

## 6. Free samples (Dana pattern) — bounded

Up to 5 individual sample pages from an EXISTING $5 product, given only after someone asks, in exchange for honest written feedback. Genuine review requests happen only after actual product use. No incentives, no fake reviews, no "review for a freebie" framing.

## 7. Consent-based email capture

The newsletter form on the campaign page is live (verified with the tracking-chain read on 2027-01-01). Leads are counted only from real form submissions read from the backend/PostHog — never estimated.

## 8. Tracker

`demand-tracker-cc.csv` — one row per interaction. Starts EMPTY. No row is ever invented; a missing response is reported as zero, honestly.
