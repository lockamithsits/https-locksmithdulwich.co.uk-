# Locksmith Dulwich — Handover

**Brand:** Locksmith Dulwich · **Domain (canonical):** https://www.locksmithdulwich.co.uk
**Phone:** 07984 547185 (call only) · **Hours:** Open 24 hours, 7 days
**Build date:** 2026-12-03 · **Stack:** Next.js 16.3.8 (pinned exactly), static export, trailingSlash, cacheComponents off, Tailwind v4, pnpm · **Project:** `~/workspace/locksmith-dulwich/`

## What was built — full playbook scope, 231 indexable pages

| Type | Count | Notes |
|---|---|---|
| Home | 1 | `/` — services grid, areas, how-it-works, cost factors, FAQs, postcode checker |
| Emergency | 1 | `/emergency-locksmith-dulwich/` |
| Service pages | 57 | `/services/` — all 58 playbook services; see note below |
| Area pages | 35 | `/areas/` — Tier 1 (11), Tier 2 (12), Tier 3 (12), each 300+ unique words |
| Borough hubs | 4 | `/areas/southwark/`, `/areas/lambeth/`, `/areas/lewisham/`, `/areas/bromley/` |
| Combination pages | 112 | `/areas/[area]/[service]/` — Tier 1 × 8 core services (88) + Tier 2 × 2 (24); every combo 400+ words |
| Blog posts | 14 | `/blog/` — 600–900 words each, Article schema, 3 FAQs each |
| Hubs | 3 | `/services/`, `/areas/`, `/blog/` |
| Core | 4 | `/prices/`, `/about/`, `/contact/` (call-first), `/reviews/` (no claims) |
| **Total indexable** | **231** | sitemap.xml = 231 URLs, matches exactly |
| Legal (noindex, out of sitemap) | 3 | `/privacy-policy/`, `/terms/`, `/cookies/` |

**Combos omitted / noindexed: 0.** All 112 combos met the bar (400+ words, 0 shared 20-word shingles) and are published as indexable pages.

**Total FAQs:** 1,271, all byte-matched to FAQPage JSON-LD.

## Notes on the build

- **58 services, 57 `/services/` pages:** the playbook's 58th service is "emergency locksmith", which is published as the core page `/emergency-locksmith-dulwich/` (not a duplicate `/services/emergency-locksmith/`). The service data record and the core page share that one path, so the sitemap and the build both carry it once.
- **Lewisham path collision (resolved):** Lewisham is both a Tier 3 area and a borough hub, so both wanted `/areas/lewisham/`. The borough hub keeps `/areas/lewisham/`; the area page is published at **`/areas/lewisham-se13/`** (area + postcode). All internal links, the nav, and the postcode checker (SE13) point to the area page; the borough link on area pages points to the hub. No page was dropped.
- **No logo / no photos:** clean text wordmark + "LD" monogram favicon in brand colours (navy/amber). No stock photos anywhere. Photo slots are NOT marked on pages.
- **Postcode checker:** client-side on the home page (SE21/SE22 etc. → area link; unknown → call prompt).
- **llms.txt / llms-full.txt:** cover all 231 indexable pages + all 1,271 FAQs. (Note: the scaffold's `scripts/gen-llms.py` was a stale Lucky Locks copy — it has been rewritten for Dulwich; the generator's own llms output covers non-blog pages only, so `gen-llms.py` is the authoritative llms writer and reads the sitemap.)

## QA — 69 passed, 0 failed (`python3 scripts/qa.py`)

Build green; built CSS contains Tailwind utilities (all 120 classes used in HTML verified present in the built CSS); titles 50–60 / metas 140–155 on all 231 indexable pages; unique titles/metas/H1s; self-referencing canonicals; FAQ JSON-LD byte-matches visible FAQ text on all 222 FAQ pages; 0 bracketed placeholders; 0 invented-claim hits (no £, no minutes/response times, no MLA/DBS/insurance claims, no cheapest/fastest/guarantee, no call-out-fee/free-quote claims, no automotive/vehicle words, no sibling brands, no 46 Grove Vale); 0 shared 20-word shingles across pages; 0 broken internal links; 0 orphans (every page ≥2 inlinks); sitemap 231 = indexable count; llms.txt + llms-full.txt 231 URLs; robots.txt with AI-crawler allowlist; tel: links all +447984547185; no forms, no WhatsApp, no wa.me; no aggregateRating, no geo, no priceRange, no AutomotiveBusiness, no HowTo; Article schema on all 14 blog posts.

**Live HTTP check (local server, all 200):** home, emergency, a P3 service (`/services/safe-opening/`), a Tier 3 area (`/areas/beckenham/`), a borough hub (`/areas/bromley/`), a combo (`/areas/dulwich-village/emergency-locksmith/`), the Lewisham area page (`/areas/lewisham-se13/`), a blog post, sitemap, robots, llms, the GSC verification file, prices, reviews, contact.

## GSC + GTM (owner-supplied, already added)

- **GSC meta** `I2Cu6V3Fe6AWXli2QSQW2HsZVbUC7C6YVs2pRMcn8wE` in the root layout — present on every built page (verified by QA). No other verification meta.
- **GSC verification file** `public/googleb7d79ba7b0fa42b4.html` — exact content `google-site-verification: googleb7d79ba7b0fa42b4.html` (54 bytes, verified in `out/` and in the zip).
- **⚠️ COLLISION FLAG:** this verification filename is the same one used on Lucky Locks and Autos Craft (owner's paste — added exactly as given, not renamed). If GSC rejects the file method, the meta tag above is the authoritative verification method.
- **GTM** `GTM-TDQPMJ5D` — installed manually in the root layout `<head>` exactly as pasted (async `gtm.js` script + inline `dataLayer`/`gtag` script). Present on every built page; no other GTM/GA ID anywhere in built HTML (verified by QA).

## Deploy zip

**`~/workspace/locksmithdulwich-cloudflare-2026-12-03.zip`** — 265 files, 2.37 MB, md5 `19d5c372a74aaf9edc9ec83fdd3bdee2`.
Clean build (HTML + `_next/static` + public assets only at zip root; no Next.js internal `.txt` files). Contains all 231 sitemap URLs, the 3 legal pages, sitemap/robots/llms, the GSC verification file, favicons and OG image. Under Cloudflare's 1,000-file drag-drop cap.

**Deploy:** Cloudflare Pages → drag-drop this zip → attach `www.locksmithdulwich.co.uk` (canonical) + apex → Bulk Redirect apex → www (301).

## CONFIRM list — everything gated (publish NONE of these)

- Street address — none confirmed. Never use 46 Grove Vale (belongs to TrustLock, a different brand).
- £ prices — none published. Prices page is "call for a fixed quote" + what affects cost.
- Reviews / ratings / testimonials — none on file. Reviews page carries no rating, no count, no quotes, no aggregateRating in schema.
- MLA membership, insurance, DBS, accreditations — none claimed.
- Response times, "no call-out fee", "cheapest", "fastest", guarantees, founded year, job counts — none claimed.
- Logo / photos — none supplied. Text wordmark + "LD" monogram only.
- Email / socials / GBP — none published (no email or social links anywhere on site).
- Automotive work — excluded entirely (non-automotive locksmith only).

## His next steps

1. **Repo + token — awaiting his answer:** the repo he pasted is named `locksmithpeckham` (`https://github.com/lockamithsits/https-locksmithpeckham.co.uk-.git`). Does the Dulwich build go in that repo or a separate `locksmithdulwich` repo? Push waits on his answer. (The token he pasted does not survive between sessions — if he says "reuse", ask for a fresh paste.)
2. **Deploy the zip** (above) to Cloudflare Pages, attach www + apex, Bulk Redirect apex → www.
3. **GSC:** Verify on the `www.locksmithdulwich.co.uk` property (meta tag is authoritative; file method is the collision-flagged fallback) → submit the 231-URL sitemap → Request Indexing (home, emergency, lock change, East Dulwich, Dulwich Village first).
4. **GTM:** container GTM-TDQPMJ5D is already installed — no further step.
5. **Logo / photos:** supply them if he wants the wordmark replaced or a gallery added (photo slots noted here only, never on pages).
6. **P2 decision:** moot — the full playbook catalogue (P1+P2+P3, combos, blog) is already built in this run.
