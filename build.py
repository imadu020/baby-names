#!/usr/bin/env python3
"""NameNest — baby name meanings: meaning, origin, pronunciation.
Static generator (WebMint fleet pattern).
Colour: hard royal purple #6A1B9A on pure white.
Checked 7 December 2026.

QUALITY RULES (to beat the incumbent):
- One page per name. Spelling variants do NOT get pages — they live
  as variants on the canonical page; search finds them all.
- Meaning = established etymology (Behind the Name standard).
  Nothing invented; debated origins are stated as debated.
- Famous bearers only where verifiable (biblical figures, history,
  royalty, unmistakable public figures).
- Popularity data is real: US Social Security Administration baby
  name data, cited on-page.
- HALAL CARE RULE: meanings and origins ONLY. No lucky numbers,
  no numerology, no lucky colours, no fortune-telling — anywhere.
  The About page states this as the site's public promise.
"""
import json, os, re, sys, unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data_names import NAMES as RAW_NAMES

BASE = "https://baby-names-e4f.pages.dev"
BRAND = "NameNest"
ROOT = os.path.dirname(os.path.abspath(__file__))
CHECKED = "11 December 2026"
SSA_READ = "7 December 2026"
ACCENT = "#6A1B9A"


def slugify(s):
    s = unicodedata.normalize("NFD", s.strip().lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def load_names():
    by = {}
    for raw in RAW_NAMES:
        e = (tuple(raw) + ("",) * 8)[:8]
        name, gender, origin, meaning, pron, variants, famous, tags = (x.strip() for x in e)
        if not name or gender not in ("M", "F", "U") or not meaning or not pron:
            continue
        slug = slugify(name)
        entry = {"name": name, "slug": slug, "gender": gender, "origin": origin,
                 "meaning": meaning, "pron": pron,
                 "variants": [v.strip() for v in variants.split(",") if v.strip()],
                 "famous": famous, "tags": tags}
        if slug in by:
            old = by[slug]
            old["variants"] = sorted(set(old["variants"] + entry["variants"] + [name]))
            continue
        by[slug] = entry
    names = sorted(by.values(), key=lambda e: norm(e["name"]))
    for e in names:
        e["variant_links"] = [by[slugify(v)] for v in e["variants"]
                              if slugify(v) in by and slugify(v) != e["slug"]]
    return names


NAMES = load_names()
BY_SLUG = {e["slug"]: e for e in NAMES}
ORIGINS = sorted({e["origin"] for e in NAMES}, key=norm)
LETTERS = sorted({e["slug"][0].upper() for e in NAMES})

# ------------------------------------------------------------- SSA data
# US Social Security Administration, "Top names of the period
# 2020-2025" (ssa.gov/oact/babynames/decades/names2020s.html),
# read 7 Dec 2026: (name, babies given the name 2020-2025), rank order.
SSA_BOYS = [("Liam",124842),("Noah",116024),("Oliver",89293),("James",72523),("Elijah",72049),
("William",68067),("Henry",68047),("Lucas",65795),("Theodore",65579),("Benjamin",64922),
("Mateo",62272),("Levi",57122),("Sebastian",53454),("Jack",53384),("Daniel",52726),
("Michael",52631),("Alexander",51145),("Ethan",50594),("Samuel",50328),("Owen",48832),
("John",48370),("Asher",47998),("Ezra",47728),("Leo",47481),("Jackson",47360),
("Mason",47313),("Hudson",46951),("Joseph",46334),("David",45615),("Jacob",45178),
("Julian",44640),("Logan",44192),("Luke",44149),("Luca",44138),("Matthew",44052),
("Wyatt",42814),("Aiden",42793),("Elias",42605),("Gabriel",41496),("Dylan",41138),
("Grayson",40746),("Isaac",39997),("Thomas",39782),("Carter",39334),("Maverick",39317),
("Anthony",39033),("Santiago",37145),("Jayden",36062),("Miles",35899),("Charles",35125),
("Josiah",34599),("Caleb",33903),("Lincoln",33535),("Cooper",33528),("Ezekiel",33114),
("Isaiah",32963),("Christopher",32696),("Joshua",31854),("Nathan",31755),("Andrew",30959),
("Nolan",30357),("Roman",30269),("Cameron",29421),("Adrian",29281),("Angel",28990),
("Waylon",28366),("Wesley",27885),("Bennett",27444),("Jaxon",27421),("Aaron",27346),
("Kai",26927),("Brooks",26835),("Axel",26475),("Christian",26297),("Eli",26169),
("Ian",26113),("Ryan",25959),("Weston",25855),("Jonathan",25386),("Beau",25086),
("Rowan",24763),("Everett",24478),("Silas",24464),("Leonardo",24361),("Robert",24325),
("Colton",24244),("Thiago",24140),("Jeremiah",24091),("Easton",23634),("Landon",23240),
("Jose",23075),("Micah",22651),("Parker",22420),("Jordan",21955),("Jameson",21927),
("Gael",21645),("Adam",21571),("Dominic",21362),("Hunter",21341),("Xavier",21282),
("Walker",21234),("Austin",21071),("Nicholas",20988),("Enzo",20965),("Theo",20784),
("Greyson",20762),("Jace",20444),("Carson",20375),("August",20323),("Amir",20129),
("Luka",20094),("Myles",19975),("Damian",19855),("Emmett",19429),("Kayden",19425),
("River",19236),("Connor",19074),("Declan",18742),("Vincent",18653),("Atlas",18576),
("Harrison",18397),("Ryder",18395),("Jaxson",18171),("Adriel",18150),("Sawyer",17914),
("Giovanni",17879),("Milo",17747),("Archer",17566),("Arthur",17519),("Evan",17014),
("Lorenzo",17011),("Jasper",16944),("Jonah",16935),("George",16661),("Emiliano",16562),
("Luis",16432),("Diego",16414),("Bryson",16371),("Nathaniel",16088),("Kingston",15867),
("Jason",15733),("Zion",15693),("Legend",15594),("Calvin",15419),("Carlos",15181),
("Graham",15179),("Chase",15097),("Juan",15028),("Cole",14823),("Malachi",14631),
("Dean",14496),("Brayden",14487),("Braxton",14215),("Jude",14212),("Matteo",14188),
("Elliot",14126),("Leon",14110),("Ivan",14080),("Ashton",13993),("Jayce",13879),
("Rhett",13652),("Max",13641),("Ace",13624),("Elliott",13551),("Hayden",13512),
("Dawson",13322),("Jesus",13238),("Zachary",13208),("Arlo",13151),("Ryker",13150),
("Tyler",13134),("Maxwell",13016),("Emmanuel",12863),("Ayden",12804),("Bentley",12662),
("Charlie",12649),("Antonio",12619),("Judah",12583),("Kaiden",12561),("Amari",12427),
("Beckett",12283),("Alan",12170),("Camden",12139),("Emilio",12063),("Matias",12024),
("Kevin",11946),("Maddox",11843),("Nicolas",11843),("Finn",11805),("Justin",11799),
("Tucker",11688),("Barrett",11675),("Felix",11654),("Messiah",11617),("Jesse",11600),
("Miguel",11530),("Zayden",11327),("Alejandro",11274),("Beckham",11175),("Alex",11154)]
SSA_GIRLS = [("Olivia",95853),("Emma",85652),("Charlotte",78055),("Amelia",76108),("Sophia",74758),
("Mia",68154),("Isabella",67643),("Ava",63350),("Evelyn",55734),("Harper",47509),
("Luna",46161),("Camila",45999),("Sofia",45288),("Eleanor",41966),("Elizabeth",41893),
("Gianna",39710),("Scarlett",38284),("Violet",38031),("Ella",37920),("Emily",37622),
("Chloe",37588),("Abigail",37379),("Aria",37059),("Penelope",37005),("Aurora",36888),
("Hazel",36638),("Avery",36617),("Nora",36567),("Lily",35872),("Ellie",35725),
("Mila",35670),("Layla",35046),("Eliana",33359),("Madison",32429),("Isla",32186),
("Grace",31533),("Nova",31518),("Zoe",31129),("Lucy",29759),("Riley",29219),
("Willow",28868),("Ivy",28572),("Emilia",28338),("Victoria",27560),("Stella",27117),
("Naomi",26665),("Hannah",26230),("Zoey",26222),("Elena",26192),("Leah",25044),
("Lillian",24902),("Valentina",24620),("Maya",24109),("Paisley",23546),("Delilah",23499),
("Addison",22797),("Everly",21822),("Natalie",21590),("Genesis",21524),("Sophie",21329),
("Sadie",21233),("Madelyn",21085),("Ruby",21013),("Josephine",20976),("Leilani",20964),
("Claire",20945),("Alice",20743),("Kinsley",20182),("Audrey",19760),("Adeline",19006),
("Kennedy",18779),("Autumn",18742),("Aaliyah",18666),("Lainey",18606),("Brooklyn",18458),
("Emery",18408),("Eloise",18040),("Caroline",17842),("Anna",17726),("Quinn",17572),
("Iris",17499),("Savannah",17482),("Hailey",17379),("Vivian",17340),("Clara",17277),
("Aubrey",17235),("Bella",17107),("Gabriella",17092),("Jade",17024),("Madeline",16988),
("Sarah",16944),("Cora",16879),("Maria",16862),("Allison",16860),("Liliana",16824),
("Lydia",16662),("Natalia",16548),("Athena",16536),("Ariana",16532),("Serenity",16483),
("Skylar",16436),("Ayla",16327),("Eden",16213),("Lyla",16195),("Melody",16013),
("Maeve",15893),("Nevaeh",15381),("Raelynn",15183),("Eva",15135),("Daisy",15042),
("Josie",14981),("Samantha",14737),("Rylee",14697),("Hadley",14395),("Parker",14334),
("Julia",14329),("Millie",14235),("Eliza",14227),("Rose",14187),("Lucia",14117),
("Piper",14037),("Brielle",13675),("Everleigh",13651),("Juniper",13644),("Alaia",13634),
("Margaret",13477),("Melanie",13337),("Charlie",13321),("Amara",13101),("Remi",13097),
("Peyton",13080),("Mary",12985),("Elliana",12831),("Arya",12786),("Cecilia",12773),
("Adalynn",12500),("Sienna",12482),("Georgia",12370),("Esther",12290),("Isabelle",12160),
("Alina",12138),("Catalina",11909),("Valerie",11875),("Magnolia",11815),("Emersyn",11709),
("Summer",11673),("Ashley",11626),("Juliette",11487),("Sloane",11475),("Freya",11354),
("Ximena",11294),("Kehlani",11283),("Emerson",11246),("Mackenzie",11221),("Valeria",11194),
("Margot",11061),("Ember",10992),("Genevieve",10882),("Reagan",10872),("Isabel",10871),
("Sage",10816),("Amaya",10744),("Blakely",10677),("Katherine",10675),("June",10606),
("Anastasia",10592),("Reese",10386),("Kaylee",10385),("Amira",10336),("Arianna",10312),
("Oakley",10227),("Brianna",10122),("Callie",10092),("Elsie",10081),("Ariella",10077),
("Ailany",10053),("Oaklynn",10013),("Olive",10000),("Andrea",9995),("Jasmine",9952),
("Alana",9922),("Rosalie",9907),("Bailey",9875),("Kylie",9866),("Alani",9825),
("River",9808),("Ruth",9746),("Adalyn",9660),("Sara",9558),("Ada",9495),
("Gemma",9428),("Alexandra",9421),("Molly",9221),("Norah",9203),("Faith",9090),
("Hallie",8971),("Phoebe",8928),("Khloe",8894),("Evangeline",8812),("Lilah",8801)]
# SSA Top 10 of 2025 (ssa.gov Popular Baby Names, read 7 Dec 2026)
SSA_2025_BOYS = ["Liam","Noah","Oliver","Theodore","Henry","James","Elijah","Mateo","William","Lucas"]
SSA_2025_GIRLS = ["Olivia","Charlotte","Emma","Amelia","Sophia","Mia","Isabella","Evelyn","Sofia","Eliana"]

POP = {}
for _lst, _g in ((SSA_BOYS, "M"), (SSA_GIRLS, "F")):
    for _i, (_n, _c) in enumerate(_lst, 1):
        POP.setdefault(slugify(_n), {})[_g] = (_i, _c)

NAV = [("Search names", "/names/"), ("Biblical names", "/lists/biblical-names/"),
       ("Trending (SSA)", "/lists/trending-names/"), ("Origins", "/origins/"),
       ("Guides", "/guides/"), ("My shortlist", "/shortlist/")]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fit_desc(desc):
    """Meta description fitted to 140-160 chars without inventing facts:
    long text is cut at a word boundary; short text gains only the
    site's standing, true promise."""
    desc = " ".join(desc.split())
    if len(desc) < 140:
        desc = (desc.rstrip(".") + ". Free on NameNest, with real etymology, "
                "honest origins and no invented meanings — meanings and "
                "origins only, never numerology or fortune-telling.")
    if len(desc) > 160:
        cut = desc[:161].rsplit(" ", 1)[0].rstrip(" ,;:—-")
        if len(cut) < 140:
            cut = desc[:157].rstrip(" ,;:—-") + "…"
        desc = cut
    assert 140 <= len(desc) <= 160, (len(desc), desc)
    return desc


def head(title, desc, path, ld_extra="", noindex=False):
    assert len(title) <= 60, (len(title), title)
    desc = fit_desc(desc)
    url = BASE + path
    ld = ""
    if path == "/":
        ld = '<script type="application/ld+json">' + json.dumps(
            {"@context": "https://schema.org", "@type": "WebSite",
             "name": BRAND, "url": BASE + "/", "inLanguage": "en",
             "publisher": {"@type": "Organization", "name": BRAND,
                           "logo": {"@type": "ImageObject", "url": BASE + "/logo.png"}},
             "potentialAction": {"@type": "SearchAction",
                                 "target": BASE + "/names/?q={search_term_string}",
                                 "query-input": "required name=search_term_string"}}) + '</script>' 
    robots = '<meta name="robots" content="noindex, follow">' if noindex else ''
    canon = '' if noindex else f'<link rel="canonical" href="{url}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{robots}{canon}
<meta name="google-site-verification" content="4cG-Xgdo_r61ClE7yeh8MrbAPYSqcxFUXi9z2Y-alfo">
<meta name="msvalidate.01" content="1E87C6B7FD19545AFC1FB12AB9DDC39A">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="NameNest — baby name meanings, honestly told">
<meta name="theme-color" content="{ACCENT}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{BASE}/og-image.png">
<meta name="twitter:image:alt" content="NameNest — baby name meanings, honestly told">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-48.png" sizes="48x48" type="image/png">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="/favicon-16.png" sizes="16x16" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/assets/css/style.css?v=rounded18">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@700;800;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
{ld}
{ld_extra}
</head>
<body>
<header class="site-head">
  <div class="head-in">
    <a class="brand" href="/"><img class="mark" src="/logo.svg" alt="" width="38" height="38"><span>Name<em>Nest</em></span></a>
    <nav>{''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)}</nav>
  </div>
</header>
<main>
"""


SISTERS = [
    ("Nomes do Brasil", "N", "#009739", "https://nomes-brasil.pages.dev", "Significado dos nomes — the same name database in Portuguese, for Brazil"),
    ("Whirlpop", "W", "#FF2E7E", "https://whirlpop.pages.dev", "Spin wheel & name picker — settle the final baby-name vote by spin"),
    ("Datemint", "D", "#6d34e0", "https://datemint.pages.dev", "Age & date calculators — work out due dates, ages and day counts"),
    ("WebMint", "W", "#25FB8E", "https://webmintpk.pages.dev", "All our free websites in one hub"),
]


def sisters():
    cards = "".join(
        f'<a class="sister-card" style="--sc:{c}" href="{u}">'
        f'<span class="sister-mark">{m}</span><span class="sister-body"><strong>{n}</strong>'
        f'<span>{d}</span></span><span class="sister-go">Open →</span></a>'
        for n, m, c, u, d in SISTERS)
    return f"""<section class="sisters">
  <span class="eyebrow">Keep exploring</span>
  <h2 style="margin-top:0">Related sites</h2>
  <div class="sister-grid">{cards}</div>
</section>
"""


# ------------------------------------------------------------ fleet directory
DIRECTORY = [('Study & Scholarships',
  [('ScholarPath', 'https://web.scholarpath.workers.dev', 'Scholarships for Pakistani students'),
   ('Scholarship Deadline Wire', 'https://scholarship-deadline-wire.pages.dev', 'Verified scholarship deadlines, dated'),
   ('Meritwala', 'https://meritwala.pages.dev', 'MDCAT merit calculator'),
   ('GradeHisab', 'https://gradehisab.pages.dev', 'GPA & CGPA calculator'),
   ('Typing Test Hub', 'https://typingtesthub.pages.dev', 'Typing speed test & courses'),
   ('FundsProof', 'https://fundsproof.pages.dev', 'Proof-of-funds calculator for visas')]),
 ('Travel & Visas',
  [('ETA Atlas', 'https://eta-atlas.pages.dev', 'ETA, ESTA & ETIAS checker'),
   ('Arrival Atlas', 'https://arrival-atlas.pages.dev', 'Digital arrival forms guide'),
   ('Travel Rules Wire', 'https://travel-rules-wire.pages.dev', 'Travel rules, dated changes'),
   ('Descent Atlas', 'https://citizenship-atlas.pages.dev', 'Citizenship by descent checker'),
   ('Work-Abroad Finder', 'https://work-abroad-finder.pages.dev', 'Work abroad by passport & age'),
   ('UAE Fines Hub', 'https://uae-fines-hub.pages.dev', 'UAE fines & overstay costs'),
   ('Gulf Settlement Wire', 'https://gulf-settlement-wire.pages.dev', 'Gulf gratuity & settlement rights'),
   ('PaperChain', 'https://paperchain.pages.dev', 'Apostille & attestation chain builder'),
   ('Family Rights Atlas', 'https://family-rights-atlas.pages.dev', 'Spouse & dependant rights abroad'),
   ('CertRoute', 'https://certroute.pages.dev', 'Vaccine certificate checker'),
   ('CanIPackIt', 'https://canipackit.pages.dev', 'Can I pack this food? Border checker')]),
 ('Creator Tools',
  [('CreatorFlow', 'https://creatorsflow-ai.pages.dev', 'Free tools for YouTubers'),
   ('SubtitleFlow', 'https://subtitleflow-ai.pages.dev', 'Subtitle tools & converters'),
   ('Creator Money Wire', 'https://creator-money-wire.pages.dev', 'YouTube pay & policy news'),
   ('YT Earnings', 'https://yt-earnings.pages.dev', 'YouTube money calculator'),
   ('PriceMyDeal', 'https://pricemydeal.pages.dev', 'Brand-deal price calculator'),
   ('CutMint', 'https://cutmint.pages.dev', 'Auto video editor in your browser'),
   ('SoundMint', 'https://soundmint-b7t.pages.dev', 'Beat maker & voice studio'),
   ('ToonMint', 'https://toonmint.pages.dev', 'Cartoon & animation maker'),
   ('PhotoMint', 'https://photomint.pages.dev', 'Photo editor & ID photos'),
   ('GuestMint', 'https://guestmint.pages.dev', 'Record podcast guests remotely'),
   ('ClipMint', 'https://clipmint-580.pages.dev', 'Shorts clipping & captions service')]),
 ('Money & Pakistan Tools',
  [('PakCalc', 'https://pakcalc.pages.dev', 'Pakistan income tax calculator'),
   ('BijliHisab', 'https://bijlihisab.pages.dev', 'Electricity bill calculator'),
   ('PhoneHisab', 'https://phonehisab.pages.dev', 'Mobile PTA tax calculator')]),
 ('Everyday Tools',
  [('Data File Workbench', 'https://datafileworkbench.pages.dev', 'Convert & clean data files'),
   ('PDF Tools Hub', 'https://pdftoolshub.pages.dev', 'PDF tools in your browser'),
   ('Image Tools Hub', 'https://imagetoolshub-38j.pages.dev', 'Image tools in your browser'),
   ('Text Tools Hub', 'https://texttoolshub.pages.dev', 'Word counter & text tools'),
   ('DraftMint', 'https://draftmint.pages.dev', 'Writing tools & word finder'),
   ('Datemint', 'https://datemint.pages.dev', 'Age & date calculators'),
   ('Qraftly', 'https://qraftly.pages.dev', 'QR code maker'),
   ('PehchanPhoto', 'https://pehchanphoto.pages.dev', 'ID photo maker')]),
 ('Fun & Entertainment',
  [('Playpocket', 'https://playpocket.pages.dev', '200 free browser games'),
   ('Dreamland', 'https://dreamlandhd.pages.dev', 'Free legal movies & anime'),
   ('Dreamland Audio', 'https://dreamland-audio.pages.dev', 'Free audiobooks read aloud'),
   ('AniMint', 'https://animint.pages.dev', 'Anime charts, seasons & manga'),
   ('Anime Watch-Order Wire', 'https://anime-watch-order-wire.pages.dev', 'Anime watch orders & filler skips'),
   ('Whirlpop', 'https://whirlpop.pages.dev', 'Spin wheel & name picker'),
   ('PartyMint', 'https://partymint.pages.dev', 'Multiplayer party games on phones')]),
 ('Names & Meanings',
  [('Nomes do Brasil', 'https://nomes-brasil.pages.dev', 'Significado dos nomes — baby name meanings in Portuguese')]),
 ('Hub', [('WebMint', 'https://webmintpk.pages.dev', 'All our sites in one hub')])]


def directory():
    groups = ""
    for gname, entries in DIRECTORY:
        links = "".join(
            f'<li><a href="{u}"><strong>{esc(n)}</strong> — {esc(l)}</a></li>'
            for n, u, l in entries)
        groups += f'<div class="fleet-group"><h3>{esc(gname)}</h3><ul>{links}</ul></div>'
    return ('<section class="fleet-dir" id="all-our-websites">\n'
            '  <span class="eyebrow">The WebMint fleet</span>\n'
            '  <h2 style="margin-top:0">All our websites</h2>\n'
            '  <p class="small">Every free tool and guide in the WebMint fleet — one family, no sign-ups.</p>\n'
            f'  <div class="fleet-grid">{groups}</div>\n'
            '</section>\n')


DISCLAIMER = ("Meanings follow the established etymology in standard name references "
              "(Behind the Name and classic onomastic dictionaries). Where scholars "
              "debate a name's origin, the page says so — no meaning is invented. "
              "NameNest publishes meanings and origins only: no lucky numbers, "
              "no numerology, no fortune-telling.")


def foot(with_directory=False):
    return f"""<div class="ad-slot" data-slot="page-bottom"></div>
</main>
{sisters()}
{ directory() if with_directory else ''}
<footer class="site-foot">
  <div class="foot-in">
  <p><strong>{BRAND}</strong> — the meaning, origin and pronunciation of {len(NAMES)} baby names. Checked {CHECKED}.</p>
  <p class="small">{DISCLAIMER}</p>
  <p class="small"><a href="/guides/">Guides</a> · <a href="/about/">About</a> · <a href="/privacy/">Privacy</a> · <a href="/#all-our-websites">All our websites</a></p>
  </div>
</footer>
<script src="/assets/js/ads.js" defer></script>
<script src="/assets/js/shortlist.js" defer></script>
</body>
</html>
"""


def breadcrumb_ld(items):
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + p}
                                for i, (n, p) in enumerate(items)]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>'


# 16 Dec 2026 ads audit: the 728x90 leader sits BELOW the hero, never
# above it (fleet pattern). head() no longer emits it; page() inserts
# it after the hero section, or at the top of the body on hero-less
# pages. The loader viewport-gates it on phones.
LEADER_SLOT = '<div class="ad-slot leader-slot" data-slot="page-top"></div>\n'


def _leader_below_hero(body):
    i = body.find('class="hero')
    if i == -1:
        i = body.find("hero-band")
    if i == -1:
        return LEADER_SLOT + body
    start = body.rfind("<section", 0, i)
    if start == -1:
        return LEADER_SLOT + body
    depth = 0
    for m in re.finditer(r"</?section\b[^>]*>", body[start:]):
        depth += -1 if m.group(0).startswith("</") else 1
        if depth == 0:
            end = start + m.end()
            return body[:end] + "\n" + LEADER_SLOT + body[end:]
    return LEADER_SLOT + body


def page(title, desc, path, body, ld_extra="", scripts="", noindex=False):
    body = _leader_below_hero(body)
    html = head(title, desc, path, ld_extra, noindex=noindex) + body + foot(with_directory=(path == "/"))
    if scripts:
        html = html.replace("</body>", scripts + "\n</body>")
    return html


def g_word(g):
    return {"M": "Boy", "F": "Girl", "U": "Unisex"}[g]


def g_phrase(g):
    return {"M": "a boy's name", "F": "a girl's name", "U": "a unisex name (used for boys and girls)"}[g]


def name_card(e):
    return (f'<a class="card" href="/names/{e["slug"]}/">'
            f'<span class="card-title">{esc(e["name"])}</span>'
            f'<span><span class="tag">{esc(e["origin"])}</span><span class="tag plain">{g_word(e["gender"])}</span></span>'
            f'<span class="card-ex">{esc(e["meaning"][:130])}…</span>'
            f'<span class="card-go">See meaning →</span></a>')


def similar_names(e, limit=8):
    same_origin = [x for x in NAMES if x["slug"] != e["slug"] and x["origin"] == e["origin"] and x["gender"] == e["gender"]]
    same_letter = [x for x in NAMES if x["slug"] != e["slug"] and x["slug"][0] == e["slug"][0]
                   and x["gender"] == e["gender"] and x not in same_origin]
    var_slugs = {v["slug"] for v in e["variant_links"]}
    # Rotate each pool by a stable offset from the slug so similar-name
    # links spread across the whole origin/letter group instead of all
    # pointing at its alphabetical head (early-alphabet names previously
    # collected 150+ inbound links while later names had as few as 3).
    def rotated(pool):
        pool = [x for x in pool if x["slug"] not in var_slugs]
        if not pool:
            return pool
        off = sum((i + 1) * ord(c) for i, c in enumerate(e["slug"])) % len(pool)
        return pool[off:] + pool[:off]
    pool = rotated(same_origin)[:4] + rotated(same_letter)[:4]
    return pool[:limit]


def pop_facts(e):
    """SSA popularity facts for the fact grid + body, as (rank_label, count) list."""
    pop = POP.get(e["slug"], {})
    out = []
    for g in ("M", "F"):
        if g in pop:
            rank, count = pop[g]
            out.append((g, rank, count))
    return out


def pop_text(e):
    """The same SSA facts as published on the name page, as one line for
    the search index / shortlist compare table. Empty when the name is
    not in the SSA 2020-2025 top 200 — never an invented ranking."""
    parts = []
    for g, rank, count in pop_facts(e):
        parts.append(f"#{rank} for {'boys' if g == 'M' else 'girls'} — "
                     f"{count:,} American babies were named {e['name']} between 2020 and 2025")
    return "; ".join(parts)


# ------------------------------------------------------- sibling matcher
# Style matching over the site's own published data only: origin, the
# style tags recorded in data_names.py (biblical / classic / nature /
# virtue / royal), SSA 2020-2025 popularity band, letter count, and
# syllable count taken from the published pronunciation. The browser
# tool (assets/js/sibling.js) mirrors this scoring exactly. No
# invented data — and, per the site rule, no numerology in the logic.
STYLE_TAGS = ("biblical", "classic", "nature", "virtue", "royal")
STYLE_PHRASE = {"biblical": "Both biblical names",
                "classic": "Both classic, timeless names",
                "nature": "Both nature names",
                "virtue": "Both virtue names",
                "royal": "Both royal names"}


def syllables_of(pron):
    first = pron.split(",")[0]
    return max(1, len([p for p in first.split("-") if p.strip()]))


def rank_of(e, prefer=None):
    """(rank, gender) from the SSA 2020-2025 top-200 data in POP, or
    (None, None) when the name is outside it. `prefer` picks the
    ranking recorded under one gender first."""
    pop = POP.get(e["slug"], {})
    if prefer and prefer in pop:
        return pop[prefer][0], prefer
    if e["gender"] in pop:
        return pop[e["gender"]][0], e["gender"]
    if pop:
        g = min(pop, key=lambda k: pop[k][0])
        return pop[g][0], g
    return None, None


def pop_band(rank):
    if rank is None:
        return 4
    if rank <= 10:
        return 0
    if rank <= 50:
        return 1
    if rank <= 100:
        return 2
    return 3


def sib_score(a, c, mode):
    """Score candidate c as a sibling name for anchor a. Returns
    (score, reasons) — every reason is a true, checkable statement
    about the two names' published data."""
    score = 0
    reasons = []
    if c["origin"] == a["origin"]:
        score += 3
        reasons.append(f"Same {a['origin']} origin")
    a_tags = set(a["tags"].split())
    c_tags = set(c["tags"].split())
    shared = [t for t in STYLE_TAGS if t in a_tags and t in c_tags]
    score += 2 * min(len(shared), 2)
    reasons += [STYLE_PHRASE[t] for t in shared]
    prefer = {"sister": "F", "brother": "M"}.get(mode)
    ra, ga = rank_of(a)
    rc, gc = rank_of(c, prefer)
    if ra is not None and rc is not None:
        ba, bc = pop_band(ra), pop_band(rc)
        if ba == bc:
            score += 2
        elif abs(ba - bc) == 1:
            score += 1
        if ba == bc or abs(ba - bc) == 1:
            reasons.append(f"Similar US popularity — {a['name']} #{ra} for "
                           f"{'boys' if ga == 'M' else 'girls'}, {c['name']} #{rc} for "
                           f"{'boys' if gc == 'M' else 'girls'} (SSA 2020–2025)")
    elif ra is None and rc is None:
        score += 1
        reasons.append("Both under the radar — outside the SSA top 200 for 2020–2025")
    la = len(a["name"].replace(" ", ""))
    lc = len(c["name"].replace(" ", ""))
    if la == lc:
        score += 2
        reasons.append(f"Same length — {la} letters")
    elif abs(la - lc) == 1:
        score += 1
        reasons.append(f"Nearly the same length — {la} and {lc} letters")
    sa, sc = syllables_of(a["pron"]), syllables_of(c["pron"])
    if sa == sc:
        score += 1
        reasons.append(f"Same rhythm — {sa} syllable{'s' if sa != 1 else ''}")
    if a["slug"][0] == c["slug"][0]:
        score += 1
        reasons.append(f"Both start with {a['slug'][0].upper()}")
    return score, reasons


def sibling_matches(a, mode, limit=12):
    """Top sibling suggestions for anchor a. mode is 'sister',
    'brother' or 'either'. Spelling variants of the anchor (and names
    the anchor is a variant of) are excluded — a variant is not a
    sibling name."""
    genders = {"sister": ("F", "U"), "brother": ("M", "U")}.get(mode, ("M", "F", "U"))
    prefer = {"sister": "F", "brother": "M"}.get(mode)
    var_slugs = {v["slug"] for v in a["variant_links"]} | {a["slug"]}
    scored = []
    for c in NAMES:
        if c["slug"] in var_slugs or c["gender"] not in genders:
            continue
        if a in c["variant_links"]:
            continue
        s, reasons = sib_score(a, c, mode)
        rc, _g = rank_of(c, prefer)
        scored.append((c, s, reasons, rc))
    scored.sort(key=lambda t: (-t[1], t[3] if t[3] is not None else 9999, norm(t[0]["name"])))
    return [(c, s, reasons) for c, s, reasons, _r in scored[:limit]]


def sib_card(c, reasons):
    chips = "".join(f'<span class="tag plain">{esc(r)}</span>' for r in reasons)
    return (f'<a class="card" href="/names/{c["slug"]}/">'
            f'<span class="card-title">{esc(c["name"])}</span>'
            f'<span><span class="tag">{esc(c["origin"])}</span>'
            f'<span class="tag plain">{g_word(c["gender"])}</span></span>'
            f'<span class="card-ex">{esc(c["meaning"][:130])}…</span>'
            f'<span class="sib-reasons">{chips}</span>'
            f'<span class="card-go">See meaning →</span></a>')


# ------------------------------------------------------- meaning guides
# Query-led hubs ("names that mean light" etc.) built ONLY from the
# published meaning text: a name is included when the guide word (or a
# listed form of it) appears as a whole word in its published meaning,
# minus hand-checked exclusions where the word is only a story detail
# or association rather than the name's meaning (e.g. Nicholas is the
# gift-giving bishop, but his name means "victory of the people").
# Counts are recomputed at build time — never hand-typed.
MEANING_GUIDES = [
    ("light", ["light", "moonlight", "sunlight"], set(),
     "Names whose published meaning contains “light” — most from the Latin lux family (Lucy, Lucia, Lucius), plus Ayla's halo of light, Dawn's first light of day, Nora's Arabic root Nur and Uriah, “the LORD is my light”. Where a root is one of several debated origins (Lana, Nora), the name page says so."),
    ("love", ["love", "loved", "beloved"],
     {"Adonis", "Beatrice", "Fatima", "Hamza", "Heidi", "Laura", "Layla",
      "Leander", "Rachel", "Rose", "Tatiana", "Valentine", "Vera"},
     "Names whose meaning itself is love or beloved — David, Erasmus and Jedediah (“beloved”), Amanda (“worthy of love”), Kara and Carina (“dear, beloved”), and Freya, named for the Norse goddess of love. Names merely linked to a love story (Layla, Rose, Valentine) are deliberately left out: their meanings are “night”, “rose” and “strong, healthy”."),
    ("peace", ["peace", "peaceful"], set(),
     "Names that mean peace or peaceful — Irene and Salem (“peace”), Solomon and Salome from the same root, Salim from the root of salaam, and the Germanic “peaceful ruler” family. Olive, Oliver and Olivia are included for the olive branch, the ancient symbol of peace; their pages state that link openly rather than claiming “peace” as the literal translation."),
    ("gift", ["gift", "gifts"], {"Nicholas"},
     "Names that mean “gift” — above all the “gift of God” family (Matthew, Theodore, Theo and their forms in Spanish and Italian), the Greek “good gift” Eudora, and Jesse. Nicholas is left out on purpose: he is the gift-giving saint, but his name means “victory of the people”."),
    ("strength", ["strength", "strong"], {"Samson"},
     "Names that mean strength or strong — Audrey (“noble strength”), Ethan (“enduring, strong, firm”), Hamza (“strong, steadfast”), the Gabriel family (“God is my strong man”) and the Latin Valeria/Valerie (“to be strong”). Samson is excluded: he was famous for his strength, but his name means “sun”."),
    ("brave", ["brave"], {"Esther"},
     "Names that mean brave — Andrew (“manly, brave”), Bernard (“brave as a bear”), Leonard and Leonardo (“brave lion”), Gerard (“brave spear”) and Wyatt (“brave in battle”). Esther is left out: she was a brave queen, but her name possibly means “star”."),
    ("grace", ["grace"], {"Willow"},
     "Names that mean grace — the Hannah/Anna family (“grace, favour”), Grace itself, Carissa (“grace, kindness”), Amara and Zain (“beauty, grace”). Willow is excluded: a graceful tree is a description, not the name's meaning."),
    ("wisdom", ["wisdom", "wise"],
     {"Abigail", "Alfred", "Ethan", "Hazel", "Nestor", "Olive", "Solomon"},
     "Names that mean wisdom or wise — Sophia, Sofia, Sophie and Sonia (“wisdom”), Athena, goddess of wisdom, Sage, Cato (“wise, shrewd”) and Quinn (“descendant of Conn — chief, wisdom”). Names of people famed for wisdom (Solomon, Alfred) are left out when wisdom is not what the name itself means."),
]


def meaning_group(words, exclude):
    pat = re.compile(r"\b(?:" + "|".join(words) + r")\b", re.I)
    return [e for e in NAMES if pat.search(e["meaning"]) and e["name"] not in exclude]


MEANING_GROUPS = {w: meaning_group(words, ex) for w, words, ex, _ in MEANING_GUIDES}
MEANING_OF = {}
for _w, _g in MEANING_GROUPS.items():
    for _e in _g:
        MEANING_OF.setdefault(_e["slug"], []).append(_w)

PAGES = {}


def search_box(placeholder="e.g. Olivia, Liam, Amara…"):
    return f"""<form class="searchbox" action="/names/" method="get" role="search">
  <label for="q">Search a name</label>
  <div class="searchrow">
    <input id="q" name="q" type="search" autocomplete="off" placeholder="{placeholder}">
    <button type="submit">Search</button>
  </div>
  <div id="search-results" class="search-results" aria-live="polite"></div>
</form>"""


def rank_rows(rank_names, gender):
    src = SSA_BOYS if gender == "M" else SSA_GIRLS
    counts = dict(src)
    rows = ""
    for i, n in enumerate(rank_names, 1):
        e = BY_SLUG.get(slugify(n))
        link = f'<a href="/names/{e["slug"]}/">{esc(n)}</a>' if e else esc(n)
        sig = f' — {esc(e["meaning"][:80])}…' if e else ""
        rows += f'<li><strong>#{i} {link}</strong>{sig}</li>'
    return f'<ol class="rank">{rows}</ol>'


# ------------------------------------------------------------------ home
biblical = [e for e in NAMES if "biblical" in e["tags"]]
classic = [e for e in NAMES if "classic" in e["tags"]]
nature = [e for e in NAMES if "nature" in e["tags"]]
short = [e for e in NAMES if len(e["name"].replace(" ", "")) <= 4]
top25_f = [BY_SLUG[slugify(n)] for n, _ in SSA_GIRLS[:25] if slugify(n) in BY_SLUG]
top25_m = [BY_SLUG[slugify(n)] for n, _ in SSA_BOYS[:25] if slugify(n) in BY_SLUG]

FAQ_ITEMS = [
    ("What does NameNest give me that other name sites don't?",
     "Two things: honesty and focus. Every meaning here is real etymology from standard name references — where scholars debate an origin, we say so instead of inventing a pretty story. And we publish meanings and origins only: no lucky numbers, no numerology charts, no fortune-telling dressed up as name advice."),
    ("Where does the popularity data come from?",
     "The US Social Security Administration (SSA), which publishes the names given to American babies from Social Security card applications. Our trending pages use the SSA's official rankings for 2020–2025 and its Top 10 of 2025, with the source cited on the page."),
    ("Why do some names show two origins or a debate?",
     "Because names travel. A name like Maya has genuine roots in Sanskrit, Greek and Hebrew at once, and some famous names (Arthur, Evelyn) have origins scholars still argue about. We show the debate rather than pretend certainty."),
    ("How do I search by meaning?",
     "Open the Search names page and use the “meaning keyword” box: type a word like light, strong, gift, peace or star and the list filters to names whose meanings contain it."),
]
FAQ_LD = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ_ITEMS]}, ensure_ascii=False) + '</script>')
FAQ_HTML = "<section class=\"band\">\n  <span class=\"eyebrow\">Good to know</span>\n  <h2>Frequently asked questions</h2>\n" + "".join(
    f"  <h3>{esc(q)}</h3>\n  <p>{esc(a)}</p>\n" for q, a in FAQ_ITEMS) + "</section>"

# Hero product visual: a real name card built from the data itself —
# the #1 girls' name of 2025 (SSA), with its real meaning, origin,
# pronunciation and published SSA line. Nothing invented.
_show = BY_SLUG[slugify(SSA_2025_GIRLS[0])]
_show_rank = SSA_2025_GIRLS.index(_show["name"]) + 1
SHOWCASE = f"""
    <aside class="showcase" aria-label="Example name card: {esc(_show['name'])}">
      <span class="eyebrow">A real name card · #{_show_rank} for girls in the US, 2025</span>
      <div class="showcase-name">{esc(_show['name'])}</div>
      <p class="showcase-meaning">{esc(_show['meaning'])}</p>
      <div class="showcase-meta"><span class="tag">{esc(_show['origin'])}</span><span class="tag plain">{g_word(_show['gender'])}</span><span class="tag plain">{esc(_show['pron'])}</span></div>
      <p class="showcase-pop"><strong>US popularity:</strong> {esc(pop_text(_show))}.</p>
      <a class="btn" href="/names/{_show['slug']}/">See {esc(_show['name'])}'s full page →</a>
    </aside>"""

CLOSING = f"""
<section class="closing band bleed">
  <span class="eyebrow eyebrow-light">NameNest</span>
  <h2>Find a name you love — and know what it really means.</h2>
  <p>Search {len(NAMES)} names with real etymology, real pronunciation and real US popularity data — free, with no sign-up.</p>
  <p><a class="btn light" href="/names/">Search names →</a></p>
  <p class="fine">One honest limitation: popularity figures are US Social Security Administration data for 2020–2025 (top 200 per gender). A name outside that list shows no ranking here — we would rather show nothing than invent a number.</p>
</section>
"""

PAGES["index.html"] = page(
    "Baby Name Meanings — Origin & Pronunciation | NameNest",
    f"Discover the meaning of {len(NAMES)} baby names: real etymology, origin, pronunciation, variants and US popularity from Social Security data. Meanings and origins only — no lucky numbers, no numerology.",
    "/", f"""
<section class="hero hero-home">
  <div class="hero-grid">
    <div>
      <span class="eyebrow eyebrow-light">NameNest · Baby name meanings</span>
      <h1>Baby name meanings and origins</h1>
      <p class="lede">Find a name you love — and know exactly what it really means. Type a name and learn, in seconds, its meaning, where it comes from, how to say it — and how many American babies were given it. Real etymology only: no invented meanings, no lucky numbers, no numerology.</p>
      <div class="hero-panel">
        {search_box()}
        <p class="small"><strong>Free — no sign-up, no app, nothing to install.</strong> Save the names you like to <a href="/shortlist/">your shortlist</a> and compare them side by side.</p>
        <p class="small">Try: <a href="/names/olivia/">Olivia</a> · <a href="/names/liam/">Liam</a> · <a href="/names/theodore/">Theodore</a> · <a href="/names/freya/">Freya</a> · <a href="/names/amara/">Amara</a></p>
      </div>
    </div>
    {SHOWCASE}
  </div>
  <div class="proof-row">
    <div class="stat"><b>{len(NAMES)}</b><span>names with real meanings</span></div>
    <div class="stat"><b>{len(ORIGINS)}</b><span>origins covered</span></div>
    <div class="stat"><b>{len(POP)}</b><span>names with real US SSA rankings, 2020–2025</span></div>
    <div class="stat"><b>0</b><span>lucky numbers or numerology — ever</span></div>
  </div>
</section>
<section class="band after-hero">
  <span class="eyebrow">Official rankings</span>
  <h2>Top 10 names of 2025 (US)</h2>
  <p>The newest official ranking from the US Social Security Administration. Tap any name for its meaning.</p>
  <h3>Girls</h3>
  {rank_rows(SSA_2025_GIRLS, "F")}
  <h3>Boys</h3>
  {rank_rows(SSA_2025_BOYS, "M")}
  <p><a href="/lists/trending-names/">Full trending list — the top names of the 2020s so far →</a></p>
</section>
<section class="band band-tint bleed">
  <span class="eyebrow">Most popular</span>
  <h2>Most popular girls' names</h2>
  <div class="cards">
    {''.join(name_card(e) for e in top25_f[:8])}
  </div>
</section>
<section class="band">
  <span class="eyebrow">Most popular</span>
  <h2>Most popular boys' names</h2>
  <div class="cards">
    {''.join(name_card(e) for e in top25_m[:8])}
  </div>
</section>
<div class="ad-slot" data-slot="home-after-popular"></div>
<section class="band band-tint bleed">
  <span class="eyebrow">Your shortlist</span>
  <h2>Keep the names you love: your shortlist</h2>
  <p>Choosing is comparing. Tap <strong>“Save to my shortlist”</strong> on any name page and your favourites are kept on this device — then open <a href="/shortlist/">My shortlist</a> to see them side by side (meaning, origin, pronunciation and the same SSA popularity figures published on their pages) and print a clean announcement-style list to share. Saved only in your browser: no account, and nothing leaves your device.</p>
  <p><a class="btn" href="/shortlist/">Open my shortlist →</a></p>
</section>
<section class="band">
  <span class="eyebrow">Sibling matcher</span>
  <h2>One name chosen? Find the one that goes with it.</h2>
  <p>Our sibling matcher pairs a name you have already chosen with brother and sister names that sit well beside it — the same origin or style, a similar length and rhythm, and a similar level of US popularity, all computed from the same checked data as our name pages. Try <a href="/sibling-matcher/?name=olivia">sibling names for Olivia</a>, <a href="/sibling-matcher/?name=liam">for Liam</a> or <a href="/sibling-matcher/?name=noah">for Noah</a>.</p>
  <p><a class="btn" href="/sibling-matcher/">Open the sibling matcher →</a></p>
</section>
<section class="band">
  <span class="eyebrow">Curated lists</span>
  <h2>Lists for choosing a name</h2>
  <div class="cards">
    <a class="card" href="/lists/biblical-names/"><span class="card-title">Biblical names</span><span class="card-ex">{len(biblical)} names from the Bible, from Aaron to Zipporah, each with its meaning and story.</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/short-names/"><span class="card-title">Short names</span><span class="card-ex">{len(short)} names of four letters or fewer — short, strong and easy to spell: Liam, Isla, Ezra, Nora…</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/classic-names/"><span class="card-title">Classic names</span><span class="card-ex">{len(classic)} timeless names that never date: Elizabeth, James, Charlotte, William…</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/nature-names/"><span class="card-title">Nature names</span><span class="card-ex">{len(nature)} names from the natural world: rivers, trees, flowers, stars and seasons.</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/girl-names/"><span class="card-title">Girl names A–Z</span><span class="card-ex">Every girl's name in the database, with meaning, origin and pronunciation.</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/boy-names/"><span class="card-title">Boy names A–Z</span><span class="card-ex">Every boy's name in the database, with meaning, origin and pronunciation.</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/unisex-names/"><span class="card-title">Unisex names</span><span class="card-ex">{sum(1 for e in NAMES if e["gender"] == "U")} gender-neutral names used for boys and girls, with meanings.</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/virtue-names/"><span class="card-title">Virtue names</span><span class="card-ex">{sum(1 for e in NAMES if "virtue" in e["tags"].split())} names that carry a quality — Grace, Faith and their kin.</span><span class="card-go">See the list →</span></a>
    <a class="card" href="/lists/royal-names/"><span class="card-title">Royal names</span><span class="card-ex">{sum(1 for e in NAMES if "royal" in e["tags"].split())} names borne by kings, queens and royal houses, with meanings.</span><span class="card-go">See the list →</span></a>
  </div>
</section>
<section class="band">
  <span class="eyebrow">Names by meaning</span>
  <h2>Names that mean…</h2>
  <p>Choosing by meaning? These guides collect every name in the database whose published meaning carries the word — recomputed from the data, with look-alikes that only touch the idea in a story left out and the reason stated.</p>
  <div class="cards">
    {''.join(f'<a class="card" href="/guides/names-that-mean-{w}/"><span class="card-title">Names that mean {w}</span><span class="card-ex">{len(MEANING_GROUPS[w])} names — e.g. {", ".join(esc(x["name"]) for x in MEANING_GROUPS[w][:4])}.</span><span class="card-go">See the guide →</span></a>' for w, _words, _ex, _note in MEANING_GUIDES)}
  </div>
  <p><a href="/guides/how-to-choose-a-baby-name/">How to choose a baby name →</a> · <a href="/guides/choosing-a-middle-name/">Choosing a middle name →</a> · <a href="/guides/rare-unique-baby-names/">Rare &amp; unique baby names →</a> · <a href="/guides/">All guides →</a></p>
</section>
<section class="band band-tint bleed">
  <span class="eyebrow">A to Z</span>
  <h2>Browse A to Z</h2>
  <p class="az">{' · '.join(f'<a href="/letter/{l.lower()}/">{l}</a>' for l in LETTERS)}</p>
</section>
{FAQ_HTML}
<section class="band">
  <span class="eyebrow">Answer in 10 seconds</span>
  <h2>When should a Muslim baby be named?</h2>
  <p>Many families name the baby on the seventh day, often with the aqiqah. Naming earlier is also practised. If you want a religious ruling for your situation, ask a scholar you trust.</p>
  <h3>What makes a name an Islamic name?</h3>
  <p>Mainly a good meaning and respectful associations. It does not have to be Arabic — names from many languages are used by Muslim families.</p>
  <h3>What are good Quranic names for a baby girl or boy?</h3>
  <p>Start with names whose meaning you love, then check whether the name appears in the Qur’an using a trusted source. Our Arabic-origin list gives meaning and pronunciation for each name.</p>
  <p><a href="/guides/when-should-muslim-baby-be-named/">Read the Islamic naming guide →</a> · <a href="/origin/arabic/">Arabic-origin names</a> · <a href="/names/aisha/">Aisha — meaning</a> · <a href="/names/fatima/">Fatima — meaning</a></p>
</section>
{CLOSING}
""", FAQ_LD, scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script>')

# ------------------------------------------------------------------ name page
for e in NAMES:
    letter = e["slug"][0].upper()
    variants_html = ""
    if e["variants"]:
        chips = []
        for v in e["variants"]:
            vs = slugify(v)
            if vs in BY_SLUG and vs != e["slug"]:
                chips.append(f'<a class="tag" href="/names/{vs}/">{esc(v)}</a>')
            else:
                chips.append(f'<span class="tag plain">{esc(v)}</span>')
        variants_html = f'<h2>Variants &amp; spellings</h2><p>{" ".join(chips)}</p>'
    famous_html = f'<h2>Famous bearers</h2><p>{esc(e["famous"])}</p>' if e["famous"] else ""
    sims = similar_names(e)
    sims_html = ""
    if sims:
        sims_html = ('<h2>Similar names</h2><div class="cards">' +
                     "".join(name_card(x) for x in sims) + "</div>")
    biblical_note = '<p><span class="tag">Biblical name</span></p>' if "biblical" in e["tags"] else ""
    pops = pop_facts(e)
    pop_fact = ""
    pop_body = ""
    if pops:
        g0, r0, c0 = pops[0]
        pop_fact = (f'<div class="fact"><div class="f-label">US popularity</div>'
                    f'<div class="f-value">#{r0} for {"boys" if g0 == "M" else "girls"}, 2020–2025</div></div>')
        lines = []
        for g, r, c in pops:
            lines.append(f'#{r} for {"boys" if g == "M" else "girls"} — {c:,} American babies were named '
                         f'{esc(e["name"])} between 2020 and 2025.')
        pop_body = ('<h2>How popular is ' + esc(e["name"]) + '?</h2><p>' + " ".join(lines) +
                    ' Source: US Social Security Administration baby-name data (top names of 2020–2025).</p>')
    gq = {"M": ("Is " + e["name"] + " a boy's or girl's name?",
                e["name"] + " is a boy's name."),
          "F": ("Is " + e["name"] + " a boy's or girl's name?",
                e["name"] + " is a girl's name."),
          "U": ("Is " + e["name"] + " a boy's or girl's name?",
                e["name"] + " is a unisex name, used for both boys and girls.")}[e["gender"]]
    faq = [
        (f"What does the name {e['name']} mean?",
         f"{e['name']} means {e['meaning']}. It is {g_phrase(e['gender'])} of {e['origin']} origin."),
        gq,
        (f"How do you pronounce {e['name']}?",
         f"{e['name']} is pronounced {e['pron']} (capital letters show the stressed syllable)."),
        (f"What origin is the name {e['name']}?",
         f"{e['name']} is of {e['origin']} origin. " + (e["meaning"][0].upper() + e["meaning"][1:] if e["meaning"] else "")),
    ]
    faq_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}, ensure_ascii=False) + '</script>')
    article_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Article",
        "headline": f"{e['name']} name meaning",
        "description": e["meaning"],
        "image": BASE + "/og-image.png",
        "inLanguage": "en",
        "dateModified": "2026-12-11",
        "author": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
        "publisher": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
        "mainEntityOfPage": BASE + f"/names/{e['slug']}/"}, ensure_ascii=False) + '</script>')
    crumb = breadcrumb_ld([(BRAND, "/"), ("Names", "/names/"),
                           (f"Names with {letter}", f"/letter/{letter.lower()}/"),
                           (e["name"], f"/names/{e['slug']}/")])
    browse = []
    if e["gender"] == "F":
        browse.append(("Girl names A–Z", "/lists/girl-names/"))
    elif e["gender"] == "M":
        browse.append(("Boy names A–Z", "/lists/boy-names/"))
    else:
        browse.append(("Unisex names", "/lists/unisex-names/"))
    for tag, label, href in (("biblical", "Biblical names", "/lists/biblical-names/"),
                             ("classic", "Classic names", "/lists/classic-names/"),
                             ("nature", "Nature names", "/lists/nature-names/"),
                             ("virtue", "Virtue names", "/lists/virtue-names/"),
                             ("royal", "Royal names", "/lists/royal-names/")):
        if tag in e["tags"].split():
            browse.append((label, href))
    if len(e["name"].replace(" ", "")) <= 4:
        browse.append(("Short names", "/lists/short-names/"))
    if pops:
        browse.append(("Trending names (SSA)", "/lists/trending-names/"))
    for w in MEANING_OF.get(e["slug"], []):
        browse.append((f"Names that mean {w}", f"/guides/names-that-mean-{w}/"))
    browse.append((f"{e['origin']} names", f"/origin/{slugify(e['origin'])}/"))
    browse.append((f"Names starting with {letter}", f"/letter/{letter.lower()}/"))
    browse_html = ('<section><h2>Browse more names like ' + esc(e["name"]) + '</h2><p>' +
                   " ".join(f'<a class="tag" href="{h}">{esc(t)}</a>' for t, h in browse) +
                   '</p></section>')
    body = f"""
<nav class="crumbs"><a href="/">Home</a> › <a href="/names/">Names</a> › <a href="/letter/{letter.lower()}/">Names with {letter}</a> › <strong>{esc(e['name'])}</strong></nav>
<section class="hero hero-name">
  <span class="kicker">Name meaning</span>
  <h1>{esc(e['name'])}</h1>
  {biblical_note}
  <p class="lede">{esc(e['meaning'])}</p>
  <p class="name-actions"><button type="button" class="btn save-btn" data-save-slug="{e['slug']}">Save to my shortlist</button>
  <button type="button" class="btn dark" data-speak="{esc(e['name'])}">Hear the name</button>
  <button type="button" class="btn dark" data-share data-share-title="{esc(e['name'])} name meaning — NameNest">Share this name</button></p>
  <p class="small">Shortlist saved only on this device — no account, nothing sent anywhere. “Hear the name” uses your device's own voice, so it may differ from the pronunciation guide above.</p>
</section>
<div class="fact-grid">
  <div class="fact"><div class="f-label">Meaning</div><div class="f-value">{esc(e['meaning'].split('—')[0].split(';')[0][:90])}</div></div>
  <div class="fact"><div class="f-label">Origin</div><div class="f-value"><a href="/origin/{slugify(e['origin'])}/">{esc(e['origin'])}</a></div></div>
  <div class="fact"><div class="f-label">Gender</div><div class="f-value">{g_word(e['gender'])}</div></div>
  <div class="fact"><div class="f-label">Pronunciation</div><div class="f-value">{esc(e['pron'])}</div></div>
  {pop_fact}
  <div class="fact"><div class="f-label">Letters</div><div class="f-value">{len(e['name'].replace(' ', ''))} letters · starts with {letter}</div></div>
</div>
<section>
  <h2>The meaning of {esc(e['name'])}</h2>
  <p>{esc(e['name'])} is {g_phrase(e['gender'])} of {esc(e['origin'])} origin that means {esc(e['meaning'])}. It is one of the {len(NAMES)} names in our database — every one checked against standard name references, with debated origins stated openly.</p>
  {pop_body}
  <div class="ad-slot" data-slot="name-after-meaning"></div>
  {variants_html}
  {famous_html}
</section>
<section>
  <h2>Questions about {esc(e['name'])}</h2>
  {''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in faq)}
</section>
{sims_html}
<section>
  <h2>Sibling names for {esc(e['name'])}</h2>
  <p>Expecting another baby? Our <a href="/sibling-matcher/?name={e['slug']}">sibling matcher</a> pairs {esc(e['name'])} with brother and sister names matched on origin, style, length, rhythm and US popularity — computed from the same published data as this page.</p>
  <p><a class="btn" href="/sibling-matcher/?name={e['slug']}">Find sibling names for {esc(e['name'])} →</a></p>
</section>
{browse_html}
"""
    PAGES[f"names/{e['slug']}/index.html"] = page(
        f"{e['name']} Name Meaning, Origin & Pronunciation",
        f"{e['name']}: {e['meaning']}. {e['origin']} origin, {g_phrase(e['gender'])}. Pronounced {e['pron']}. See variants and similar names.",
        f"/names/{e['slug']}/", body, faq_ld + article_ld + crumb)

# ------------------------------------------------------------------ search / browse
PAGES["names/index.html"] = page(
    "Search Baby Names A–Z by Meaning | NameNest",
    f"Search {len(NAMES)} baby names by name, gender, origin, first letter or meaning keyword. Instant results, with meaning, origin and pronunciation for every name.",
    "/names/", f"""
<section class="hero">
  <span class="kicker">Full database · {len(NAMES)} names</span>
  <h1>Search <span class="hl">names</span></h1>
  <p class="lede">Search by name, or filter by gender, origin and first letter. You can also search by <strong>meaning</strong> — type a word like “light”, “strong” or “gift” in the meaning box.</p>
  {search_box()}
  <div class="filters">
    <label>Gender
      <select id="f-gender"><option value="">All</option><option value="F">Girls</option><option value="M">Boys</option><option value="U">Unisex</option></select></label>
    <label>Origin
      <select id="f-origin"><option value="">All</option>{''.join(f'<option value="{esc(o)}">{esc(o)}</option>' for o in ORIGINS)}</select></label>
    <label>Letter
      <select id="f-letter"><option value="">All</option>{''.join(f'<option value="{l}">{l}</option>' for l in LETTERS)}</select></label>
    <label>Meaning keyword
      <input id="f-meaning" type="search" autocomplete="off" placeholder="e.g. light, strong, gift"></label>
  </div>
  <p id="filter-count" class="small"></p>
  <div id="filter-results" class="cards"></div>
</section>
<section>
  <h2>Browse by meaning</h2>
  <p>{' · '.join(f'<a href="/guides/names-that-mean-{w}/">Names that mean {w}</a> ({len(MEANING_GROUPS[w])})' for w, _words, _ex, _note in MEANING_GUIDES)}</p>
  <p>Or read <a href="/guides/how-to-choose-a-baby-name/">how to choose a baby name</a> and <a href="/guides/choosing-a-middle-name/">choosing a middle name</a>.</p>
</section>
<section>
  <h2>All names A to Z</h2>
  <p class="az">{' · '.join(f'<a href="/letter/{l.lower()}/">{l}</a>' for l in LETTERS)}</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Search names", "/names/")]),
    scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script>')

# ------------------------------------------------------------------ letters
for L in LETTERS:
    group = [e for e in NAMES if e["slug"][0].upper() == L]
    _nb = sum(1 for e in group if e["gender"] == "M")
    _ng = sum(1 for e in group if e["gender"] == "F")
    _nu = sum(1 for e in group if e["gender"] == "U")
    PAGES[f"letter/{L.lower()}/index.html"] = page(
        f"Baby Names Starting with {L} — Meanings | NameNest",
        f"{len(group)} baby names starting with the letter {L} ({_ng} girls, {_nb} boys, {_nu} unisex), with the meaning, origin and pronunciation of each name.",
        f"/letter/{L.lower()}/", f"""
<section class="hero">
  <span class="kicker">Letter {L} · {len(group)} names</span>
  <h1>Baby names starting with <span class="hl">{L}</span></h1>
  <p class="lede">Every name in the database starting with the letter {L} — {_ng} girl names, {_nb} boy names and {_nu} unisex — tap a name for its full meaning, origin and pronunciation. Choosing by meaning instead? Try the <a href="/guides/">names-that-mean guides</a>, or <a href="/names/">search all {len(NAMES)} names</a>.</p>
</section>
<div class="cards">{''.join(name_card(e) for e in group)}</div>
<section><h2>Other letters</h2>
<p class="az">{' · '.join(f'<a href="/letter/{l.lower()}/">{l}</a>' for l in LETTERS)}</p></section>
""", breadcrumb_ld([(BRAND, "/"), (f"Names with {L}", f"/letter/{L.lower()}/")]))

# ------------------------------------------------------------------ origins
origin_groups = {o: [e for e in NAMES if e["origin"] == o] for o in ORIGINS}
PAGES["origins/index.html"] = page(
    "Baby Names by Origin | NameNest",
    "Browse baby names by origin: Hebrew, Greek, Latin, Germanic, Irish, Spanish, Arabic, Sanskrit and many more.",
    "/origins/", f"""
<section class="hero">
  <span class="kicker">{len(ORIGINS)} origins</span>
  <h1>Names by <span class="hl">origin</span></h1>
  <p class="lede">Every name was born in a language. Pick an origin and explore the names that come from it.</p>
</section>
<div class="cards">
{''.join(f'<a class="card" href="/origin/{slugify(o)}/"><span class="card-title">{esc(o)} names</span><span class="card-ex">{len(g)} names in the database — e.g. {", ".join(esc(x["name"]) for x in g[:4])}.</span><span class="card-go">Explore →</span></a>' for o, g in sorted(origin_groups.items(), key=lambda kv: -len(kv[1])))}
</div>
""", breadcrumb_ld([(BRAND, "/"), ("Origins", "/origins/")]))
for o, g in origin_groups.items():
    _nb = sum(1 for e in g if e["gender"] == "M")
    _ng = sum(1 for e in g if e["gender"] == "F")
    _nu = sum(1 for e in g if e["gender"] == "U")
    PAGES[f"origin/{slugify(o)}/index.html"] = page(
        f"{o} Baby Names with Meanings | NameNest",
        f"{len(g)} baby names of {o} origin ({_ng} girls, {_nb} boys, {_nu} unisex), each with its real meaning, pronunciation, variants and similar names.",
        f"/origin/{slugify(o)}/", f"""
<section class="hero">
  <span class="kicker">{esc(o)} origin · {len(g)} names</span>
  <h1><span class="hl">{esc(o)}</span> baby names</h1>
  <p class="lede">Every name in the database of {esc(o)} origin — {_ng} girl names, {_nb} boy names and {_nu} unisex — tap a name for its full meaning, pronunciation and similar names. Browse <a href="/origins/">all {len(ORIGINS)} origins</a> or <a href="/names/">search by meaning keyword</a>.</p>
</section>
<div class="cards">{''.join(name_card(e) for e in g)}</div>
""", breadcrumb_ld([(BRAND, "/"), ("Origins", "/origins/"), (f"{o} names", f"/origin/{slugify(o)}/")]))

# ------------------------------------------------------------------ lists
def list_page(slug, title, desc, kicker, lede, group, extra="", path=None, crumb_parent=None):
    items_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "ItemList",
        "numberOfItems": len(group),
        "itemListElement": [{"@type": "ListItem", "position": i + 1,
                             "url": BASE + f"/names/{e['slug']}/", "name": e["name"]}
                            for i, e in enumerate(group[:60])]}, ensure_ascii=False) + '</script>')
    half = (len(group) + 1) // 2 if len(group) >= 8 else len(group)
    mid_slot = '<div class="ad-slot" data-slot="list-mid"></div>' if len(group) >= 8 else ""
    cards_html = ('<div class="cards">' + ''.join(name_card(e) for e in group[:half]) + "</div>"
                  + mid_slot +
                  ('<div class="cards">' + ''.join(name_card(e) for e in group[half:]) + "</div>" if half < len(group) else ""))
    path = path or f"/lists/{slug}/"
    crumbs = [(BRAND, "/")] + ([crumb_parent] if crumb_parent else []) + [(title.split(' — ')[0].split(' | ')[0], path)]
    return page(title, desc, path, f"""
<section class="hero">
  <span class="kicker">{kicker}</span>
  <h1>{esc(title.split(' — ')[0].split(' | ')[0])}</h1>
  <p class="lede">{lede}</p>
</section>
{extra}
{cards_html}
""", items_ld + breadcrumb_ld(crumbs))

PAGES["lists/biblical-names/index.html"] = list_page(
    "biblical-names",
    "Biblical Baby Names with Meanings | NameNest",
    f"{len(biblical)} names from the Bible, with the meaning in Hebrew or Greek and the story of each bearer.",
    f"{len(biblical)} names from the Bible",
    "Names that appear in the Bible — patriarchs, prophets, kings, apostles and the women of the biblical story — each with its meaning in the original language and its story.",
    biblical)
PAGES["lists/short-names/index.html"] = list_page(
    "short-names",
    "Short Baby Names with Meanings | NameNest",
    f"{len(short)} short baby names (four letters or fewer) with meaning and origin: punchy, modern and easy to spell.",
    f"{len(short)} names of 4 letters or fewer",
    "Short names are at the top of the charts: they are easy to say, easy to spell, and they pair well with long surnames. Here is every short name in our database, with its meaning.",
    short)
PAGES["lists/classic-names/index.html"] = list_page(
    "classic-names",
    "Classic Baby Names with Meanings | NameNest",
    f"{len(classic)} classic, timeless baby names with meaning and origin — names that have been loved for centuries.",
    f"{len(classic)} timeless names",
    "Classic names never go out of fashion — they were given to kings, queens, saints and grandparents, and they still sound right on a baby today.",
    classic)
PAGES["lists/nature-names/index.html"] = list_page(
    "nature-names",
    "Nature Baby Names with Meanings | NameNest",
    f"{len(nature)} nature baby names: flowers, trees, rivers, animals, seasons and stars, each with its meaning.",
    f"{len(nature)} names from nature",
    "Names drawn from the natural world — flowers and trees, rivers and seas, birds, seasons and the night sky.",
    nature)

girls = [e for e in NAMES if e["gender"] == "F"]
boys = [e for e in NAMES if e["gender"] == "M"]
PAGES["lists/girl-names/index.html"] = list_page(
    "girl-names",
    "Baby Girl Names A–Z with Meanings | NameNest",
    f"All {len(girls)} girl names in the database, A to Z, with meaning, origin and pronunciation.",
    f"{len(girls)} girl names",
    "Every girl's name in the database, in alphabetical order — from biblical classics to the names topping the US charts.",
    girls)
PAGES["lists/boy-names/index.html"] = list_page(
    "boy-names",
    "Baby Boy Names A–Z with Meanings | NameNest",
    f"All {len(boys)} boy names in the database, A to Z, with meaning, origin and pronunciation.",
    f"{len(boys)} boy names",
    "Every boy's name in the database, in alphabetical order — from patriarchs and kings to the names topping the US charts.",
    boys)

unisex = [e for e in NAMES if e["gender"] == "U"]
PAGES["lists/unisex-names/index.html"] = list_page(
    "unisex-names",
    "Unisex Baby Names with Meanings | NameNest",
    f"{len(unisex)} unisex, gender-neutral baby names used for boys and girls, each with its meaning, origin and pronunciation.",
    f"{len(unisex)} gender-neutral names",
    "Names used for both boys and girls — every unisex name in the database, in alphabetical order, each with its real meaning and origin. Where US Social Security data ranks a name for boys, for girls or for both, the name page shows the official figures.",
    unisex)
virtue = [e for e in NAMES if "virtue" in e["tags"].split()]
PAGES["lists/virtue-names/index.html"] = list_page(
    "virtue-names",
    "Virtue Baby Names with Meanings | NameNest",
    f"{len(virtue)} virtue baby names that carry a quality — grace, faith, kindness, courage — each with its meaning and origin.",
    f"{len(virtue)} names carrying a quality",
    "Virtue names carry a quality the parents hope for — a tradition with roots in Puritan England (Grace, Faith) and in many older languages besides. Every virtue name in the database is here, with the meaning that earns it the label; see also our guides to <a href=\"/guides/names-that-mean-grace/\">names that mean grace</a> and <a href=\"/guides/names-that-mean-brave/\">names that mean brave</a>.",
    virtue)
royal = [e for e in NAMES if "royal" in e["tags"].split()]
PAGES["lists/royal-names/index.html"] = list_page(
    "royal-names",
    "Royal Baby Names with Meanings | NameNest",
    f"{len(royal)} royal baby names borne by kings, queens and royal houses across history, each with its meaning and origin.",
    f"{len(royal)} names of kings and queens",
    "Names borne by kings, queens and royal houses — from biblical monarchs to the crowns of Europe and beyond. Every royal name in the database, with its meaning, origin and the famous bearers we could verify.",
    royal)

trend_extra = f"""
<section>
  <h2>Top 10 of 2025 — girls</h2>
  {rank_rows(SSA_2025_GIRLS, "F")}
  <h2>Top 10 of 2025 — boys</h2>
  {rank_rows(SSA_2025_BOYS, "M")}
  <div class="note-box">
    <h3 style="margin-top:0">Where these numbers come from</h3>
    <p>Both rankings are official US data. The Top 10 lists are the Social Security Administration's “Top Names of 2025”. The full lists below are the SSA's ranking of the most popular names of the 2020s so far (births 2020–2025), read from ssa.gov on {SSA_READ}. Counts are real registrations — no estimates.</p>
  </div>
</section>
"""
trend_group = []
for n, _ in SSA_GIRLS[:50] + SSA_BOYS[:50]:
    e = BY_SLUG.get(slugify(n))
    if e and e not in trend_group:
        trend_group.append(e)
PAGES["lists/trending-names/index.html"] = list_page(
    "trending-names",
    "Trending Baby Names — US SSA Data | NameNest",
    "The most popular baby names in the United States right now: the SSA Top 10 of 2025 and the top names of the 2020s, with the meaning of every name.",
    "Official US data · Social Security Administration",
    "These are the names America is actually choosing — the official Social Security rankings, not guesses. Tap any name for its meaning, origin and pronunciation.",
    trend_group, extra=trend_extra)


# ------------------------------------------------------------------ guides
def guide_article(title, desc, path, kicker, h1, body, faq):
    faq_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "FAQPage",
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
        ensure_ascii=False) + '</script>')
    art_ld = ('<script type="application/ld+json">' + json.dumps({
        "@context": "https://schema.org", "@type": "Article", "headline": h1,
        "description": desc, "image": BASE + "/og-image.png", "inLanguage": "en",
        "dateModified": "2026-12-11",
        "author": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
        "publisher": {"@type": "Organization", "name": BRAND, "url": BASE + "/"},
        "mainEntityOfPage": BASE + path}, ensure_ascii=False) + '</script>')
    faq_html = ('<section><h2>Frequently asked questions</h2>' +
                "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in faq) + "</section>")
    return page(title, desc, path, f"""
<nav class="crumbs"><a href="/">Home</a> › <a href="/guides/">Guides</a> › <strong>{esc(h1)}</strong></nav>
<section class="hero">
  <span class="kicker">{kicker}</span>
  <h1>{esc(h1)}</h1>
</section>
{body}
{faq_html}
""", faq_ld + art_ld + breadcrumb_ld([(BRAND, "/"), ("Guides", "/guides/"), (h1, path)]))


PAGES["guides/index.html"] = page(
    "Baby Name Guides — Choosing & Meanings | NameNest",
    "Practical baby-name guides from NameNest: how to choose a name, how to pick a middle name, and names grouped by meaning — light, love, peace, gift and more.",
    "/guides/", f"""
<section class="hero">
  <span class="kicker">Guides</span>
  <h1>Baby name <span class="hl">guides</span></h1>
  <p class="lede">How to choose well — and names grouped by the meaning you want to give. Every count on these pages is recomputed from the {len(NAMES)}-name database, and every meaning is the same checked etymology published on the name pages.</p>
</section>
<div class="cards">
  <a class="card" href="/guides/how-to-choose-a-baby-name/"><span class="card-title">How to choose a baby name</span><span class="card-ex">A calm, practical method: meaning first, then sound, spelling, popularity and the surname test.</span><span class="card-go">Read the guide →</span></a>
  <a class="card" href="/guides/rare-unique-baby-names/"><span class="card-title">Rare &amp; unique baby names</span><span class="card-ex">Uncommon names that are still easy to say and spell — with a picker built from real SSA popularity data.</span><span class="card-go">Find a rare name →</span></a>
  <a class="card" href="/guides/when-should-muslim-baby-be-named/"><span class="card-title">When should a Muslim baby be named?</span><span class="card-ex">The seventh day, aqiqah, and what makes a name Islamic — general information, not a religious ruling.</span><span class="card-go">Read the guide →</a>
  <a class="card" href="/guides/choosing-a-middle-name/"><span class="card-title">Choosing a middle name</span><span class="card-ex">Balance, honour names, initials and flow — with real pairings from the database.</span><span class="card-go">Read the guide →</span></a>
  {''.join(f'<a class="card" href="/guides/names-that-mean-{w}/"><span class="card-title">Names that mean {w}</span><span class="card-ex">{len(MEANING_GROUPS[w])} names — e.g. {", ".join(esc(x["name"]) for x in MEANING_GROUPS[w][:4])}.</span><span class="card-go">See the guide →</span></a>' for w, _words, _ex, _note in MEANING_GUIDES)}
</div>
<section>
  <h2>More ways to browse</h2>
  <p><a href="/lists/girl-names/">Baby girl names A–Z</a> · <a href="/lists/boy-names/">Baby boy names A–Z</a> · <a href="/lists/unisex-names/">Unisex names</a> · <a href="/lists/biblical-names/">Biblical names</a> · <a href="/lists/trending-names/">Trending names (SSA)</a> · <a href="/origins/">Names by origin</a> · <a href="/sibling-matcher/">Sibling name matcher</a></p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Guides", "/guides/")]))

PAGES["guides/how-to-choose-a-baby-name/index.html"] = guide_article(
    "How to Choose a Baby Name — A Practical Guide",
    "How to choose a baby name you will still love in twenty years: start with meaning, test the sound with your surname, check spelling, popularity and initials.",
    "/guides/how-to-choose-a-baby-name/", "Guide · Choosing a name",
    "How to choose a baby name", f"""
<section>
  <p class="lede">A name is the one gift your child will use every day of their life. This guide is the method we would give a friend: meaning first, then sound, spelling, popularity and the practical tests — using the free tools on this site at each step.</p>
  <h2>1. Start with the meaning, not the sound</h2>
  <p>Most parents fall for a sound, then look the meaning up afterwards — and sometimes get a surprise. Reverse it. Decide what you want the name to carry, then browse names that genuinely carry it: <a href="/guides/names-that-mean-light/">names that mean light</a>, <a href="/guides/names-that-mean-peace/">peace</a>, <a href="/guides/names-that-mean-strength/">strength</a>, <a href="/guides/names-that-mean-gift/">gift</a> and the other <a href="/guides/">meaning guides</a> collect exactly those names from our database. You can also <a href="/names/">search by meaning keyword</a> — type “light”, “strong” or “gift” in the meaning box.</p>
  <p>Check the meaning properly. Many name sites invent a pretty story, or attach a “lucky number” and numerology chart. A name's real meaning is its history in a language; where scholars debate it, an honest page says so. That is the standard every one of our {len(NAMES)} name pages is held to.</p>
  <h2>2. Say it out loud — with the surname</h2>
  <p>Say the full name as a teacher, a doctor's receptionist and a wedding announcer would. Listen for awkward rhymes, swallowed syllables where the first name ends and the surname begins, and initials that spell something unfortunate. Tap “Hear the name” on any name page to hear it spoken, and check the pronunciation guide — capital letters mark the stressed syllable.</p>
  <h2>3. Check the spelling burden</h2>
  <p>A name your child must spell out on every phone call is a small tax paid for life. That does not rule out distinctive spellings, but choose them knowingly. Each name page lists its variants and spellings, so you can see the standard form and its alternatives side by side.</p>
  <h2>4. Decide how popular is too popular</h2>
  <p>Popularity is a preference, not a quality score — a top-10 name is top-10 because thousands of parents loved it too. What matters is choosing with your eyes open. Our <a href="/lists/trending-names/">trending list</a> uses official US Social Security Administration data, and each name page in the SSA top 200 for 2020–2025 shows its real rank and how many American babies received it. A name with no ranking shown is outside that top 200 — we would rather show nothing than invent a number.</p>
  <h2>5. Think about siblings and the middle name</h2>
  <p>If this is not your first child, say the names together: similar length and rhythm usually sit well, and so does a shared origin or style. Our <a href="/sibling-matcher/">sibling matcher</a> computes exactly that from the published data. For the middle name, see <a href="/guides/choosing-a-middle-name/">choosing a middle name</a>.</p>
  <h2>6. Shortlist, compare, then live with it</h2>
  <p>Save your favourites with “Save to my shortlist” on any name page, then compare them side by side — meaning, origin, pronunciation and popularity — on <a href="/shortlist/">your shortlist</a> (kept only on your device). Then use the leading name for a week: introduce the bump by it, sign a pretend birthday card with it. The right name usually stops feeling like a decision and starts feeling like a fact.</p>
</section>
""", [
    ("How many names should be on a shortlist?",
     "Three to five is a comfortable number: enough to have a real choice if the baby does not suit the favourite, few enough to compare properly. Our shortlist page compares meaning, origin, pronunciation and US popularity side by side."),
    ("Is a popular name a bad choice?",
     "No. Popularity only means many other parents loved the same name. Check the official SSA ranking on the name page, decide whether sharing a classroom with another Olivia or Liam bothers you, and choose knowingly either way."),
    ("Should the meaning of a name matter?",
     "It is the part of the name that lasts longest — your child will look it up one day. Choosing a meaning you can proudly explain, from real etymology rather than an invented story or a numerology chart, is worth the few minutes it takes."),
])

PAGES["guides/choosing-a-middle-name/index.html"] = guide_article(
    "Choosing a Middle Name — Balance & Flow | NameNest",
    "How to choose a middle name that flows with the first name: length balance, honour names, initials, and real pairings from the NameNest database.",
    "/guides/choosing-a-middle-name/", "Guide · Middle names",
    "Choosing a middle name", f"""
<section>
  <p class="lede">The middle name is where you can honour family, balance the rhythm of a long first name with a short one (or the reverse), or use the name you love but would not quite put first. Here is how to choose one that works.</p>
  <h2>Balance the length</h2>
  <p>The most reliable pattern is contrast: a long first name takes a short middle name, and a short first name can carry a longer one. From our database, for example: <a href="/names/olivia/">Olivia</a> <a href="/names/grace/">Grace</a>, <a href="/names/liam/">Liam</a> <a href="/names/alexander/">Alexander</a>, <a href="/names/charlotte/">Charlotte</a> <a href="/names/rose/">Rose</a>, <a href="/names/noah/">Noah</a> <a href="/names/james/">James</a>. These are illustrations of the rhythm, not rankings — say your own combinations aloud with the surname and listen for the stress pattern.</p>
  <h2>Honour names</h2>
  <p>A grandparent's or parent's name as the middle name is the oldest tradition there is, and it frees the first name to be entirely the child's own. If the honour name feels dated in full, a variant can carry the same root — each name page lists variants, so you can trace, for example, how <a href="/names/elizabeth/">Elizabeth</a> and <a href="/names/eliza/">Eliza</a> connect before deciding.</p>
  <h2>Meaning pairs</h2>
  <p>Some parents pair meanings deliberately — a first name meaning “light” with a middle name meaning “gift”, for instance. The <a href="/guides/">names-that-mean guides</a> make this easy: pick the first name from one guide and the middle name from another, and check both meanings on their pages.</p>
  <h2>The practical checks</h2>
  <ul class="notes">
    <li><strong>Initials:</strong> write out all three initials and check they do not spell anything you would regret on a school bag.</li>
    <li><strong>Flow:</strong> avoid a middle name that starts with the same sound the first name ends with, unless you like the echo.</li>
    <li><strong>Two middles:</strong> perfectly legal in most places and a good way to honour both sides of a family — just check the full string fits on forms.</li>
    <li><strong>Say it in full:</strong> the complete name, out loud, as it will be read at graduations.</li>
  </ul>
  <p>Still deciding the first name? Start with <a href="/guides/how-to-choose-a-baby-name/">how to choose a baby name</a>, save candidates to <a href="/shortlist/">your shortlist</a>, and compare them side by side.</p>
</section>
""", [
    ("What middle name goes with a long first name?",
     "A short one usually flows best — one syllable after three or four. Olivia Grace and Charlotte Rose are classic examples of the pattern; our short-names list collects every name of four letters or fewer in the database."),
    ("Can a middle name honour a grandparent without using their exact name?",
     "Yes. A variant or a name sharing the same root honours the same person in a fresher form. Each name page lists its variants and spellings so you can trace the family of forms."),
    ("Do middle names need a good meaning too?",
     "Your child will look it up one day, so it is worth checking. Every name page here gives the real etymology — no invented meanings and no numerology."),
])


# Rare/unique guide (15 Dec 2026 fleet slot): rarity is DEFINED from
# published data only — a name counts as rare here when it is outside
# the SSA 2020-2025 top 200 for its gender (no POP entry). Counts and
# picker pools are recomputed at build time, never hand-typed.
RARE = [e for e in NAMES if e["slug"] not in POP]
RARE_F = [e for e in RARE if e["gender"] == "F"]
RARE_M = [e for e in RARE if e["gender"] == "M"]
RARE_U = [e for e in RARE if e["gender"] == "U"]
def _rare_pool(group, tag=None, short=False):
    pool = [e for e in group if (tag is None or tag in e["tags"].split())
            and (not short or len(e["name"].replace(" ", "")) <= 5)]
    return [{"n": e["name"], "s": e["slug"], "o": e["origin"],
             "m": e["meaning"][:90], "p": e["pron"]} for e in pool]
RARE_POOLS = {
    "F-any": _rare_pool(RARE_F), "M-any": _rare_pool(RARE_M), "U-any": _rare_pool(RARE_U),
    "F-short": _rare_pool(RARE_F, short=True), "M-short": _rare_pool(RARE_M, short=True),
    "U-short": _rare_pool(RARE_U, short=True),
    "F-nature": _rare_pool(RARE_F, "nature"), "M-nature": _rare_pool(RARE_M, "nature"),
    "U-nature": _rare_pool(RARE_U, "nature"),
    "F-classic": _rare_pool(RARE_F, "classic"), "M-classic": _rare_pool(RARE_M, "classic"),
    "U-classic": _rare_pool(RARE_U, "classic"),
    "F-virtue": _rare_pool(RARE_F, "virtue"), "M-virtue": _rare_pool(RARE_M, "virtue"),
    "U-virtue": _rare_pool(RARE_U, "virtue"),
}
PAGES["guides/rare-unique-baby-names/index.html"] = guide_article(
    "Rare & Unique Baby Names That Aren't Weird | NameNest",
    f"{len(RARE)} uncommon baby names outside the US SSA top 200, with real meanings — plus a picker for rare girl, boy and unisex names that are easy to say.",
    "/guides/rare-unique-baby-names/", "Guide · Rare names",
    "Rare & unique baby names that aren't weird", f"""
<section>
  <p class="lede">The sweet spot most parents want: a name your child will not share with three classmates, that nobody has to spell twice. This guide defines “rare” honestly, then lets you pick from real uncommon names with checked meanings.</p>
  <h2>Answer in 10 seconds</h2>
  <p><strong>What makes a name unique?</strong> Rare in real birth data, meaningful, easy to say after hearing it once, and suitable for an adult as well as a baby. <strong>How rare is too rare?</strong> If people cannot spell it after hearing it, or you must explain it every time, the rarity is costing your child daily effort — test it out loud before you commit.</p>
  <h2>How “rare” is measured on this page</h2>
  <p>We do not guess. A name counts as rare here only when it sits <strong>outside the US Social Security Administration top 200 for 2020–2025</strong> for its gender. That gives <strong>{len(RARE)} rare names</strong> in our {len(NAMES)}-name database — {len(RARE_F)} for girls, {len(RARE_M)} for boys and {len(RARE_U)} unisex. Outside the top 200 does not mean nobody uses it; it means it was not among the 200 most-given names of that gender in the US over those years. A name can be rare in the US and common in another country — check the origin on its page.</p>
  <h2>Find a rare name</h2>
  <p>Choose who it is for and a style. The picker draws only from the rare pool above; every result links to its full meaning, origin and pronunciation. Your pick is saved on this device only.</p>
  <div class="searchbox" role="group" aria-label="Rare name picker">
    <label for="rare-gender">For</label>
    <div class="searchrow">
      <select id="rare-gender"><option value="F">A girl</option><option value="M">A boy</option><option value="U">Either (unisex)</option></select>
      <select id="rare-style"><option value="any">Any style</option><option value="short">Short (5 letters or fewer)</option><option value="nature">Nature</option><option value="classic">Classic</option><option value="virtue">Virtue / quality</option></select>
      <button type="button" id="rare-go">Show me a rare name</button>
    </div>
    <div id="rare-out" aria-live="polite"><p>Tap the button — a rare name with its real meaning will appear here.</p></div>
    <p><button type="button" class="btn dark" id="rare-copy">Copy this pick</button></p>
  </div>
  <script>
  var RARE_POOLS = {json.dumps(RARE_POOLS, ensure_ascii=False)};
  (function() {{
    var out = document.getElementById('rare-out'), last = null;
    try {{ var saved = JSON.parse(localStorage.getItem('namenest-rare-pick') || 'null'); if (saved) {{ last = saved; render(saved, true); }} }} catch (e) {{}}
    function render(x, wasSaved) {{
      out.innerHTML = '<p><strong><a href="/names/' + x.s + '/">' + x.n + '</a></strong> · ' + x.o + ' · pronounced ' + x.p + '</p><p>' + x.m + '…</p>' + (wasSaved ? '<p><small>Your saved pick on this device.</small></p>' : '');
    }}
    document.getElementById('rare-go').addEventListener('click', function() {{
      var key = document.getElementById('rare-gender').value + '-' + document.getElementById('rare-style').value;
      var pool = RARE_POOLS[key] || [];
      if (!pool.length) {{ out.innerHTML = '<p>No rare names in that exact mix in our database — try “Any style”.</p>'; last = null; return; }}
      last = pool[Math.floor(Math.random() * pool.length)];
      render(last, false);
      try {{ localStorage.setItem('namenest-rare-pick', JSON.stringify(last)); }} catch (e) {{}}
    }});
    document.getElementById('rare-copy').addEventListener('click', function() {{
      if (!last) {{ out.innerHTML = '<p>Pick a name first, then copy it.</p>'; return; }}
      var text = last.n + ' — ' + last.m + ' (' + last.o + ') https://baby-names-e4f.pages.dev/names/' + last.s + '/';
      if (navigator.clipboard) navigator.clipboard.writeText(text);
      out.innerHTML += '<p><small>Copied.</small></p>';
    }});
  }})();
  </script>
  <h2>Popular vs rare — an honest comparison</h2>
  <div style="overflow-x:auto"><table>
    <tr><th></th><th>Popular (SSA top 200)</th><th>Rare (outside SSA top 200)</th></tr>
    <tr><th>Classroom</th><td>May share the name with classmates</td><td>Unlikely to share it in the US</td></tr>
    <tr><th>Spelling</th><td>Usually known without asking</td><td>Depends — choose a spelling people can guess</td></tr>
    <tr><th>Meaning</th><td>Same checked etymology either way</td><td>Same checked etymology either way</td></tr>
    <tr><th>Our honest limit</th><td colspan="2">Popularity here is US SSA 2020–2025 data only. It says nothing about other countries, and rarity never makes a meaning “luckier” — we publish no numerology.</td></tr>
  </table></div>
  <h2>The one-hearing test</h2>
  <ul class="notes">
    <li><strong>Say it once</strong> to three people and ask them to write it. If all three get it right, teachers will too.</li>
    <li><strong>Say the full name</strong> with your surname, as a teacher and as an announcer would.</li>
    <li><strong>Check the meaning properly</strong> on the name page — real etymology, debated origins stated, nothing invented.</li>
    <li><strong>Still love a popular name?</strong> Use it as the first name and put the rare one in the middle — see <a href="/guides/choosing-a-middle-name/">choosing a middle name</a>.</li>
  </ul>
  <p>Browse more: <a href="/lists/short-names/">short names</a> · <a href="/lists/nature-names/">nature names</a> · <a href="/lists/unisex-names/">unisex names</a> · <a href="/lists/trending-names/">trending names (SSA)</a> · <a href="/guides/how-to-choose-a-baby-name/">how to choose a baby name</a> · <a href="/shortlist/">your shortlist</a></p>
  <p class="small">Free · No sign-up · Picker runs on your device · Meanings and origins only — no lucky numbers, no numerology.</p>
</section>
""", [
    ("What makes a baby name unique?",
     "Rare in real birth data, with a meaning your child can proudly explain, easy to pronounce after hearing it once, and suitable for an adult as well as a baby."),
    ("How do you know a name is rare?",
     f"On this page, rare means outside the US Social Security Administration top 200 for 2020-2025 for that gender. That gives {len(RARE)} rare names in our database — {len(RARE_F)} girl, {len(RARE_M)} boy and {len(RARE_U)} unisex names."),
    ("Is a rare name better than a popular name?",
     "Neither is better. Popular names are easy to spell and familiar; rare names are distinctive but must pass the one-hearing spelling test. Choose with real popularity data, not a guess."),
])

# Muslim naming guide integrated into the generator 15 Dec 2026
# (was a hand-injected orphan page from 12 Dec; a rebuild would have
# wiped it). Content preserved; general information, not a ruling.
PAGES["guides/when-should-muslim-baby-be-named/index.html"] = guide_article(
    "When Should a Muslim Baby Be Named? Islamic Naming Guide",
    "When to name a Muslim baby, what makes a name Islamic, and how to choose a good-meaning name — with Arabic-origin names to browse.",
    "/guides/when-should-muslim-baby-be-named/", "Guide · Islamic naming",
    "When should a Muslim baby be named?", """
<section>
  <p class="lede">The short answer: many Muslim families name their baby on the seventh day, often alongside the aqiqah, but naming earlier is also practised. What matters most is choosing a name with a good meaning. This guide explains the common practice honestly — it is general information, not a religious ruling.</p>
  <h2>The seventh day — common practice, not the only option</h2>
  <p>Islamic tradition commonly associates naming with the seventh day after birth, the day many families also hold the aqiqah. Other families name the baby on the day of birth or soon after. Both practices exist among Muslims, so treat the seventh day as a well-known custom to discuss with your family and, if you want a ruling, a scholar you trust — not as a deadline this website can set for you.</p>
  <h2>What makes a name an Islamic name?</h2>
  <p>An Islamic name is not defined by language alone. A name can be Arabic, Persian, Turkish, Urdu or from another language entirely. Families usually look for three things:</p>
  <ul class="notes">
    <li>A good, clear meaning you would be happy for your child to carry.</li>
    <li>No bad or mocking meaning in any language your child will live in.</li>
    <li>Respectful associations — many parents choose names of prophets, companions and righteous people, or names mentioned in the Qur’an.</li>
  </ul>
  <p>Check the meaning and pronunciation on the name page before you decide, and say the full name out loud with your family name.</p>
  <h2>Qur’anic names vs Arabic names</h2>
  <p>“Qur’anic name” usually means a name that appears in the Qur’an. “Arabic name” only describes the language of origin — not every Arabic name appears in the Qur’an, and appearing in the Qur’an does not by itself tell you the meaning. Browse our <a href="/origin/arabic/">Arabic-origin names</a> for meaning and pronunciation, then verify any religious claim against a source you trust.</p>
  <p><a href="/origin/arabic/">Arabic-origin names</a> · <a href="/guides/how-to-choose-a-baby-name/">How to choose a baby name</a> · <a href="/names/aisha/">Aisha — meaning</a> · <a href="/names/fatima/">Fatima — meaning</a> · <a href="/shortlist/">Your shortlist</a></p>
  <p class="small">Free · No sign-up · Meanings and origins only — no lucky numbers, no numerology.</p>
</section>
""", [
    ("When should a Muslim baby be named?",
     "Many families name the baby on the seventh day, often with the aqiqah. Naming earlier is also practised. If you want a religious ruling for your situation, ask a scholar you trust."),
    ("What makes a name an Islamic name?",
     "Mainly a good meaning and respectful associations. It does not have to be Arabic — names from many languages are used by Muslim families."),
    ("What are good Quranic names for a baby girl or boy?",
     "Start with names whose meaning you love, then check whether the name appears in the Qur’an using a trusted source. Our Arabic-origin list gives meaning and pronunciation for each name."),
    ("What are the most popular Muslim baby names?",
     "Popularity varies by country and year, and we do not invent rankings. Browse Arabic-origin names and our meaning guides, and shortlist the names whose meanings fit your family."),
])

for _w, _words, _ex, _note in MEANING_GUIDES:
    _g = MEANING_GROUPS[_w]
    _ng = sum(1 for e in _g if e["gender"] == "F")
    _nb = sum(1 for e in _g if e["gender"] == "M")
    _nu = sum(1 for e in _g if e["gender"] == "U")
    _origins = sorted({e["origin"] for e in _g})
    _extra = f"""
<section>
  <h2>How this list was built</h2>
  <p>{esc(_note)}</p>
  <p>The list holds <strong>{len(_g)} names</strong> — {_ng} for girls, {_nb} for boys and {_nu} unisex — from {len(_origins)} origins ({esc(", ".join(_origins))}). It is recomputed from the published meaning of every name in the database each time the site is built, so the count can never drift from the pages below. Tap any name for its full meaning, pronunciation, variants and US popularity.</p>
  <p>Want a wider net? <a href="/names/">Search all {len(NAMES)} names by meaning keyword</a>, or browse the other <a href="/guides/">meaning guides</a>.</p>
</section>
"""
    PAGES[f"guides/names-that-mean-{_w}/index.html"] = list_page(
        f"names-that-mean-{_w}",
        f"Names That Mean {_w.capitalize()} — Meanings | NameNest",
        f"{len(_g)} baby names that mean {_w} ({_ng} girls, {_nb} boys, {_nu} unisex), each with its real meaning, origin and pronunciation — no invented meanings.",
        f"{len(_g)} names meaning {_w}",
        f"Every name in our database whose published meaning carries “{_w}” — checked etymology only, with names that merely touch the idea in a story left out and the reason stated below.",
        _g, extra=_extra, path=f"/guides/names-that-mean-{_w}/",
        crumb_parent=("Guides", "/guides/"))

# ------------------------------------------------------------------ shortlist
PAGES["shortlist/index.html"] = page(
    "My Shortlist — Compare Baby Names | NameNest",
    "Your saved baby names, compared side by side: meaning, origin, pronunciation and US SSA popularity. Saved only on this device — free, no sign-up.",
    "/shortlist/", f"""
<section class="hero">
  <span class="kicker">My shortlist · saved on this device only</span>
  <h1>My <span class="hl">shortlist</span></h1>
  <p class="lede">The names you saved, side by side — meaning, origin, pronunciation and the same US SSA popularity figures published on each name's page. Free, no sign-up.</p>
  <p class="small"><strong>Device-only:</strong> your shortlist is stored in this browser (local storage) and is never sent anywhere. It will not follow you to another phone or browser, and clearing browser data deletes it.</p>
</section>
<section class="no-print">
  <h2>Add a name</h2>
  <form class="searchbox" id="shortlist-add" role="search">
    <label for="q">Search a name to add</label>
    <div class="searchrow">
      <input id="q" type="search" autocomplete="off" placeholder="e.g. Olivia, Liam, Amara…">
      <button type="submit">Add top match</button>
    </div>
    <div id="search-results" class="search-results" aria-live="polite"></div>
  </form>
  <p class="small">You can also tap “Save to my shortlist” on any <a href="/names/">name page</a>.</p>
</section>
<section>
  <h2>Compare your names</h2>
  <p id="shortlist-empty" class="small">Nothing saved yet — search above, or open a name page and tap “Save to my shortlist”.</p>
  <div id="shortlist-compare"></div>
  <p class="no-print"><button type="button" class="btn dark" id="shortlist-clear">Clear the whole shortlist</button></p>
</section>
<section id="announcement" class="announce">
  <h2>Our shortlist</h2>
  <p class="small">Our favourite names so far — with what each one means. Made with NameNest from its published name data.</p>
  <div id="announcement-list"></div>
  <p class="no-print"><button type="button" class="btn" id="shortlist-print">Print this list</button> <button type="button" class="btn dark" id="shortlist-copy">Copy this list to share</button>
  <span class="small">Prints a clean announcement-style list — names and meanings only, built from the data above.</span></p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("My shortlist", "/shortlist/")]),
    scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script><script src="/assets/js/shortlist-page.js" defer></script>',
    noindex=True)

# ------------------------------------------------------------------ sibling matcher
def sib_example(anchor_slug, mode, heading, blurb):
    a = BY_SLUG[anchor_slug]
    cards = "".join(sib_card(c, reasons)
                    for c, _s, reasons in sibling_matches(a, mode, 6))
    return f"""
<section>
  <h2>{heading}</h2>
  <p>{blurb}</p>
  <div class="cards">{cards}</div>
  <p><a class="btn" href="/sibling-matcher/?name={anchor_slug}">Open the matcher with {esc(a['name'])} →</a></p>
</section>"""


SIB_FAQ = [
    ("Is this a compatibility score or numerology?",
     "No. The matcher compares published facts about two names — their origin, the style labels used across this site, their lengths, the syllables in their published pronunciations, and their rankings in the official US SSA data for 2020–2025. It makes no claim about personality, luck or destiny, and there is no lucky number anywhere in it. NameNest publishes meanings and origins only."),
    ("Why isn't the name I expected in the suggestions?",
     "Only the names in our database can be suggested, and spelling variants of your child's name are left out on purpose — a variant (Sophia for Sofia, say) is the same name in another spelling, not a sibling name. The matcher also favours names whose published data genuinely lines up, so a famous pairing that shares nothing on paper may not appear."),
    ("Where does the popularity matching come from?",
     "The same US Social Security Administration baby-name data published on every name page here: the official top 200 names per gender for 2020–2025. Names are grouped into popularity bands (top 10, top 50, top 100, top 200); names in the same or a neighbouring band score. A name outside the top 200 has no ranking — we never invent one — and two unranked names are matched as “under the radar” choices instead."),
]
SIB_FAQ_LD = ('<script type="application/ld+json">' + json.dumps({
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [{"@type": "Question", "name": q,
                    "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SIB_FAQ]}, ensure_ascii=False) + '</script>')

PAGES["sibling-matcher/index.html"] = page(
    "Sibling Name Matcher — Names That Go Together | NameNest",
    "Find sibling names that pair with a name you have already chosen — matched on origin, style, length, rhythm and real US SSA popularity. Free, no sign-up.",
    "/sibling-matcher/", f"""
<nav class="crumbs"><a href="/">Home</a> › <strong>Sibling matcher</strong></nav>
<section class="hero">
  <span class="kicker">Sibling name matcher</span>
  <h1>Sibling names that <span class="hl">go together</span></h1>
  <p class="lede">Already chosen one child's name? Type it here and NameNest suggests names for a brother or sister that pair well with it — matched on origin, style, length, rhythm and real US popularity, all from the same checked data as our name pages.</p>
  <form class="searchbox" id="sib-form" role="search">
    <label for="sib-q">Your child's name</label>
    <div class="searchrow">
      <input id="sib-q" type="search" autocomplete="off" placeholder="e.g. Olivia, Liam, Amara…">
      <button type="submit">Find matches</button>
    </div>
    <div id="sib-pick" class="search-results" aria-live="polite"></div>
  </form>
  <fieldset class="sib-modes">
    <legend>I'm looking for…</legend>
    <label><input type="radio" name="sib-mode" value="sister" checked> a sister</label>
    <label><input type="radio" name="sib-mode" value="brother"> a brother</label>
    <label><input type="radio" name="sib-mode" value="either"> either</label>
  </fieldset>
  <p class="small">Runs entirely in your browser — the name you type is never sent anywhere.</p>
</section>
<div id="sib-out" aria-live="polite"></div>
<div class="ad-slot" data-slot="sibling-after-tool"></div>
<section>
  <h2>How the matching works</h2>
  <p>Every suggestion is scored against your child's name on five things, all taken from the data published on this site — nothing is guessed, and no data is invented:</p>
  <ul class="notes">
    <li><strong>Origin</strong> — names born in the same language tend to sit naturally together, so a shared origin is the strongest signal.</li>
    <li><strong>Style</strong> — the style labels used across NameNest (biblical, classic, nature, virtue, royal). Two classic names, or two biblical names, usually feel like a set.</li>
    <li><strong>Popularity</strong> — each name's band in the official US SSA rankings for 2020–2025 (top 10, top 50, top 100, top 200). Names at a similar level of popularity feel like contemporaries; two names that are both outside the top 200 are matched as under-the-radar choices.</li>
    <li><strong>Length and rhythm</strong> — the letter count, and the syllables counted from the published pronunciation.</li>
    <li><strong>First letter</strong> — a small bonus when the two names start with the same letter.</li>
  </ul>
  <div class="note-box">
    <p style="margin:0"><strong>What a match means — and what it doesn't.</strong> A match is a <em>style</em> match computed from published data: it says these two names share an origin, a style, a shape and a level of popularity. It is not a prediction about your children, and it is not numerology — NameNest's standing rule is meanings and origins only, with no lucky numbers, ever. Spelling variants of your child's name are excluded on purpose: a variant is the same name in another spelling, not a sibling name.</p>
  </div>
</section>
{sib_example("olivia", "sister", "Example: sisters for Olivia",
              "Olivia has been the #1 girls' name in the US (SSA). Here is what the matcher pairs with it — the same computation the tool above runs live for any name in the database:")}
{sib_example("liam", "brother", "Example: brothers for Liam",
              "Liam is the #1 boys' name of the 2020s so far (SSA). Its top matches share its short, strong shape and its level of popularity:")}
{sib_example("noah", "sister", "Example: sisters for Noah",
              "The matcher works from any starting name — here it finds sister names that pair with a boy's name, Noah:")}
<section>
  <h2>Questions about the matcher</h2>
  {''.join(f'<h3>{esc(q)}</h3><p>{esc(a)}</p>' for q, a in SIB_FAQ)}
</section>
""", SIB_FAQ_LD + breadcrumb_ld([(BRAND, "/"), ("Sibling matcher", "/sibling-matcher/")]),
    scripts='<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/sibling.js" defer></script>')

# ------------------------------------------------------------------ about / privacy / 404
PAGES["about/index.html"] = page(
    "About NameNest — How We Check Meanings",
    "How NameNest researches and checks the meaning, origin and pronunciation of every name — and our promise: meanings and origins only, no numerology.",
    "/about/", f"""
<section class="hero">
  <span class="kicker">About</span>
  <h1>How <span class="hl">NameNest</span> works</h1>
  <p class="lede">An English baby-name meanings site built to be fast on a phone and honest in its content — the English sister of our Portuguese site, Nomes do Brasil.</p>
</section>
<section>
  <h2>Our rules</h2>
  <ul class="notes">
    <li><strong>Real etymology.</strong> Every meaning follows standard name references (Behind the Name and classic onomastic dictionaries). If scholars debate an origin, the page presents the debate — we never invent a meaning.</li>
    <li><strong>One page per name.</strong> Spelling variants (Sophia/Sofia, Lucas/Luke) live as variants inside the main page — no duplicate pages to inflate the site.</li>
    <li><strong>Famous bearers only when verifiable.</strong> We name a bearer only when it is a public, checkable fact (biblical figures, historical figures, royalty).</li>
    <li><strong>Real popularity data.</strong> Rankings come from the US Social Security Administration's published baby-name data, cited on the page.</li>
    <li><strong>Meanings and origins only — no fortune-telling.</strong> Many name sites attach a “lucky number”, a numerology chart or a lucky colour to every name. We deliberately do not: that is fortune-telling, not etymology. A name's meaning is its history in a language — that is what we publish.</li>
    <li><strong>Fast and light.</strong> No sign-up, no app, no clutter: search, find, done.</li>
  </ul>
  <p>The database currently holds <strong>{len(NAMES)} names</strong> from {len(ORIGINS)} origins — and grows name by name, with checking. Checked {CHECKED}.</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("About", "/about/")]))

PAGES["privacy/index.html"] = page(
    "Privacy — NameNest",
    "NameNest privacy policy: what we collect (almost nothing), search and advertising.",
    "/privacy/", f"""
<section class="hero">
  <span class="kicker">Privacy</span>
  <h1>Privacy <span class="hl">policy</span></h1>
</section>
<section>
  <h2>The basics</h2>
  <ul class="notes">
    <li>NameNest has <strong>no sign-up</strong> and never asks for your name, email or phone number.</li>
    <li>Name search runs <strong>in your own browser</strong>: what you type is not sent to us.</li>
    <li>Your <strong>shortlist</strong> is stored only in your own browser (local storage on this device). It is never sent to us or anyone else, and clearing your browser data deletes it.</li>
    <li>This site currently loads <strong>no analytics script</strong>. It does load the Nunito and Source Sans 3 fonts from Google Fonts, so Google receives the usual request data (such as your IP address) needed to serve that font.</li>
    <li>When advertising is switched on, ads will be served by the ad network (Adsterra), which may use its own cookies under its own policy. Ad slots on the site stay empty until then.</li>
    <li>Links to our other free websites lead to pages with their own policies.</li>
  </ul>
  <p class="small">Page checked {CHECKED}.</p>
</section>
""", breadcrumb_ld([(BRAND, "/"), ("Privacy", "/privacy/")]))

PAGES["404.html"] = head(
    "Page not found — NameNest",
    "That page doesn't exist. Search a name to see its meaning.",
    "/404.html", noindex=True) + f"""
<section class="hero">
  <span class="kicker">Error 404</span>
  <h1>That name isn't <span class="hl">here</span></h1>
  <p class="lede">The page you are looking for doesn't exist — but the name probably does. Try the search:</p>
  {search_box()}
  <p><a class="btn" href="/names/">See all {len(NAMES)} names</a></p>
</section>
""" + foot() + '<script src="/assets/js/search-index.js" defer></script><script src="/assets/js/app.js" defer></script>'


# ------------------------------------------------------------------ output
def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)


def main():
    for path, html in PAGES.items():
        write(path, html)
    idx = [{"n": e["name"], "s": e["slug"], "g": e["gender"], "o": e["origin"],
            "m": e["meaning"], "p": e["pron"], "pop": pop_text(e),
            "t": e["tags"],
            "r": {g: POP[e["slug"]][g][0] for g in POP.get(e["slug"], {})},
            "v": [norm(v) for v in e["variants"]]} for e in NAMES]
    write("assets/js/search-index.js",
          "window.NAMES_INDEX = " + json.dumps(idx, ensure_ascii=False, separators=(",", ":")) + ";\n")
    urls = ["/", "/names/", "/sibling-matcher/", "/origins/", "/about/", "/privacy/",
            "/guides/", "/guides/how-to-choose-a-baby-name/",
            "/guides/choosing-a-middle-name/",
            "/guides/rare-unique-baby-names/",
            "/guides/when-should-muslim-baby-be-named/"]
    urls += [f"/guides/names-that-mean-{w}/" for w, _words, _ex, _note in MEANING_GUIDES]
    urls += ["/lists/biblical-names/", "/lists/short-names/", "/lists/classic-names/",
             "/lists/nature-names/", "/lists/trending-names/", "/lists/girl-names/",
             "/lists/boy-names/", "/lists/unisex-names/", "/lists/virtue-names/",
             "/lists/royal-names/"]
    urls += [f"/letter/{l.lower()}/" for l in LETTERS]
    urls += [f"/origin/{slugify(o)}/" for o in ORIGINS]
    urls += [f"/names/{e['slug']}/" for e in NAMES]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{BASE}{u}</loc><lastmod>2026-12-11</lastmod></url>" for u in urls]
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm) + "\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
    write("site.webmanifest", json.dumps({
        "name": BRAND, "short_name": BRAND, "start_url": "/", "display": "standalone",
        "background_color": "#ffffff", "theme_color": ACCENT,
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, indent=1))
    print(f"OK: {len(PAGES)} pages · {len(NAMES)} names · {len(ORIGINS)} origins · sitemap {len(urls)} URLs")


if __name__ == "__main__":
    main()
