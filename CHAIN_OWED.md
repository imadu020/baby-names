# Chain owed — NameNest (baby-names)

Built and verified locally 7 Dec 2026. A launch sitting is in progress —
pick this repo up there.

## Launch chain

1. **GitHub repo** `imadu020/baby-names` (public, root = site) — create in
   the cloud browser / Imad's Chrome (PAT cannot create repos), then push.
2. **Cloudflare Pages** project `baby-names` from that repo:
   production branch `main`, framework None, build command empty,
   output `/`. Expected URL https://baby-names.pages.dev — if Pages
   assigns a suffixed URL instead, update `BASE` in `build.py`,
   rebuild, re-push.
3. **Google Search Console** property for the live URL + submit
   `sitemap.xml`. (Verification meta already in every page head:
   `4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo` — same fleet pair the
   sibling pre-registration sites carry.)
4. **Bing Webmaster** add + verify + sitemap. (Meta already in head:
   `1E87C6B7FD19545AFC1FB12AB9DDC39A`.)
5. **GA4** property in account `417567704` + measurement ID wired in.
   (No GA tag yet — same state as sibling sites at this stage.)
6. **Adsterra** register the site (adult off; standard units: Native +
   300×250 + 728×90 + Smartlink; NO popunder, NO social bar), then fill
   the empty slots in `assets/js/ads.js` and the footer Smartlink per
   the fleet pattern. **Note:** a baby/parenting audience — keep ad
   categories family-safe.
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
