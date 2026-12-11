# NameNest — SEO / Query Pass, 11 Dec 2026

Live: https://baby-names-e4f.pages.dev (verified HTTP 200 before work)
Repo: imadu020/baby-names (main). Builds on REVIEW_11DEC.md (same day).
Agent-claimed, awaiting Imad's verdict.

## Audit findings (recomputed, not copied)
- 1,144 names (609 boy / 478 girl / 57 unisex), 32 origins, 1,217 pages,
  sitemap 1,215 URLs, 0 broken internal links, 0 duplicate titles,
  titles ≤60 and descriptions 140–160 already asserted by the build.
- Internal-link skew: similar-name links always took the alphabetical
  head of each origin/letter group, so early-alphabet names collected
  up to 166 inbound links while later names had as few as 3 (median 6).
- Query gaps: no unisex / virtue / royal list pages (tags existed:
  57 / 66 / 195 names), no "names that mean X" hubs, no choosing guides.
  Letter/origin titles were not query-led ("Baby names with A").
- WebSite schema repeated on every page; Article schema lacked
  author/date/image; OG image had no dimensions/alt; sitemap had no
  lastmod; ItemList schema listed up to 755 items (classic list);
  search index was unminified (281 KB).

## Shipped
- **14 new real pages** (1,217 → 1,231; sitemap 1,215 → 1,229 URLs,
  404 + noindex shortlist still correctly excluded):
  - Lists: `/lists/unisex-names/` (57), `/lists/virtue-names/` (66),
    `/lists/royal-names/` (195).
  - Guides hub `/guides/`, `/guides/how-to-choose-a-baby-name/`,
    `/guides/choosing-a-middle-name/` (FAQ + Article schema, examples
    are real database names, checked).
  - 8 meaning guides `/guides/names-that-mean-{light,love,peace,gift,
    strength,brave,grace,wisdom}/` — membership recomputed at build
    time from the published meaning text (whole-word match) minus
    hand-checked exclusions where the word is only a story detail
    (Nicholas the gift-giving bishop, Samson famed for strength,
    Esther the brave queen, Willow the graceful tree, Layla/Rose/
    Valentine love-story names…). Counts: light 13, love 13, peace 19,
    gift 14, strength 21, brave 20, grace 11, wisdom 10. Each page
    states its inclusion rule, gender split and origins represented.
- **Internal linking**: similar-name pools rotated by a stable slug
  offset — inbound links per name now min 5 / median 13 / max 25
  (was 3 / 6 / 166). Every name page gained a "Browse more names like
  X" chip row linking its gender list, tag lists, short/trending where
  true, its meaning guides, origin and letter pages. Nav: About →
  Guides (About stays in footer). Home gained meaning-guide cards and
  the three new list cards; search page links the meaning guides.
- **Query-led titles/H1s**: "Baby Girl/Boy Names A–Z with Meanings",
  "Baby Names Starting with A — Meanings", "{Origin} Baby Names with
  Meanings", list titles standardised to "…with Meanings | NameNest".
  Letter/origin intros now state the recomputed gender split.
- **Schema/head**: WebSite+SearchAction only on home; Article schema
  gained author/publisher/image/inLanguage/dateModified; ItemList
  capped at 60 items with numberOfItems; og:image width/height/alt,
  twitter:image(+alt), theme-color added. Sitemap gained lastmod
  2026-12-11. Search index minified 281 KB → 252 KB.
- **Ads**: slot structures unchanged and still empty (no Adsterra keys
  exist for this site; none invented; no Popunder/Social Bar/Smartlink).
  New pages carry the same empty page-top/page-bottom slots, and new
  list/guide pages the same empty list-mid slot, all self-removing.

## YOUR OWN RESULT evidence
- Node against the built search index: Sofia → Sofia/Sophia/Sophie;
  girl+Greek = 85; letter Z = 15; meaning "moon" = 6; meaning "gift"
  substring = 15 (guide = 14 after the stated Nicholas exclusion);
  nonsense = 0; Olivia "#1 for girls — 95,853…", Liam "#1 for boys —
  124,842…" — all reproduce the 7/11 Dec figures exactly.
- Full-site audit after build: 1,231 pages, 0 broken internal links,
  0 duplicate titles, exactly one H1 per page, all JSON-LD parses,
  canonical on every indexable page, sitemap URLs all resolve to real
  pages with no duplicates.
- Halal: grep of new pages for numerology/lucky number/horoscope/
  zodiac/astrology/tarot — only the site's explicit "no numerology"
  policy statements. Meanings remain linguistic/historical only.

## Parked / deferrals (honest)
- GSC + Bing: verification metas are in every head, but console
  registration + sitemap submission remain PARKED (CHAIN_OWED.md) —
  not done in this lane, not claimed.
- Adsterra registration/keys, GA4: still owed (console steps).
- Database growth toward 2,000+, middle-name pairing tool (guide
  shipped instead), non-US popularity data: deferred as in
  REVIEW_11DEC.md — no data invented.
- Rendered PC+mobile stranger check: owed by owner (no browser here).

## Top 5 how-to queries this pass targets
1. "how to choose a baby name" → /guides/how-to-choose-a-baby-name/
2. "names that mean light" (and love/peace/gift/strength…) →
   /guides/names-that-mean-light/ etc.
3. "unisex baby names" / "gender neutral baby names" →
   /lists/unisex-names/
4. "baby girl names" / "baby boy names" → /lists/girl-names/,
   /lists/boy-names/ (query-led titles)
5. "middle names that go with…" / "how to choose a middle name" →
   /guides/choosing-a-middle-name/
(Ranking #1 is the aim, never promised.)

## Deploy + IndexNow (11 Dec)
Commit fd5a7e2 pushed to main (ls-remote verified); live pages verified
200 after deploy (/, /guides/, meaning guide, new lists, name page,
sitemap with 1,229 URLs). IndexNow submitted in 4 batches
(400+400+400+29 = 1,229 URLs), all HTTP 200 — the earlier 403 deferral
in REVIEW_11DEC.md is now cleared by submitting from the local sitemap.
