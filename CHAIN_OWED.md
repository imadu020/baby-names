# Chain owed — NameNest (baby-names)

Built and verified locally 7 Dec 2026. A launch sitting is in progress —
pick this repo up there.

## Launch chain

1. **GitHub repo** `imadu020/baby-names` (public, root = site) — create in
   the cloud browser / Imad's Chrome (PAT cannot create repos), then push.
2. **Cloudflare Pages** project `baby-names` from that repo:
   production branch `main`, framework None, build command empty,
   output `/`. **LIVE URL (confirmed 7 Dec 2026):
   https://baby-names-e4f.pages.dev** — Pages assigned the suffixed
   URL; `BASE` in `build.py` updated to it and the site rebuilt
   (1,216 pages; sitemap/canonical/OG all on the real domain).
3. **Google Search Console** property for the live URL + submit
   `sitemap.xml`. (Verification meta already in every page head —
   re-verified Wave 4, 7 Dec 2026: `google-site-verification` IS
   present; what is owed is the console registration + sitemap
   submission, not the meta.)
4. **Bing Webmaster** add + verify + sitemap. (Meta `msvalidate.01`
   IS present in every page head — same status as GSC: registration
   owed, meta not missing.)
5. **GA4** property in account `417567704` + measurement ID wired in.
   (No GA tag yet — same state as sibling sites at this stage.)
6. **Adsterra — OWED (Wave 4 ads track, verified 7 Dec 2026):**
   register the site (adult off; family-safe categories for a
   baby/parenting audience), create units (Native + 300×250 +
   728×90) + Smartlink, then fill the empty slot keys in
   `assets/js/ads.js` and the footer Smartlink per the fleet pattern.
   NO popunder, NO social bar. **No keys exist yet and none are
   invented in the code** — all slot values are empty strings and
   empty slots remove themselves. Slot STRUCTURES now in place
   (labelled, in-flow, never covering/disguised):
   `page-top` (every page), `page-bottom` (every page),
   `home-after-popular` (homepage, after the popular lists),
   `name-after-meaning` (all 1,144 name pages, after the meaning
   section), `list-mid` (list pages with 8+ names, mid-list),
   `sibling-after-tool` (sibling matcher page, after the tool —
   added 8 Dec 2026 with the Beyond-Winners sibling matcher).
   **Download pattern: NOT APPLICABLE** — the site has no file
   download; the Wave 4 printable shortlist uses the browser's own
   print, so no download ad pattern is owed or invented.
7. **IndexNow:** key `286725a4077a22129ee60195c711c8a4` (key file at repo
   root). After the site is live: `python3 tools/submit_indexnow.py`.
8. **WebMint hub card** for NameNest + a NameNest card in the Nomes do
   Brasil fleet directory / sisters row (cross-link the siblings both
   ways — Nomes already links here via its directory "Names & Meanings"
   group only if added there; NameNest's own directory already lists
   Nomes do Brasil).

## Content follow-ups (not blocking)

- Grow the database toward 2,000+ names (long-tail SSA names with
  verified etymologies) once traffic signals which letters/origins
  get impressions.
- Pinterest pin pack for the curated lists (baby names is a
  Pinterest-heavy niche) — growth lane.
