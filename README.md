# NameNest — Baby Name Meanings

English baby-name meanings site: the meaning, origin, pronunciation,
variants and US popularity of **1,144 names**, for parents in the US,
UK, Canada and Australia. The English sister of Nomes do Brasil
(Portuguese, Brazil).

- **Brand:** NameNest · **Colour:** hard royal purple `#6A1B9A` on pure white
- **Live:** https://baby-names-e4f.pages.dev — rare & unique names guide: https://baby-names-e4f.pages.dev/guides/rare-unique-baby-names/
- **Data:** `data_names.py` — 1,144 curated entries (name, gender, origin,
  meaning, pronunciation respelling, variants, verified famous bearers, tags)
- **Popularity:** real US Social Security Administration data — Top 200
  names of 2020–2025 per gender + Top 10 of 2025, cited on-page
- **Build:** `python3 build.py` → 1,231 static pages, sitemap (1,229 URLs),
  robots.txt, search index. No build step on the host; output is the repo root.
- **Icons:** `python3 tools/gen_icons.py` (Pillow)

## Content rules

- Real etymology only (Behind the Name standard). Debated origins are
  stated as debated — nothing invented.
- One page per name; spelling variants live on the canonical page.
- Famous bearers only where verifiable.
- **Halal care rule:** meanings and origins ONLY. No lucky numbers, no
  numerology, no lucky colours, no fortune-telling — anywhere on the
  site. The About page states this as the site's public promise.

## Verification (7 Dec 2026)

- Build (7 Dec): 1,215 pages · 1,144 names (609 M / 478 F / 57 U after dedupe)
  · 32 origins · sitemap 1,214 URLs.
- Search/filter tested against the built index (node): name search,
  variant search (Sofia → Sophia/Sofia/Sophie), nonsense query = 0,
  filters by gender/origin/letter/meaning-keyword all return sane sets
  (F+Greek 85, letter Z 15, meaning “moon” 6, meaning “gift” 15).
- Accuracy spot-check vs Behind the Name, 7 Dec 2026 — 11 names:
  Olivia ✓ (Latin oliva, Shakespeare), Arthur ✓ (debated; Artorius vs
  Celtic bear+king/man), Sophia ✓ (“wisdom”), Alexander ✓ (“defending
  men”), Theodore ✓ (“gift of god”), Charlotte ✓ (French fem. of
  Charles), Isla ✓ (Islay variant; Spanish coincidence noted),
  Freya ✓ (Old Norse “lady”), Mary ✓ (debated; Egyptian “beloved”
  most likely), Luna ✓ (Latin “moon”), Kai — corrected: now presents
  the Hawaiian and Frisian origins even-handedly per BtN.
- Numerology audit: repo-wide grep for lucky number / numerology /
  zodiac / horoscope / birth number / life path / destiny number —
  zero content hits; the only matches are the explicit “no numerology”
  policy statements.
- SSA coverage: all 400 names in the SSA 2020–2025 top-200 (both
  genders) have pages; popularity facts render from the same data.

## Wave 4 enhancement (7 Dec 2026)

- **My shortlist** (`/shortlist/`, noindex, not in sitemap): save
  names from any name page (button in the hero) or add by search on
  the shortlist page; slugs only in browser localStorage, labelled
  device-only everywhere; side-by-side compare table (gender, origin,
  meaning, pronunciation, SSA popularity line exactly as published
  on the name page — names outside the SSA 2020–2025 top 200 say so,
  no invented ranking); one-click print of an announcement-style
  list built only from the same published data. Search index gained
  `p` (pronunciation) and `pop` (published SSA line) fields generated
  from the same records — name data itself untouched.
- **Homepage:** outcome-first lede, free/no-sign-up stated plainly,
  one honest-limitation note (SSA US 2020–2025 top 200 only), and a
  shortlist section. Build is now 1,216 pages.
- **Ad slot structures** (all keys empty — Adsterra registration
  still owed, see `CHAIN_OWED.md`): `home-after-popular`,
  `name-after-meaning`, `list-mid` added to the existing
  `page-top`/`page-bottom`. No popunder/social bar.
- Re-verified after the wave: numerology audit zero content hits,
  README search/filter spot-checks all reproduce (F+Greek 85,
  letter Z 15, moon 6, gift 15, nonsense 0), SSA lines in the index
  match the name pages verbatim (Olivia #1 / 95,853; Liam #1 /
  124,842).

## Chain owed

See `CHAIN_OWED.md` — GitHub repo + Cloudflare Pages (launch sitting in
progress), GSC/Bing/GA4/Adsterra registration, IndexNow submission,
WebMint hub card.

## Deep review 11 Dec 2026
See `REVIEW_11DEC.md`. Titles ≤60 and descriptions 140–160 on all
1,217 pages (build asserts both); share + hear-the-name on every name
page; copy-to-share shortlist; ≥44px tap targets; privacy page
corrected (no analytics script is loaded; Google Fonts disclosed).
Adsterra keys still do not exist for this site — slots stay empty.

## SEO / query pass 11 Dec 2026
See `SEO_11DEC.md`. 14 new pages (unisex/virtue/royal lists, guides hub,
how-to-choose + middle-name guides, 8 names-that-mean guides recomputed
from published meanings with stated exclusions); similar-name link
rotation (inbound per name 3–166 → 5–25); query-led titles; schema/head
fixes; sitemap lastmod. GSC/Bing registration still parked (metas in
head); Adsterra keys still do not exist — slots stay empty.

## Fleet slot 15 Dec 2026
Rare & unique baby names guide + picker live (rarity = outside SSA 2020–2025 top 200; 747 names recomputed at build). Muslim naming guide and homepage Answer-in-10 integrated into build.py (were hand-injected orphans a rebuild would wipe); og:image now the 13 Dec logo image site-wide via the generator.
