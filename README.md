# NameNest — Baby Name Meanings

English baby-name meanings site: the meaning, origin, pronunciation,
variants and US popularity of **1,144 names**, for parents in the US,
UK, Canada and Australia. The English sister of Nomes do Brasil
(Portuguese, Brazil).

- **Brand:** NameNest · **Colour:** hard royal purple `#6A1B9A` on pure white
- **Expected URL:** https://baby-names.pages.dev (Cloudflare Pages, pending the launch sitting)
- **Data:** `data_names.py` — 1,144 curated entries (name, gender, origin,
  meaning, pronunciation respelling, variants, verified famous bearers, tags)
- **Popularity:** real US Social Security Administration data — Top 200
  names of 2020–2025 per gender + Top 10 of 2025, cited on-page
- **Build:** `python3 build.py` → 1,215 static pages, sitemap (1,214 URLs),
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

- Build: 1,215 pages · 1,144 names (609 M / 458 F / 57 U after dedupe)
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

## Chain owed

See `CHAIN_OWED.md` — GitHub repo + Cloudflare Pages (launch sitting in
progress), GSC/Bing/GA4/Adsterra registration, IndexNow submission,
WebMint hub card.
