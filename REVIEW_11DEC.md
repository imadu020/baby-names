# NameNest — Deep Review + Six-Axis Build, 11 Dec 2026

Live: https://baby-names-e4f.pages.dev · Repo: imadu020/baby-names (main)
Brand: hard royal purple #6A1B9A on white. English baby-name meanings
(US/UK/CA/AU parents); sister of Nomes do Brasil / Nama Bayi.

## Phase 1 — inventory (recomputed from data_names.py, not copied)
- 1,144 names: 609 boy / 478 girl / 57 unisex (README previously said
  458 girls — arithmetic error, corrected; 609+478+57=1,144).
- 32 origins (Hebrew 185, Latin 177, Greek 155, Germanic 143,
  English 122, Irish 56, French 44, Spanish 44, Old English 35,
  Scandinavian 27, Italian 27, Scottish 25, Arabic 25, Welsh 14,
  Slavic 14, Persian 12, Modern English 8, Hawaiian 5, Breton/Dutch/
  Sanskrit 4 each, Native American/Basque/Egyptian 2 each, and
  Portuguese/Turkish/Australian/Danish/Japanese/Phoenician/Swedish/
  Russian 1 each).
- Tags: classic 755, biblical 239, royal 195, nature 117, virtue 66.
- Lists: biblical 239, classic 755, nature 117, short (≤4 letters) 168,
  girls 478, boys 609, trending 100 (SSA top-50 each gender).
- 1,217 HTML pages (1,144 name + /names/ index + 26 letters + 32
  origins + /origins/ + 7 lists + home + shortlist + sibling-matcher
  + about + privacy + 404); sitemap exactly 1,215 URLs (404 and the
  noindex shortlist correctly excluded). 0 broken internal links.
- SSA: both top-200 lists (2020–2025) fully in database — 400 ranked
  entries covering 397 distinct names (Parker/Charlie/River ranked for
  both genders); homepage stat uses 397, correctly.

## YOUR OWN RESULT tests
- Search/filter exact (Node, built index): Sofia → Sofia/Sophia/Sophie;
  girl+Greek = 85; letter Z = 15; meaning "moon" = 6; "gift" = 15;
  nonsense = 0. All reproduce the 7 Dec figures.
- Meanings spot-verified 11 Dec (deterministic every-97th sample:
  Aaliyah, Anita, Blakely, Cassius, Dirk, Florian, Hosea, Juliana,
  Lucille, Nora, Rita, Tamar) against Behind the Name / Nameberry /
  Ancestry / Wikipedia: all agree, debated origins stated as debated
  (e.g. Cassius "possibly hollow, vain", Nora's three roots). No
  invented meanings found. Felix/Chance/Otto "lucky/fortune" hits are
  genuine etymology, not fortune-telling.
- Favourites: shortlist save/toggle/compare/print logic reviewed in
  code (localStorage slugs only, device-only labelled). Share was
  missing — added (below).

## Halal screen
PASS. Repo-wide grep for numerology / lucky number / lucky colour /
horoscope / zodiac / astrology / life path / destiny number / tarot /
psychic: only the site's explicit "no numerology, ever" policy
statements and the sibling-matcher FAQ denying it. Nothing to remove.
Sibling matcher scoring uses origin/style/SSA band/length/syllables
only — no compatibility-as-destiny claims.

## Truth audit — defects found & fixed
1. README girl count 458 → 478; page/sitemap counts updated.
2. Privacy page claimed "anonymous visit statistics" but no analytics
   script is loaded — corrected; Google Fonts request now disclosed.
3. Footer "Checked" date separated from SSA read date (SSA read
   7 Dec stays stated as 7 Dec; review date 11 Dec).

## Competitor analysis (ideas only)
Behind the Name (sourced etymology, pronunciation audio), Nameberry
(sibling/middle-name ideas, huge database), BabyCenter (community).
NameNest already matches on meaning search, sibling matcher, SSA
popularity, shortlist compare. Gaps closed this pass: hear-the-name
audio (device voice, honestly labelled) and share/copy. Deferred:
database growth toward 2,000+ (needs verified etymologies, traffic
signal first), middle-name pairing tool, non-US popularity data
(no lawful dataset in hand — not invented).

## Phase 2 — six-axis build (this commit)
- Interface/animation: existing winner-craft purple field kept;
  name-card/showcase rise-in animation added, reduced-motion safe.
- Working: Share this name (Web Share → clipboard fallback) and
  Hear the name (speechSynthesis, en-US, honest device-voice note)
  on all 1,144 name pages; Copy-my-shortlist-to-share on /shortlist/
  (names + meanings + links as text; the shortlist itself stays
  device-only and is never implied to travel by link).
- Mobile: nav, A–Z, variant tags, breadcrumbs, search results,
  filter controls, sibling-mode labels all ≥44px; buttons ≥48px;
  inputs already 16px+; overflow-x clip already present. No headless
  browser in this lane — rendered-device check still owed by owner.
- SEO: 416 titles were >60 chars and 833 descriptions outside
  140–160. Templates shortened and a fit_desc() guard added; build
  now asserts title ≤60 and description 140–160 on every page.
  Re-audit: 0 violations, 0 duplicate titles, schema on every page,
  canonicals everywhere except intentional noindex 404/shortlist.
  IndexNow key file present; submission attempted 11 Dec after deploy — direct fetch of live sitemap returned HTTP 403 (bot protection), so submission is deferred to a browser/console lane, not forced.
- Ads: slot structures unchanged (page-top/bottom ×1,217,
  name-after-meaning ×1,144, list-mid ×7, home-after-popular,
  sibling-after-tool). NO Adsterra keys exist for this site in
  ADSTERRA_KEYS_9DEC.md — all slots remain empty and self-remove;
  no keys invented, no Popunder/Social Bar, no Smartlink (no genuine
  download exists on this site). Registration remains owed (console).

## Deferrals / owed
- Adsterra registration + Native/300×250/728×90 keys (console step).
- GSC/Bing registration + sitemap submission, GA4 (CHAIN_OWED.md).
- Rendered PC+mobile stranger check by owner (no browser in lane).
- Database growth + middle-name tool (above).
