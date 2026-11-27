#!/usr/bin/env python3
"""Generate Tasty Nu Frozen Yogurt (Wilmington, Ohio) — template v2 pages.
All copy comes from the prospect card's verified facts (press article
wnewsj.com 2026-11-25, the shop's own Facebook page intro, Nominatim geocode);
hours and prices are NOT published by any source and are never stated.
Design: retro Main Street creamery — cream paper, candy stripe, berry/mint/caramel
on chocolate ink; hand-drawn inline SVG. System Georgia serif display + system sans body.
"""
import json, os
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
FACTS = json.load(open(os.path.join(HERE, "site_facts.json")))
ORIGIN = "https://tastynu-frozen-yogurt-demo.up.railway.app"
SITE = "Tasty Nu Frozen Yogurt"
LLC = "Tasty Nu Frozen Yogurt, LLC"
CITY = "Wilmington"
STATE = "OH"
ADDR1 = "151 W Main St"
CITYSTATEZIP = f"{CITY}, {STATE} {FACTS['zip']}"
MAPQ = f"151+W+Main+St,+{CITY},+{STATE}+{FACTS['zip']}"
PHONE = FACTS["phone"]                       # (937) 728-7614 — own FB Page intro
TEL = "tel:" + FACTS["phone_e164"]           # +19377287614
EMAIL = FACTS["email"]                       # tastynuyogurt@gmail.com — own FB Page intro
FB = "https://www.facebook.com/p/Tasty-Nu-Frozen-Yogurt-LLC-61564231293915/"
IG = "https://www.instagram.com/p/DAgstyxu-rY/"
LAT, LNG = float(FACTS["lat"]), float(FACTS["lon"])
TODAY = date.today().isoformat()
DESC_HOME = ("Ten house-made frozen yogurt flavors, six homemade ice creams and waffle cones made "
             "in-house at Tasty Nu Frozen Yogurt, the mother-daughter scoop shop at 151 W Main St, "
             "Wilmington, Ohio. Call " + PHONE + " for today's case.")

def head(title, path, desc, ld=None, og=SITE):
    ld_blk = (f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
              if ld else "")
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{ORIGIN}{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{og}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{og}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ORIGIN}/og.png">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{ld_blk}
</head>
<body>
<!-- BUILT-{TODAY} -->
<a class="skip" href="#main">Skip to content</a>
"""

def header(active):
    def item(href, label):
        cur = ' class="active"' if href == active else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f"""<header class="top"><div class="wrap">
<a class="brand" href="/"><span class="mark" aria-hidden="true"><svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg"><circle cx="50" cy="50" r="46" fill="#2B1D1A"/><path d="M50 76 L32 44 h36 Z" fill="#CE8134"/><path d="M36 46 h28 M40 36 h20" stroke="#8E5A1F" stroke-width="2.4"/><circle cx="50" cy="34" r="13" fill="#93CBB0"/><circle cx="41" cy="40" r="9" fill="#E58AA8"/><circle cx="59" cy="40" r="9" fill="#F6E7C8"/><circle cx="50" cy="22" r="5" fill="#BE3A63"/><circle cx="72" cy="24" r="2.6" fill="#F6E7C8"/><circle cx="27" cy="20" r="2" fill="#E58AA8"/></svg></span><span class="word">Tasty Nu<small>Frozen Yogurt · 151 W Main St · Wilmington, OH</small></span></a>
<nav aria-label="Primary"><ul>
{item("/", "Home")}
{item("/menu", "Menu")}
{item("/frozen-yogurt-wilmington", "Frozen yogurt")}
{item("/ice-cream-wilmington", "Ice cream &amp; cones")}
{item("/visit", "Visit")}
<li><a class="btn" href="/contact">Say hello</a></li>
</ul></nav>
</div></header>"""

def FOOTER(noline=False):
    # identical NAP footer on every page (_verify gate): same call CTA everywhere
    cta = f'<a class="btn big" href="{TEL}">Call {PHONE}</a>'
    return f"""<footer class="site"><div class="wrap">
<div class="footgrid">
  <div class="footline">
    <p class="fname">{SITE}</p>
    <address>{ADDR1}<br>{CITYSTATEZIP}</address>
    <p class="callrow">{cta}</p>
    <p class="callrow"><a href="{TEL}">{PHONE}</a> &nbsp;·&nbsp; <a href="mailto:{EMAIL}">{EMAIL}</a></p>
  </div>
  <nav class="footnav" aria-label="Footer"><ul>
    <li><a href="/menu">Menu</a></li>
    <li><a href="/frozen-yogurt-wilmington">Frozen yogurt</a></li>
    <li><a href="/ice-cream-wilmington">Ice cream &amp; waffle cones</a></li>
    <li><a href="/visit">Visit &amp; directions</a></li>
    <li><a href="/contact">Contact</a></li>
    <li><a href="/privacy">Privacy</a></li>
  </ul></nav>
  <ul class="footlinks">
    <li><a href="{FB}" rel="noopener">Facebook</a></li>
    <li><a href="{IG}" rel="noopener">Instagram</a></li>
    <li><a href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">Directions</a></li>
  </ul>
</div>
<p class="copyline">© {date.today().year} {LLC} · {ADDR1}, {CITYSTATEZIP} · {PHONE}</p>
</div></footer>
</body>
</html>"""

def MAPBLOCK(id_, h):
    return (f'<div class="mapcell"><iframe title="Map: {SITE}, {ADDR1}, {CITYSTATEZIP}" '
            f'src="https://maps.google.com/maps?q={MAPQ}&output=embed" '
            f'style="height:{h}px" referrerpolicy="no-referrer-when-downgrade" loading="eager"></iframe></div>')

# ---- JSON-LD builders (values ONLY from site_facts.json + card-verified facts;
# hours/prices/awards unverified → openingHoursSpecification/priceRange omitted)
def ld_entity(url):
    return {
        "@type": "IceCreamShop", "@id": ORIGIN + "/#shop", "name": SITE, "legalName": LLC,
        "image": f"{ORIGIN}/og.png", "url": url,
        "telephone": FACTS["phone_e164"], "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": ADDR1,
                    "addressLocality": CITY, "addressRegion": "Ohio",
                    "postalCode": FACTS["zip"], "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG},
        "hasMap": f"https://www.google.com/maps/search/?api=1&query={MAPQ}",
        "sameAs": [FB, IG],
    }

def ld_service(name, path, desc, area):
    return {"@context": "https://schema.org", "@type": "Service",
            "@id": ORIGIN + path + "#service", "name": name, "description": desc,
            "url": ORIGIN + path, "areaServed": area,
            "provider": {"@id": ORIGIN + "/#shop", "@type": "IceCreamShop", "name": SITE, "url": ORIGIN + "/"}}

def ld_webpage(name, path, desc, entity=False, crumbs=None):
    o = {"@context": "https://schema.org", "@type": "WebPage",
         "@id": ORIGIN + path + "#webpage", "name": name, "description": desc,
         "url": ORIGIN + path, "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}}
    if entity:
        o["about"] = ld_entity(ORIGIN + path)
    if crumbs:
        o["breadcrumb"] = {"@id": ORIGIN + path + "#breadcrumb"}
    return o

def ld_crumbs(path, items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "@id": ORIGIN + path + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}

def ld_faq(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "@id": ORIGIN + "/visit#faq",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def ld_graph(parts):
    return {"@context": "https://schema.org", "@graph": parts}

def faq_plain(items):
    return "".join(f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in items)

def bullets(items, cls="bullets"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

# ==========================================================================
# HOME
# ==========================================================================
MARK = '<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg" width="44" height="44" role="img" aria-label="Tasty Nu Frozen Yogurt emblem: a waffle cone topped with swirls"><circle cx="50" cy="50" r="46" fill="#2B1D1A"/><path d="M50 76 L32 44 h36 Z" fill="#CE8134"/><path d="M36 46 h28 M40 36 h20" stroke="#8E5A1F" stroke-width="2.4"/><circle cx="50" cy="34" r="13" fill="#93CBB0"/><circle cx="41" cy="40" r="9" fill="#E58AA8"/><circle cx="59" cy="40" r="9" fill="#F6E7C8"/><circle cx="50" cy="22" r="5" fill="#BE3A63"/></svg>'

heroart = """<svg viewBox="0 0 460 460" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
<defs><radialGradient id="glow" cx="50%" cy="42%" r="60%"><stop offset="0%" stop-color="#F6E3E9"/><stop offset="100%" stop-color="#FAF3E4" stop-opacity="0"/></radialGradient></defs>
<circle cx="230" cy="220" r="205" fill="url(#glow)"/>
<circle cx="52" cy="66" r="6" fill="#BE3A63"/><circle cx="408" cy="52" r="6" fill="#27886A"/>
<circle cx="422" cy="252" r="4" fill="#CE8134"/><circle cx="40" cy="212" r="4.5" fill="#BE3A63"/>
<path d="M76 122 q10 -12 22 -4 q-6 14 -22 4 Z" fill="#27886A"/>
<path d="M368 96 q10 -12 22 -4 q-6 14 -22 4 Z" fill="#BE3A63"/>
<path d="M230 428 L148 246 h164 Z" fill="#CE8134"/>
<path d="M170 248 L212 396 M230 248 L230 402 M290 248 L248 396 M156 290 h148 M172 330 h116 M188 368 h84" stroke="#8E5A1F" stroke-width="2.6" fill="none"/>
<path d="M148 246 h164" stroke="#B06F25" stroke-width="4"/>
<circle cx="192" cy="196" r="58" fill="#E58AA8"/>
<circle cx="268" cy="200" r="58" fill="#93CBB0"/>
<circle cx="230" cy="150" r="62" fill="#F6E7C8"/>
<path d="M180 178 q22 -26 44 -8 q20 16 44 -6" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>
<circle cx="230" cy="92" r="14" fill="#BE3A63"/>
<path d="M230 78 q8 -18 22 -16" stroke="#27886A" stroke-width="4.5" fill="none" stroke-linecap="round"/>
<ellipse cx="230" cy="432" rx="120" ry="14" fill="#2B1D1A" opacity="0.12"/>
</svg>"""

HOME = head(f"{SITE} — Frozen Yogurt &amp; Ice Cream Shop, {CITY} {STATE}", "/", DESC_HOME,
            ld_graph([
                ld_webpage(f"{SITE} — {CITY} {STATE}", "/", DESC_HOME, entity=True),
                ld_entity(ORIGIN + "/"),
                {"@context": "https://schema.org", "@type": "WebSite", "@id": ORIGIN + "/#website",
                 "name": SITE, "url": ORIGIN + "/",
                 "hasMap": f"https://www.google.com/maps/search/?api=1&query={MAPQ}",
                 "publisher": {"@id": ORIGIN + "/#shop"}},
                ld_crumbs("/", [(f"{SITE} — Home", ORIGIN + "/")]),
            ]), og=f"{SITE} — {CITY} {STATE}") + header("/") + f"""
<main id="main">
<section class="hero">
  <div class="wrap hero-grid">
    <div class="herotext">
      <p class="kick">151 W. Main St · Wilmington, Ohio · Family-owned scoop shop</p>
      <h1>Made by hand.<br><em>Real fruit. No dyes.</em></h1>
      <p class="herosub">Tasty Nu is a mother-daughter scoop shop — Kim Parrish and Nicole Morrison turned a 2024 food trailer into a permanent Main Street storefront so the case stays full year-round. Ten house-made frozen yogurts, six homemade ice creams and waffle cones baked right here.</p>
      <p class="chip">10 house-made frozen yogurts · 6 homemade ice creams · waffle cones made in-house</p>
      <div class="heract">
        <a class="btn big" href="/menu">See the menu</a>
        <a class="btn ghost" href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">Get directions</a>
        <a class="btn ghost" href="{TEL}">Call {PHONE}</a>
      </div>
    </div>
    <div class="heroart">{heroart}</div>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>

<section class="block">
  <div class="wrap">
    <p class="kick">Straight out of the case</p>
    <h2>What the counter holds</h2>
    <p class="lede">The shop reports its ten frozen yogurts and six ice creams as house-made, with real fruit and no artificial dyes or coloring — and the cones come out of its own waffle iron. Here is the short list.</p>
    <div class="grid4">
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><path d="M20 26 h24 l-4 30 h-16 Z" fill="#E58AA8"/><path d="M32 10 q10 0 10 8 q0 8 -10 8 q-10 0 -10 -8 q0 -8 10 -8" fill="#93CBB0"/><circle cx="32" cy="18" r="3.4" fill="#BE3A63"/><path d="M46 14 l6 -8" stroke="#27886A" stroke-width="3" stroke-linecap="round"/></svg><h3><a href="/frozen-yogurt-wilmington">Frozen yogurt</a></h3><p>Ten house-made flavors, swirled soft-served. Real fruit, no artificial dyes or coloring.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="24" width="36" height="28" rx="4" fill="#F6E7C8"/><path d="M14 32 h36" stroke="#CE8134" stroke-width="2.6"/><circle cx="26" cy="18" r="7" fill="#E58AA8"/><circle cx="38" cy="16" r="8" fill="#93CBB0"/></svg><h3><a href="/ice-cream-wilmington">Ice cream</a></h3><p>Six house-made flavors. The shop calls them homemade — so does the newspaper that covered the opening.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><path d="M28 52 L12 18 h30 Z" fill="#CE8134"/><path d="M38 50 L52 22" stroke="#B06F25" stroke-width="3"/><path d="M18 22 h20 M22 30 h12" stroke="#8E5A1F" stroke-width="2"/></svg><h3><a href="/ice-cream-wilmington">Waffle cones</a></h3><p>Baked in-house to order. The crunch you hear across the counter.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="22" y="18" width="20" height="34" rx="3" fill="#93CBB0"/><circle cx="32" cy="14" r="7" fill="#F6E7C8"/><path d="M40 16 L46 4" stroke="#BE3A63" stroke-width="3" stroke-linecap="round"/></svg><h3><a href="/menu">Shakes &amp; smoothies</a></h3><p>Milkshakes, smoothies and seasonal treats round out the case.</p></div>
    </div>
  </div>
</section>

<section class="featband">
  <div class="wrap">
    <p class="kick">The short list, for the impatient</p>
    <h2>Made here. Served here.</h2>
    <div class="pricelist">
      <div class="pi"><span class="pit">Frozen yogurt</span><span class="pim"><b>10</b> house-made flavors<s>swirled soft-serve</s></span></div>
      <div class="pi"><span class="pit">Ice cream</span><span class="pim"><b>6</b> homemade flavors<s>scooped to order</s></span></div>
      <div class="pi"><span class="pit">Waffle cones</span><span class="pim"><b>In-house</b><s>baked fresh, not shipped in</s></span></div>
      <div class="pi"><span class="pit">Milkshakes &amp; smoothies</span><span class="pim"><b>On the menu</b><s>plus seasonal treats</s></span></div>
      <div class="pi"><span class="pit">Real fruit</span><span class="pim"><b>No artificial dyes</b><s>or coloring — the shop's statement</s></span></div>
      <div class="pi"><span class="pit">Hours &amp; prices</span><span class="pim"><b>At the counter</b><s>not published in print yet</s></span></div>
    </div>
    <p class="note">Hours, today's lineup and prices: <a href="{TEL}">{PHONE}</a> — <a href="/frozen-yogurt-wilmington">frozen yogurt</a> · <a href="/ice-cream-wilmington">ice cream &amp; cones</a> · <a href="/menu">menu</a></p>
  </div>
</section>

<section class="block story">
  <div class="wrap storygrid">
    <div>
      <p class="kick">From trailer to storefront</p>
      <h2>Kim and Nicole put a freezer on Main Street</h2>
      <p>The mother-daughter team started Tasty Nu as a food trailer in 2024, dishing frozen yogurt at Wilmington events. A following grew faster than the trailer could hold, so they took the next step: a permanent storefront at 151 W Main St — downtown — where the case runs year-round instead of season by season.</p>
      <p>Wilmington formally welcomed the shop with a ribbon-cutting, hosted with the Wilmington–Clinton County Chamber of Commerce as part of HoliDazzle — Saturday, November 28, 2026 at 4 p.m.</p>
      <blockquote>"Made with real fruit and contain no artificial dyes or coloring."<cite>— the shop's statement to the Wilmington News Journal on its offerings, November 2026</cite></blockquote>
      <p class="srcline">Sources: Wilmington News Journal, 2026-11-25 · Tasty Nu's own Facebook page.</p>
    </div>
    <aside aria-label="Key facts">
      <div class="chipcard"><span>Main Street · Wilmington</span>151 W Main St — the downtown square block. Park, walk in, order.</div>
      <div class="chipcard"><span>Since 2024</span>Started as a food trailer at local events. The storefront is the year-round upgrade.</div>
      <div class="chipcard"><span>Family-run</span>Kim Parrish (mother) and Nicole Morrison (daughter) run the counter.</div>
      <div class="chipcard"><span>Ribbon-cutting</span>Sat 2026-11-28, 4 p.m. — part of HoliDazzle, with the Wilmington–Clinton County Chamber.</div>
    </aside>
  </div>
</section>

<section class="block alt find">
  <div class="wrap">
    <p class="kick">Find the shop</p>
    <h2>151 W Main St, Wilmington</h2>
    <div class="mapgrid">
      {MAPBLOCK("mhome", 420)}
      <aside class="infocards">
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2 a7 7 0 0 1 7 7 c0 5 -7 13 -7 13 S5 14 5 9 a7 7 0 0 1 7 -7 Z" fill="#BE3A63"/><circle cx="12" cy="9" r="2.6" fill="#fff"/></svg><span>Address</span>{ADDR1}, {CITYSTATEZIP}<p class="fineprint">Downtown Wilmington — Main Street, Clinton County, Ohio.</p></div>
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3 h4 l2 5 -2.5 2 a12 12 0 0 0 4.5 4.5 L16 12 l5 2 v4 a2 2 0 0 1 -2 2 A16 16 0 0 1 4 5 a2 2 0 0 1 2 -2" fill="#27886A"/></svg><span>Call before a trip</span><a href="{TEL}">{PHONE}</a><p class="fineprint">Hours aren't printed in public listings — one call gets you today's hours and the case lineup.</p></div>
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2" fill="#CE8134"/><path d="M3 7 l9 6 9 -6" stroke="#fff" stroke-width="1.8" fill="none"/></svg><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a><p class="fineprint">The shop's own published inbox — or use the <a href="/contact">contact form</a>.</p></div>
        <div class="infocard"><svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="#93CBB0"/><path d="M12 7 q4 0 4 3.2 q0 3 -4 3 q-4 0 -4 -3 q0 -3.2 4 -3.2" fill="#fff"/><circle cx="12" cy="10.2" r="1.3" fill="#BE3A63"/></svg><span>Where the shop posts</span><a href="{FB}" rel="noopener">Facebook</a> · <a href="{IG}" rel="noopener">Instagram</a><p class="fineprint">New flavors and seasonal specials get posted there first.</p></div>
      </aside>
    </div>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# MENU
# ==========================================================================
DESC_MENU = ("The Tasty Nu Frozen Yogurt menu: ten house-made frozen yogurt flavors, six homemade "
             "ice creams, in-house waffle cones, milkshakes, smoothies and seasonal treats — on Main "
             "Street in Wilmington, Ohio.")
MENU_ITEMS = [
    {"@type": "MenuItem", "name": "House-made frozen yogurt", "description": "Ten rotating flavors, made in-house with real fruit; no artificial dyes or coloring."},
    {"@type": "MenuItem", "name": "House-made ice cream", "description": "Six flavors made by the shop."},
    {"@type": "MenuItem", "name": "Waffle cones", "description": "Made in-house."},
    {"@type": "MenuItem", "name": "Milkshakes", "description": "On the menu."},
    {"@type": "MenuItem", "name": "Smoothies", "description": "On the menu."},
    {"@type": "MenuItem", "name": "Seasonal treats", "description": "Specials that change with the season."},
]
MENU = head(f"Menu — {SITE}, {CITY} {STATE}", "/menu", DESC_MENU,
            ld_graph([
                ld_webpage(f"Menu — {SITE}", "/menu", DESC_MENU),
                {"@context": "https://schema.org", "@type": "Menu", "@id": ORIGIN + "/menu#menu",
                 "name": "Tasty Nu case menu", "url": ORIGIN + "/menu", "hasItem": MENU_ITEMS,
                 "isPartOf": {"@id": ORIGIN + "/#shop"}},
                ld_crumbs("/menu", [("Home", ORIGIN + "/"), ("Menu", ORIGIN + "/menu")]),
            ])
            ) + header("/menu") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">The case · Wilmington, Ohio</p>
    <h1>What's in the case</h1>
    <p class="bandsub">Everything below comes from the shop's own description and its November 2026 opening coverage. New flavors get posted on the shop's <a href="{FB}" rel="noopener">Facebook page</a> first — the list here is the standing short version.</p>
    <div class="heract"><a class="btn big" href="{TEL}">Call {PHONE}</a> <a class="btn ghost gold" href="/visit">Get directions</a></div>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap menugrid">
    <div class="msec"><h2><svg width="46" height="46" viewBox="0 0 64 64" aria-hidden="true"><path d="M20 26 h24 l-4 30 h-16 Z" fill="#E58AA8"/><path d="M32 10 q10 0 10 8 q0 8 -10 8 q-10 0 -10 -8 q0 -8 10 -8" fill="#93CBB0"/><circle cx="32" cy="18" r="3.4" fill="#BE3A63"/></svg>Frozen yogurt</h2>
      <ul class="dl"><li><b>House-made flavors</b><em>10 on the case</em></li><li><b>Style</b><em>swirled, soft-served</em></li><li><b>Made with</b><em>real fruit</em></li><li><b>Artificial dyes or coloring</b><em>none</em></li></ul>
      <p class="fineprint">The rotation changes — the shop posts new flavors on its Facebook page. More detail: <a href="/frozen-yogurt-wilmington">frozen yogurt in Wilmington</a>.</p></div>
    <div class="msec"><h2><svg width="46" height="46" viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="24" width="36" height="28" rx="4" fill="#F6E7C8"/><path d="M14 32 h36" stroke="#CE8134" stroke-width="2.6"/><circle cx="26" cy="18" r="7" fill="#E58AA8"/><circle cx="38" cy="16" r="8" fill="#93CBB0"/></svg>Ice cream</h2>
      <ul class="dl"><li><b>House-made flavors</b><em>6 on the case</em></li><li><b>Serve</b><em>scooped</em></li></ul>
      <p class="fineprint">Six ice creams, made by the shop. More: <a href="/ice-cream-wilmington">ice cream &amp; waffle cones</a>.</p></div>
    <div class="msec"><h2><svg width="46" height="46" viewBox="0 0 64 64" aria-hidden="true"><path d="M28 52 L12 18 h30 Z" fill="#CE8134"/><path d="M18 22 h20 M22 30 h12" stroke="#8E5A1F" stroke-width="2"/></svg>Waffle cones</h2>
      <ul class="dl"><li><b>Source</b><em>made in-house</em></li></ul>
      <p class="fineprint">The cones are baked here, not delivered in boxes.</p></div>
    <div class="msec"><h2><svg width="46" height="46" viewBox="0 0 64 64" aria-hidden="true"><rect x="22" y="18" width="20" height="34" rx="3" fill="#93CBB0"/><circle cx="32" cy="14" r="7" fill="#F6E7C8"/><path d="M40 16 L46 4" stroke="#BE3A63" stroke-width="3" stroke-linecap="round"/></svg>Shakes, smoothies &amp; seasonal</h2>
      <ul class="dl"><li><b>Milkshakes</b><em>on the menu</em></li><li><b>Smoothies</b><em>on the menu</em></li><li><b>Seasonal treats</b><em>specials rotate</em></li></ul>
      <p class="fineprint">Seasonal specials change through the year — the shop's social pages carry the current ones.</p></div>
  </div>
  <div class="wrap">
    <p class="note">Hours and prices aren't published in print — the counter knows, and so does <a href="{TEL}">{PHONE}</a>. Or read the <a href="/visit">visit page</a>.</p>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# FROZEN YOGURT detail
# ==========================================================================
DESC_FY = ("Ten house-made frozen yogurt flavors, swirled soft-serve, made with real fruit and no "
           "artificial dyes or coloring — Tasty Nu Frozen Yogurt, 151 W Main St, Wilmington, Ohio.")
FY = head(f"Frozen Yogurt — {SITE}, {CITY} {STATE}", "/frozen-yogurt-wilmington", DESC_FY,
          ld_graph([
              ld_service("House-made frozen yogurt", "/frozen-yogurt-wilmington",
                         "Ten rotating frozen yogurt flavors made in-house with real fruit, "
                         "no artificial dyes or coloring, served at 151 W Main St, Wilmington, Ohio.",
                         {"@type": "City", "name": CITY, "containedInPlace": {"@type": "State", "name": "Ohio"}}),
              ld_webpage("Frozen yogurt at Tasty Nu", "/frozen-yogurt-wilmington", DESC_FY),
              ld_crumbs("/frozen-yogurt-wilmington", [("Home", ORIGIN + "/"), ("Menu", ORIGIN + "/menu"),
                        ("Frozen yogurt", ORIGIN + "/frozen-yogurt-wilmington")]),
          ])) + header("/frozen-yogurt-wilmington") + f"""
<main id="main">
<section class="pageband berry">
  <div class="wrap">
    <p class="kick">Frozen yogurt</p>
    <h1>Ten house-made flavors,<br><em>made with real fruit</em></h1>
    <p class="bandsub">Frozen yogurt is what Tasty Nu was built on — it's the first thing the trailer served in 2024, and it's the headline of the storefront's case today.</p>
    <div class="heract"><a class="btn big gold" href="{TEL}">Call {PHONE} for today's lineup</a> <a class="btn ghost gold" href="/menu">Full menu</a></div>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap prose">
    <p><strong>House-made means from this kitchen.</strong> The shop's own page says it specializes in homemade frozen yogurt and ice cream. The ten frozen yogurt flavors in the case are made by the shop — not soft-serve powder mixed at the counter by some other brand's name.</p>
    <p><strong>Real fruit, no artificial dyes.</strong> Tasty Nu's statement to the Wilmington News Journal on its opening: its offerings are "made with real fruit and contain no artificial dyes or coloring." That's the whole pitch — fruit flavor, honest color.</p>
    <p><strong>The lineup rotates.</strong> Ten flavors ride the case at a time, and new ones get posted on the shop's <a href="{FB}" rel="noopener">Facebook page</a> as they come out. A call to <a href="{TEL}">{PHONE}</a> gets you the lineup for the day you plan to visit.</p>
    <p><strong>Come get it.</strong> Order at the counter of the downtown Wilmington shop at 151 W Main St — walk-up only for now, no delivery listed. Get <a href="/visit">directions</a>, and the cones are baked in-house while you wait.</p>
    <div class="tags"><span class="tag">10 flavors</span><span class="tag">swirled soft-serve</span><span class="tag">real fruit</span><span class="tag">no artificial dyes</span></div>
  </div>
</section>
<section class="block alt">
  <div class="wrap">
    <h2>Get it while it's soft</h2>
    <div class="grid4">
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><path d="M20 26 h24 l-4 30 h-16 Z" fill="#E58AA8"/><path d="M32 10 q10 0 10 8 q0 8 -10 8 q-10 0 -10 -8 q0 -8 10 -8" fill="#93CBB0"/><circle cx="32" cy="18" r="3.4" fill="#BE3A63"/></svg><h3>Swirled to order</h3><p>Soft-served frozen yogurt, spun into a cone or a cup at the counter.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><path d="M28 52 L12 18 h30 Z" fill="#CE8134"/><path d="M18 22 h20 M22 30 h12" stroke="#8E5A1F" stroke-width="2"/></svg><h3>Cones baked here</h3><p>Waffle cones made in-house — the pairing the case was made for.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="22" y="18" width="20" height="34" rx="3" fill="#93CBB0"/><circle cx="32" cy="14" r="7" fill="#F6E7C8"/><path d="M40 16 L46 4" stroke="#BE3A63" stroke-width="3" stroke-linecap="round"/></svg><h3>Or blended</h3><p>Milkshakes and smoothies are on the menu when the swirl doesn't do it.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="22" fill="#E58AA8"/><path d="M32 14 v36 M14 32 h36" stroke="#fff" stroke-width="4"/></svg><h3>Year-round case</h3><p>The storefront replaced the trailer so the freezer runs all year, not just event season.</p></div>
    </div>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# ICE CREAM detail
# ==========================================================================
DESC_IC = ("Six homemade ice cream flavors and waffle cones baked in-house, plus milkshakes and "
           "smoothies — Tasty Nu Frozen Yogurt, 151 W Main St, Wilmington, Ohio.")
IC = head(f"Ice Cream &amp; Waffle Cones — {SITE}, {CITY} {STATE}", "/ice-cream-wilmington", DESC_IC,
          ld_graph([
              ld_service("Homemade ice cream &amp; waffle cones", "/ice-cream-wilmington",
                         "Six house-made ice cream flavors with waffle cones baked in-house, plus "
                         "milkshakes, smoothies and seasonal treats, served at 151 W Main St, "
                         "Wilmington, Ohio.",
                         {"@type": "City", "name": CITY, "containedInPlace": {"@type": "State", "name": "Ohio"}}),
              ld_webpage("Ice cream &amp; waffle cones at Tasty Nu", "/ice-cream-wilmington", DESC_IC),
              ld_crumbs("/ice-cream-wilmington", [("Home", ORIGIN + "/"), ("Menu", ORIGIN + "/menu"),
                        ("Ice cream &amp; cones", ORIGIN + "/ice-cream-wilmington")]),
          ])) + header("/ice-cream-wilmington") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Ice cream &amp; the cone maker</p>
    <h1>Six house-made ice creams —<br><em>and the cones come out of here too</em></h1>
    <p class="bandsub">The case carries six ice creams alongside the frozen yogurt, and the waffle cones are baked in the shop.</p>
    <div class="heract"><a class="btn big" href="{TEL}">Call {PHONE}</a> <a class="btn ghost gold" href="/menu">Full menu</a></div>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap prose">
    <p><strong>Six flavors, made by the shop.</strong> Tasty Nu's opening coverage in the Wilmington News Journal counts ten frozen yogurts, six homemade ice creams and homemade waffle cones on the case. The ice cream is made here, the same kitchen as the frozen yogurt.</p>
    <p><strong>The cones are the tell.</strong> A boxed cone can be served by anyone. Tasty Nu bakes waffle cones in-house — the smell is the advertisement.</p>
    <p><strong>Round it out.</strong> Milkshakes and smoothies ride the menu, and seasonal specials rotate through the year. The shop posts new flavors and specials on its <a href="{FB}" rel="noopener">Facebook page</a>.</p>
    <p><strong>Where to scoop it:</strong> 151 W Main St, downtown Wilmington. <a href="/visit">Directions and the visit page</a>, or call <a href="{TEL}">{PHONE}</a> for today's case.</p>
    <div class="tags"><span class="tag">6 ice creams</span><span class="tag">waffle cones in-house</span><span class="tag">milkshakes</span><span class="tag">smoothies</span><span class="tag">seasonal treats</span></div>
  </div>
</section>
<section class="block alt">
  <div class="wrap">
    <h2>Scoop it, dunk it, shake it</h2>
    <div class="grid4">
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="14" y="24" width="36" height="28" rx="4" fill="#F6E7C8"/><path d="M14 32 h36" stroke="#CE8134" stroke-width="2.6"/><circle cx="26" cy="18" r="7" fill="#E58AA8"/><circle cx="38" cy="16" r="8" fill="#93CBB0"/></svg><h3>By the scoop</h3><p>Six house-made flavors, scooped to order at the counter.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><path d="M28 52 L12 18 h30 Z" fill="#CE8134"/><path d="M18 22 h20 M22 30 h12" stroke="#8E5A1F" stroke-width="2"/></svg><h3>In a baked cone</h3><p>Waffle cones made in-house, crisp from the iron.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><rect x="22" y="18" width="20" height="34" rx="3" fill="#93CBB0"/><circle cx="32" cy="14" r="7" fill="#F6E7C8"/><path d="M40 16 L46 4" stroke="#BE3A63" stroke-width="3" stroke-linecap="round"/></svg><h3>As a shake</h3><p>Milkshakes on the menu when a cone isn't enough.</p></div>
      <div class="mcard"><svg width="64" height="64" viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="22" fill="#93CBB0"/><path d="M20 32 h24 M32 20 v24" stroke="#fff" stroke-width="4"/></svg><h3>Seasonal treats</h3><p>Specials rotate with the season — Facebook posts carry the current list.</p></div>
    </div>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# VISIT
# ==========================================================================
FAQ = [
    ("Where is Tasty Nu Frozen Yogurt?",
     f"At {ADDR1} in {CITYSTATEZIP} — downtown Wilmington, Ohio. <a href=\"https://www.google.com/maps/search/?api=1&amp;query={MAPQ}\" rel=\"noopener\">Directions on Google Maps</a>."),
    ("What's in the case?",
     "Ten house-made frozen yogurt flavors, six homemade ice creams, waffle cones made in-house, plus milkshakes, smoothies and seasonal treats."),
    ("Are the hours published?",
     f"They aren't printed in the shop's public listings — call <a href=\"{TEL}\">{PHONE}</a> before a trip, or check the shop's <a href=\"{FB}\" rel=\"noopener\">Facebook page</a>, where updates and new flavors get posted."),
    ("What goes into the frozen yogurt and ice cream?",
     "The shop says its offerings are made with real fruit and contain no artificial dyes or coloring."),
    ("Who runs the shop?",
     "It's family-owned — mother-daughter team Kim Parrish and Nicole Morrison, running the shop they started as a food trailer in 2024."),
]
DESC_VISIT = (f"Visit Tasty Nu Frozen Yogurt at {ADDR1}, {CITYSTATEZIP}. Directions, phone "
              f"{PHONE}, and what to expect in the case.")
VISIT = head(f"Visit &amp; Directions — {SITE}, {CITY} {STATE}", "/visit", DESC_VISIT,
             ld_graph([
                 ld_webpage("Visit Tasty Nu Frozen Yogurt", "/visit", DESC_VISIT),
                 ld_faq(FAQ),
                 ld_crumbs("/visit", [("Home", ORIGIN + "/"), ("Visit", ORIGIN + "/visit")]),
             ])) + header("/visit") + f"""
<main id="main">
<section class="pageband mint">
  <div class="wrap">
    <p class="kick">Visit</p>
    <h1>Find Tasty Nu on Main Street</h1>
    <p class="bandsub">{ADDR1}, {CITYSTATEZIP} — the downtown Wilmington storefront of the shop that started as a 2024 food trailer. Call <a href="{TEL}">{PHONE}</a> for today's hours and lineup.</p>
    <div class="heract"><a class="btn big gold" href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">Open in Maps</a> <a class="btn ghost gold" href="{TEL}">Call {PHONE}</a></div>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap">
    <div class="mapgrid">
      {MAPBLOCK("mvisit", 440)}
      <aside class="infocards">
        <div class="infocard"><span>Address</span><a href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">{ADDR1}, {CITYSTATEZIP}</a><p class="fineprint">Downtown Wilmington, Clinton County, Ohio.</p></div>
        <div class="infocard"><span>Phone</span><a href="{TEL}">{PHONE}</a><p class="fineprint">Hours aren't published in print — calling is the sure answer.</p></div>
        <div class="infocard"><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a><p class="fineprint">The inbox printed on the shop's Facebook page.</p></div>
        <div class="infocard"><span>Social</span><a href="{FB}" rel="noopener">Facebook</a> · <a href="{IG}" rel="noopener">Instagram</a><p class="fineprint">New flavors and seasonal treats get posted there first.</p></div>
      </aside>
    </div>
    <div class="wrap prose inset">
      <h2>Good to know before you go</h2>
      {bullets([
          "The case: ten house-made frozen yogurts, six homemade ice creams, waffle cones baked in-house, milkshakes, smoothies and seasonal treats.",
          "Hours aren't listed in public listings yet — call <a href='" + TEL + "'>" + PHONE + "</a> or watch the shop's Facebook page before making the trip.",
          "The shop is at Wilmington's Main Street address — walk-in counter service; no delivery service is listed by the shop.",
          "The <a href='https://www.wnewsj.com/2026-11-25/tasty-nu-frozen-yogurt-to-host-ribbon-cutting-celebration-during-holidazzle/' rel='noopener'>ribbon-cutting</a> — hosted with the Wilmington–Clinton County Chamber of Commerce during HoliDazzle — runs Saturday, November 28, 2026 at 4 p.m.",
      ])}
    </div>
    <h2>Questions people ask</h2>
    {faq_plain(FAQ)}
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# CONTACT
# ==========================================================================
DESC_CONTACT = (f"Contact Tasty Nu Frozen Yogurt — {ADDR1}, {CITYSTATEZIP}. Call {PHONE} or send a "
                "message and the shop's inbox gets it.")
CONTACT = head(f"Contact — {SITE}, {CITY} {STATE}", "/contact", DESC_CONTACT,
               ld_graph([
                   ld_webpage("Contact Tasty Nu Frozen Yogurt", "/contact", DESC_CONTACT),
                   ld_crumbs("/contact", [("Home", ORIGIN + "/"), ("Contact", ORIGIN + "/contact")]),
               ])) + header("/contact") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Contact</p>
    <h1>Say hello to the counter</h1>
    <p class="bandsub">Questions about flavors, hours or a visit? The fastest way is a phone call — a message works too, and it lands in the shop's own inbox.</p>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap formgrid">
    <div>
      <h2>Drop a line</h2>
      <p>We'll get back to you — the message goes straight to the shop's inbox.</p>
      <form class="contact cform" method="post" action="/contact">
        <label>Your name *<input type="text" name="name" required autocomplete="name" maxlength="120"></label>
        <label>Phone<input type="tel" name="phone" autocomplete="tel" maxlength="40"></label>
        <label>Email *<input type="email" name="email" required autocomplete="email" maxlength="160"></label>
        <label>Message *<textarea name="message" required rows="5" maxlength="2000"></textarea></label>
        <div class="formfoot">
          <button class="btn big" type="submit">Send message</button>
          <p class="fineprint">We'll only use this to get back to you — see the <a href="/privacy">privacy policy</a>.</p>
        </div>
      </form>
    </div>
    <aside class="sidecards" aria-label="Contact channels">
      <div class="infocard"><span>Call</span><a href="{TEL}">{PHONE}</a><p class="fineprint">For hours, today's lineup and prices.</p></div>
      <div class="infocard"><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a><p class="fineprint">The inbox printed on the shop's Facebook page.</p></div>
      <div class="infocard"><span>Visit</span><a href="https://www.google.com/maps/search/?api=1&amp;query={MAPQ}" rel="noopener">{ADDR1}, {CITYSTATEZIP}</a><p class="fineprint"><a href="/visit">Visit &amp; directions</a></p></div>
      <div class="infocard"><span>Social</span><a href="{FB}" rel="noopener">Facebook</a> · <a href="{IG}" rel="noopener">Instagram</a><p class="fineprint">Where new flavors get posted.</p></div>
    </aside>
  </div>
</section>
</main>
{FOOTER()}"""

# ==========================================================================
# PRIVACY
# ==========================================================================
PRIVACY_SECTIONS = [
    ("What this site is", "This page is the web presence of <strong>" + LLC + "</strong> (" + ADDR1 + ", " + CITYSTATEZIP + "). It exists to tell people what's in the case, where the shop is and how to reach it."),
    ("Information we collect", 'When you use the <a href="/contact">contact form</a>, you choose to send us your first name, phone number, email address and message. We collect nothing else about you on this site — no accounts, no checkout, no sign-up pop-ups.'),
    ("Cookies and tracking", "This site sets <strong>no cookies of its own</strong> and runs <strong>no third-party analytics</strong>. There is no visitor counter. The directions map is an embed from Google Maps, which may set its own cookies once you interact with it; Google handles those under its own privacy policy."),
    ("How your information is used", 'Messages from the contact form go to <a href="mailto:' + EMAIL + '">' + EMAIL + "</a>, the shop's own email inbox, so the shop can answer you. We keep messages only as long as needed to reply and to serve you."),
    ("Who hosts this site", "Pages are served from Railway (railway.app), which hosts the site and keeps standard server logs. Contact messages are relayed by Brevo (brevo.com), which transmits the message email and keeps its own transmission logs. Both providers process data under their own privacy policies."),
    ("Your choices", "You can ask in writing for a copy of anything you sent us, or ask us to delete it — just reply to the email you sent. There are no marketing lists here: we only email back when you emailed first."),
    ("Questions?", f'Contact the shop: <a href="mailto:{EMAIL}">{EMAIL}</a> · <a href="{TEL}">{PHONE}</a> · {ADDR1}, {CITYSTATEZIP}.'),
]
DESC_PRIVACY = (f"Privacy notice for the {SITE} website: no cookies of its own, no third-party "
                "analytics, contact messages go to the shop's inbox.")
PRIVACY = head(f"Privacy Policy — {SITE}, {CITY} {STATE}", "/privacy", DESC_PRIVACY,
               ld_graph([
                   {"@context": "https://schema.org", "@type": "WebPage", "@id": ORIGIN + "/privacy#webpage",
                    "name": "Privacy Policy", "description": DESC_PRIVACY, "url": ORIGIN + "/privacy",
                    "inLanguage": "en", "isPartOf": {"@id": ORIGIN + "/#website"}},
                   ld_crumbs("/privacy", [("Home", ORIGIN + "/"), ("Privacy", ORIGIN + "/privacy")]),
               ])) + header("/privacy") + f"""
<main id="main">
<section class="pageband">
  <div class="wrap">
    <p class="kick">Privacy</p>
    <h1>Privacy policy</h1>
    <p class="bandsub">Plain language, short, and about this site only.</p>
  </div>
</section>
<div class="frostband" aria-hidden="true"></div>
<section class="block">
  <div class="wrap prose">
    <p class="updatedline">Effective {TODAY}. Last updated {TODAY}.</p>
""" + "".join(f"    <h2>{t}</h2>\n    <p>{b}</p>\n" for t, b in PRIVACY_SECTIONS) + """  </div>
</section>
</main>
""" + FOOTER(noline=True)

# ==========================================================================
# THANKS + 404 (utility: robots noindex in head + X-Robots-Tag at the server)
# ==========================================================================
THANKS = head("Message sent — Tasty Nu Frozen Yogurt", "/thanks",
              "Thanks — your message is on its way to the Tasty Nu Frozen Yogurt inbox in Wilmington, Ohio.") + header("") + f"""
<main id="main">
<section class="block center">
  <div class="wrap narrow">
    <svg width="92" height="92" viewBox="0 0 100 100" role="img" aria-label="Ice cream cone icon"><circle cx="50" cy="50" r="46" fill="#27886A"/><path d="M50 78 L32 46 h36 Z" fill="#F6E7C8"/><path d="M36 48 h28 M40 38 h20" stroke="#CE8134" stroke-width="2.4"/><circle cx="50" cy="36" r="13" fill="#93CBB0"/><circle cx="41" cy="42" r="9" fill="#E58AA8"/><circle cx="59" cy="42" r="9" fill="#F6E7C8"/><circle cx="50" cy="24" r="5" fill="#BE3A63"/></svg>
    <h1>Message sent</h1>
    <p>Thanks — it's on its way to the shop's inbox. If it's urgent, call <a href="{TEL}">{PHONE}</a>.</p>
    <div class="heract centeract">
      <a class="btn ghost" href="/">Back to home</a>
      <a class="btn ghost" href="/visit">Visit &amp; directions</a>
      <a class="btn" href="/menu">See the menu</a>
    </div>
  </div>
</section>
</main>
""" + FOOTER(noline=True)

NOTFOUND = head("Page not found — Tasty Nu Frozen Yogurt", "/404",
                "That page isn't here — try the menu, directions or the contact page at Tasty Nu Frozen Yogurt in Wilmington, Ohio.") + header("") + f"""
<main id="main">
<section class="block center">
  <div class="wrap narrow">
    <svg width="92" height="92" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="46" fill="#BE3A63"/><path d="M50 78 L32 46 h36 Z" fill="#CE8134"/><path d="M36 48 h28" stroke="#8E5A1F" stroke-width="2.4"/><circle cx="50" cy="36" r="13" fill="#E58AA8" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/><circle cx="41" cy="42" r="9" fill="#93CBB0"/><circle cx="59" cy="42" r="9" fill="#F6E7C8"/></svg>
    <h1>Scoop's empty — that page isn't here</h1>
    <p>The page you asked for doesn't exist. These ones do:</p>
    <div class="heract centeract">
      <a class="btn ghost" href="/">Home</a>
      <a class="btn ghost" href="/menu">Menu</a>
      <a class="btn ghost" href="/visit">Visit &amp; directions</a>
      <a class="btn" href="/contact">Contact</a>
    </div>
  </div>
</section>
</main>
""" + FOOTER(noline=True)

# ==========================================================================
# Write
# ==========================================================================
PAGES = {"/": "index.html", "/menu": "menu.html", "/frozen-yogurt-wilmington": "frozen-yogurt-wilmington.html",
         "/ice-cream-wilmington": "ice-cream-wilmington.html", "/visit": "visit.html",
         "/contact": "contact.html", "/privacy": "privacy.html", "/thanks": "thanks.html", "/404": "404.html"}
DOCS = {"/": HOME, "/menu": MENU, "/frozen-yogurt-wilmington": FY, "/ice-cream-wilmington": IC,
        "/visit": VISIT, "/contact": CONTACT, "/privacy": PRIVACY, "/thanks": THANKS, "/404": NOTFOUND}
pubdir = os.path.join(HERE, "public")
os.makedirs(pubdir, exist_ok=True)
for path, fname in PAGES.items():
    open(os.path.join(pubdir, fname), "w", encoding="utf-8").write(DOCS[path])
    print(f"wrote {fname} ({len(DOCS[path].encode('utf-8'))/1024:.1f} KB)")

sitemap = ("<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n<urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">\n"
           + "".join(f"<url><loc>{ORIGIN}{p}</loc><changefreq>monthly</changefreq><priority>1.0</priority></url>\n"
                     for p in ["/", "/menu", "/frozen-yogurt-wilmington", "/ice-cream-wilmington", "/visit", "/contact", "/privacy"])
           + "</urlset>\n")
open(os.path.join(pubdir, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)
print("wrote sitemap.xml")
open(os.path.join(pubdir, "robots.txt"), "w", encoding="utf-8").write(
    "User-agent: *\nDisallow: /thanks\nDisallow: /404\n\nSitemap: " + ORIGIN + "/sitemap.xml\n")
print("wrote robots.txt")
import hashlib
px = os.path.join(pubdir, "pixel.gif")
assert hashlib.sha256(open(px, "rb").read()).hexdigest() == \
    "693d949d8c3fdc7fd4ace7c340b5f177a9f0c5be7bafee8bc93a7d88b7523d75", "pixel.gif wrong bytes"
print("pixel.gif canonical bytes ✓")
