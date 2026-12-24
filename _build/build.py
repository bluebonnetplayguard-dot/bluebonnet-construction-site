#!/usr/bin/env python3
"""Build the static site.  Usage:  python3 _build/build.py [OUT_DIR]

OUT_DIR defaults to the repository root (what GitHub Pages serves).
Only the Python standard library is used.
"""
import json, os, sys, html, math, datetime
sys.path.insert(0, os.path.dirname(__file__))
import art
from content import SITE, TRUST, SERVICES, PROCESS, FAQ, AREAS, PROJECTS
from content import BUSINESS_CONTACT, SMS_GREETING
from urllib.parse import quote as _q
# Text link with a prefilled message; '?&body=' works on iPhone and Android ('&amp;' because it sits in HTML).
SMS = SITE["text"] + "?&amp;body=" + _q(SMS_GREETING)


ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STAGING = len(sys.argv) > 2 and sys.argv[2] == "--staging"
TODAY = datetime.date.today().isoformat()
E = html.escape
S = SITE

ICON = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "plus": '<path d="M12 5v14M5 12h14"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "x": '<path d="M6 6l12 12M18 6 6 18"/>',
 "msg": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin": '<path d="M20 10c0 5-8 12-8 12s-8-7-8-12a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "shield": '<path d="M12 22s8-3.5 8-10V5l-8-3-8 3v7c0 6.5 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "badge": '<path d="M3.9 8.6a4 4 0 0 1 4.7-4.7 4 4 0 0 1 6.8 0 4 4 0 0 1 4.7 4.7 4 4 0 0 1 0 6.8 4 4 0 0 1-4.7 4.7 4 4 0 0 1-6.8 0 4 4 0 0 1-4.7-4.7 4 4 0 0 1 0-6.8z"/><path d="m9 12 2 2 4-4"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h6"/>',
}
def ic(n): return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true" focusable="false">{ICON[n]}</svg>'
TRUST_IC = ["shield", "badge", "clock", "doc"]

def rel(path):
    """prefix from a page's output path back to the site root"""
    depth = path.count("/")
    return "./" if depth == 0 else "../" * depth

def url(path):
    return S["url"] + "/" + path.replace("index.html", "")

# ------------------------------------------------------------------ JSON-LD
ORG = {
  "@context": "https://schema.org", "@type": "GeneralContractor", "@id": S["url"] + "/#business",
  "name": S["name"], "legalName": S["legal"], "url": S["url"] + "/",
  "logo": S["url"] + "/assets/img/logo-b-512.png", "image": S["url"] + "/assets/img/og.jpg",
  "telephone": S["tel"], "email": S["email"], "slogan": S["tagline"],
  "address": {"@type": "PostalAddress", "streetAddress": S["street"], "addressLocality": S["city"], "addressRegion": S["region"], "postalCode": S["zip"], "addressCountry": "US"},
  "geo": {"@type": "GeoCoordinates", "latitude": S["lat"], "longitude": S["lon"]},
  "areaServed": [{"@type": "City", "name": f"{a[1]}, {a[2]}"} for a in AREAS],
  "founder": {"@type": "Person", "name": S["owner"]},
  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Construction services", "itemListElement": [
      {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["name"], "url": f'{S["url"]}/services/{s["slug"]}/'}} for s in SERVICES]},
  "sameAs": ["https://playguardpros.com"],
}
def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, separators=(",", ":")) + "</script>"
def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": S["url"] + u} for i, (n, u) in enumerate(items)]}
def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ------------------------------------------------------------------- chrome
def head(path, title, desc, extra_ld=(), noindex=False, pre=None):
    p = pre if pre is not None else rel(path)
    robots = '<meta name="robots" content="noindex">' if (noindex or STAGING) else ""
    lds = "".join(ld(x) for x in (ORG, *extra_ld))
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{url(path)}">{robots}
<meta name="theme-color" content="#0b0b0b">
<meta property="og:type" content="website"><meta property="og:site_name" content="{S["name"]}"><meta property="og:locale" content="en_US">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url(path)}"><meta property="og:image" content="{S["url"]}/assets/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}favicon.png" type="image/png"><link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="manifest" href="{p}site.webmanifest">
<link rel="preload" href="{p}assets/fonts/manrope-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/plus-jakarta-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/site.css?v={VER}">
<script>document.documentElement.classList.add("js")</script>
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
'''

def LOGO(p, over):
    """The B in the header: cream on black pages, black on cream pages."""
    return f'<img src="{p}assets/img/logo-b-{"cream" if over else "black"}.svg" alt="" width="56" height="42">'

def banner(p):
    """Owner's banner. Phones get the same art with the logo stacked larger (see _build/banner.py)."""
    alt = f'{S["name"]}: drainage, excavation and grading. A mini excavator digs beside a brick house.'
    i = p + "assets/img/"
    return f'''<picture class="banner">
  <source media="(max-width:700px)" type="image/webp" srcset="{i}banner-phone-780.webp 780w, {i}banner-phone-1080.webp 1080w" sizes="100vw" width="1080" height="950">
  <source media="(max-width:700px)" srcset="{i}banner-phone-780.jpg 780w, {i}banner-phone-1080.jpg 1080w" sizes="100vw" width="1080" height="950">
  <source type="image/webp" srcset="{i}banner-1024.webp 1024w, {i}banner-1440.webp 1440w, {i}banner-2034.webp 2034w" sizes="100vw">
  <img src="{i}banner-1440.jpg" srcset="{i}banner-1024.jpg 1024w, {i}banner-1440.jpg 1440w, {i}banner-2034.jpg 2034w" sizes="100vw" width="2034" height="773" alt="{E(alt)}" fetchpriority="high">
 </picture>'''

def header(path, over=True, current="", pre=None, banner=False):
    p = pre if pre is not None else rel(path)
    def cur(k): return ' aria-current="page"' if k == current else ""
    mega = "".join(f'<a href="{p}services/{s["slug"]}/">{E(s["name"])}<span>{E(s["card"])}</span></a>' for s in SERVICES)
    sub = "".join(f'<a href="{p}services/{s["slug"]}/">{E(s["name"])}</a>' for s in SERVICES)
    return f'''<header class="hdr{' hdr--over' if over else ''}{' hdr--banner' if banner else ''}"><div class="wrap hdr__in">
 <a class="brand" href="{p}" aria-label="{S["name"]}, home">{LOGO(p, over)}<span class="brand__n">Bluebonnet<small>CONSTRUCTION GROUP</small></span></a>
 <nav class="nav" aria-label="Main">
  <div class="nav__svc"><button type="button" aria-expanded="false" aria-controls="mega"{cur("services")}>Services {ic("chev")}</button>
   <div class="mega" id="mega" hidden>{mega}<a class="mega__all" href="{p}services/">All services<span>Compare every service on one page</span></a></div></div>
  <a href="{p}projects/"{cur("projects")}>Projects</a>
  <a href="{p}service-areas/"{cur("areas")}>Service areas</a>
  <a href="{p}financing/"{cur("financing")}>Financing</a>
  <a href="{p}about/"{cur("about")}>About</a>
 </nav>
 <div class="hdr__cta">
  <a class="hdr__phone hdr__text" href="{SMS}" aria-label="Text {S["phone"]}">{ic("msg")}<span>Text</span></a>
  <a class="hdr__phone" href="{S["call"]}" aria-label="Call {S["phone"]}">{ic("phone")}<span>{S["phone"]}</span></a>
  <a class="btn btn--cta" href="{p}contact/">Request an estimate</a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer"><svg class="ic ic-m" viewBox="0 0 24 24" aria-hidden="true">{ICON["menu"]}</svg><svg class="ic ic-x" viewBox="0 0 24 24" aria-hidden="true">{ICON["x"]}</svg><span class="sr">Menu</span></button>
 </div>
</div></header>
<nav class="drawer" id="drawer" aria-label="Mobile" hidden><div class="wrap">
 <a href="{p}services/">Services {ic("arrow")}</a><div class="drawer__sub">{sub}</div>
 <a href="{p}projects/">Projects {ic("arrow")}</a><a href="{p}service-areas/">Service areas {ic("arrow")}</a><a href="{p}planning/">Plan your project {ic("arrow")}</a>
 <a href="{p}financing/">Financing {ic("arrow")}</a><a href="{p}about/">About {ic("arrow")}</a><a href="{p}contact/">Contact {ic("arrow")}</a>
 <a class="btn btn--cta btn--lg btn--block" href="{p}contact/">Request an estimate</a>
 <a class="btn btn--cta btn--lg btn--block" href="{SMS}">{ic("msg")} Text {S["phone"]}</a>
 <a class="btn btn--line btn--lg btn--block" href="{S["call"]}">{ic("phone")} Call {S["phone"]}</a>
</div></nav>
'''

def footer(path, pre=None):
    p = pre if pre is not None else rel(path)
    svc = "".join(f'<li><a href="{p}services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in SERVICES)
    return f'''<footer class="ftr"><div class="wrap">
<div class="tblock">
 <div><img class="ftr-logo" src="{p}assets/img/logo-b-cream.svg" alt="{S["name"]}" width="160" height="120" loading="lazy"><p>Drainage, site work, concrete and commercial construction across Greater Houston, Southeast Texas and Southwest Louisiana. Owner-operated by {S["owner"]}.</p></div>
 <div><h2>Services</h2><ul>{svc}</ul></div>
 <div><h2>Company</h2><ul><li><a href="{p}projects/">Projects</a></li><li><a href="{p}service-areas/">Service areas</a></li><li><a href="{p}planning/">Plan your project</a></li><li><a href="{p}financing/">Financing</a></li><li><a href="{p}about/">About</a></li><li><a href="{p}playgrounds/">Playground services</a></li><li><a href="{p}contact/">Contact</a></li></ul></div>
 <div><h2>Contact</h2><address>
  <a class="ftr-big" href="{S["call"]}">{S["phone"]}</a>
  <a href="mailto:{S["email"]}" style="overflow-wrap:anywhere">{S["email"]}</a>
  <span>{S["street"]}<br>{S["city"]}, {S["region"]} {S["zip"]}</span>
 </address></div>
</div>
<div class="ftr__legal"><span>© {S["year"]} {S["legal"]}. *Financing is provided by a third-party lender and is subject to credit approval.</span><span><a href="{p}privacy/">Privacy</a> &nbsp;|&nbsp; <a href="{p}accessibility/">Accessibility</a></span></div>
</div></footer>
<nav class="actionbar" aria-label="Quick contact">
 <a href="{SMS}">{ic("msg")}Text us</a>
 <a href="{S["call"]}">{ic("phone")}Call</a>
 <a class="cta" href="{p}contact/">Request an estimate</a>
</nav>
<script src="{p}assets/js/site.js?v={VER}" defer></script>
</body>
</html>
'''

def crumbs(path, items):
    p = rel(path)
    li = "".join(f'<li><a href="{p}{u.lstrip("/")}">{E(n)}</a></li>' for n, u in items[:-1])
    return f'<nav class="crumbs" aria-label="Breadcrumb"><ol>{li}<li aria-current="page">{E(items[-1][0])}</li></ol></nav>'

def cta_band(path, h="Tell us what you're working on", lead="Send a few details or call. We'll look at the site and give you a written, itemized proposal."):
    p = rel(path)
    chips = "".join(f'<a href="{p}contact/?service={s["slug"]}">{E(s["short"])}</a>' for s in SERVICES)
    return f'''<section class="sheet sheet--dark grid-bg" aria-labelledby="est-h"><div class="wrap est">
 <div><h2 id="est-h" class="d-l">{E(h)}</h2><p class="lead muted" style="margin-top:1.2rem">{E(lead)}</p>
  <p class="muted" style="margin:1.6rem 0 0">Start with what you need:</p><div class="picker">{chips}</div></div>
 <div class="contact-lines">
  <a href="{SMS}">{ic("msg")}<div><b>Text photos</b><span>Send pictures of the problem to {S["phone"]}.</span></div></a>
  <a href="{S["call"]}">{ic("phone")}<div><b>{S["phone"]}</b><span>Call. 24/7 for urgent site problems.</span></div></a>
  <a href="{p}contact/">{ic("doc")}<div><b>Request an estimate online</b><span>Three short steps.</span></div></a>
 </div>
</div></section>'''

def faq_block(faqs, dark=False):
    items = "".join(f'<details><summary>{E(q)}{ic("plus")}</summary><div class="ans"><p>{E(a)}</p></div></details>' for q, a in faqs)
    return f'<div class="faq">{items}</div>'

def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f: f.write(s)
    PAGES.append(path)

PAGES = []
VER = "20261224a"

def trust_list(cls="hero__trust"):
    return f'<ul class="{cls}">' + "".join(f'<li>{ic(TRUST_IC[i])}{E(t[0])}</li>' for i, t in enumerate(TRUST)) + "</ul>"

def tomball():
    return (S["lat"], S["lon"])

# ===================================================================== HOME
def home():
    path = "index.html"; p = rel(path)
    tabs = ""; panels = ""
    for i, s in enumerate(SERVICES):
        sel = "true" if i == 0 else "false"
        tabs += f'<button class="xp__tab" role="tab" id="t-{s["slug"]}" aria-controls="p-{s["slug"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{E(s["name"])}</button>'
        lis = "".join(f'<li>{E(n)}</li>' for n, _ in s["included"][:4])
        panels += f'''<div class="xp__panel" role="tabpanel" id="p-{s["slug"]}" aria-labelledby="t-{s["slug"]}"{' hidden' if i else ''}>
  <div>{art.SERVICE_ART[s["art"]]()}</div>
  <div><h3 class="h3">{E(s["name"])}</h3><p class="muted">{E(s["lead"])}</p><ul>{lis}</ul><a class="tlink" href="{p}services/{s["slug"]}/">See how we do {E(s["short"].lower())} {ic("arrow")}</a></div>
 </div>'''
    steps = "".join(f'<li class="proc__step"><span class="n">{i+1}</span><h3 class="h3">{E(t)}</h3><p>{E(b)}</p></li>' for i, (t, b) in enumerate(PROCESS))
    res = [s for s in SERVICES if s["group"] in ("Both", "Residential")]
    com = [s for s in SERVICES if s["group"] in ("Both", "Commercial")]
    def lis(ss): return "".join(f'<li><a href="{p}services/{s["slug"]}/">{E(s["name"])}</a></li>' for s in ss)
    spec = "".join(f'<div><dt>{E(t[0].rstrip("*"))}</dt><dd>{E(t[1])}</dd></div>' for t in TRUST) + '<div><dt>Payment terms</dt><dd>50% to schedule the work, 50% when it is complete, all in a written, itemized proposal.</dd></div>'
    body = f'''{head(path, "Drainage, Site Work & Concrete Contractor in Tomball, TX | Bluebonnet Construction Group",
       "French drains, land clearing, house pads, concrete, bollards and commercial property work in Tomball and Greater Houston. Owner-operated, insured crews, 24/7 response. Call " + S["phone"] + ".",
       (faq_ld(FAQ),))}
{header(path, True, banner=True)}
<main id="main" tabindex="-1">
<section class="hero hero--banner" aria-labelledby="h1">
 {banner(p)}
 <div class="wrap hero__copy">
  <h1 id="h1"><span class="kicker">Drainage, site work and concrete in Tomball, TX</span><span class="d-xl">Built right below the surface.</span></h1>
  <div class="hero__side">
   <p class="lead">The work that matters most ends up underground: the pad, the pipe, the grade. We build it so the slab stays put, the yard drains and the lot is ready for what comes next.</p>
   <div class="actions"><a class="btn btn--cta btn--lg" href="{p}contact/">Request an estimate {ic("arrow")}</a><a class="btn btn--line btn--lg" href="{S["call"]}">{ic("phone")} {S["phone"]}</a></div>
   {trust_list()}
  </div>
 </div>
</section>

<section class="sheet" aria-labelledby="intro-h"><div class="wrap intro">
 <div>
  <h2 id="intro-h" class="h2">You deal with the owner, from the first site walk to the final cleanup.</h2>
  <p class="lead muted" style="margin-top:1.4rem">Bluebonnet Construction Group is an owner-operated contractor based in Tomball. {S["owner"]} walks the site, writes the proposal and stays on the job until it's done, for homeowners, landowners and commercial properties.</p>
  <div class="intro__mark"><img src="{p}assets/img/logo-b-black.svg" alt="" width="104" height="78" loading="lazy"><b>{S["tagline"]}</b></div>
 </div>
 <dl class="spec">{spec}</dl>
</div></section>

<section class="sheet sheet--white" aria-labelledby="svc-h"><div class="wrap">
 <div class="sec-head"><h2 id="svc-h" class="h2">Pick the problem. We'll show you the fix.</h2><p class="lead muted">Every service starts with a drawing like these: what goes where, why, and what you'll see when it's done.</p></div>
 <div class="xp" data-tabs><div class="xp__tabs" role="tablist" aria-label="Services">{tabs}</div><div>{panels}</div></div>
</div></section>

<section class="sheet sheet--dark grid-bg" aria-labelledby="proc-h" data-process><div class="wrap">
 <div class="sec-head"><h2 id="proc-h" class="d-l">From first walk to final grade</h2><p class="lead muted">Scroll through a job. The drawing builds the same lot, stage by stage, the way the work happens in the field.</p></div>
 <div class="proc"><div class="proc__art"><div class="proc__frame">{art.process()}</div></div><ol class="proc__steps">{steps}</ol></div>
</div></section>

<section class="sheet" aria-labelledby="ba-h"><div class="wrap">
 <div class="sec-head"><h2 id="ba-h" class="h2">Where the water goes after the work</h2><p class="lead muted">Drag the handle. Most standing-water problems come down to grade and an outlet, and the fix is usually a combination of both.</p></div>
 <div class="ba" data-ba>
  <div class="ba__before">{art.yard(False)}</div>
  <div class="ba__after">{art.yard(True)}</div>
  <input class="ba__range" type="range" min="0" max="100" value="50" aria-label="Before and after comparison. Use the arrow keys to reveal the after drawing.">
  <span class="ba__line"></span><span class="ba__knob" aria-hidden="true"><svg class="ic" viewBox="0 0 24 24"><path d="m9 6-6 6 6 6M15 6l6 6-6 6"/></svg></span>
  <span class="ba__tag ba__tag--b">Before</span><span class="ba__tag ba__tag--a">After</span>
 </div>
 <div class="ba-copy"><p><b>Before:</b> the yard slopes toward the house, so rain runs to the slab and stands there.</p><p><b>After:</b> the ground is regraded away from the slab, and a swale, catch basin and French drain carry the water off. <a href="{p}services/drainage-civil/">See drainage work</a>.</p></div>
</div></section>

<section class="sheet sheet--white" aria-labelledby="aud-h"><div class="wrap">
 <div class="sec-head"><h2 id="aud-h" class="h2">For homes, land and commercial properties</h2><p class="lead muted">Same owner, same written proposals, whether it's one backyard or a retail center.</p></div>
 <div class="split2">
  <div><span class="label-line">Homes and land</span><h3 class="h3">Homeowners and landowners</h3><p class="who">Standing water, a new shop slab, a lot to clear, a pad for a new house or a driveway that finally holds up.</p><ul>{lis(res)}</ul><a class="btn btn--cta" href="{p}contact/?type=residential">Start a home or land project</a></div>
  <div><span class="label-line">Commercial</span><h3 class="h3">Property managers and businesses</h3><p class="who">Retail centers, offices, churches, schools, HOAs and municipal sites that need one accountable contractor for site work and repairs.</p><ul>{lis(com)}</ul><a class="btn btn--cta" href="{p}contact/?type=commercial">Start a commercial project</a></div>
 </div>
</div></section>

{area_section(path)}

<section class="sheet" aria-labelledby="faq-h"><div class="wrap cols2">
 <div><h2 id="faq-h" class="h2">Questions people ask before they call</h2><p class="lead muted" style="margin-top:1.2rem">Planning something bigger? Read <a href="{p}planning/">how to plan your project</a>: permits, utility locates and what drives the price.</p></div>
 {faq_block(FAQ)}
</div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

def county(a):
    return a[5] + (" County" if a[2] == "TX" and "/" not in a[5] else "")

def area_section(path, full=False):
    p = rel(path)
    base = tomball()
    btns = ""
    for a in AREAS:
        mi = art.miles(base, (a[3], a[4]))
        dist = "Our home base" if a[0] == "tomball" else f"About {round(mi)} miles from our Tomball office, straight line"
        btns += (f'<li><button type="button" data-city-btn="{a[0]}" data-name="{E(a[1])}, {a[2]}" data-county="{E(county(a))}" '
                 f'data-dist="{dist}" data-href="{p}service-areas/#{a[0]}" aria-pressed="{"true" if a[0] == "tomball" else "false"}">{E(a[1])}</button></li>')
    t = AREAS[0]
    return f'''<section class="sheet sheet--dark grid-bg" aria-labelledby="map-h"><div class="wrap" data-map>
 <div class="sec-head"><h2 id="map-h" class="d-l">Based in Tomball. Working from Katy to Lake Charles.</h2><p class="lead muted">Greater Houston, Southeast Texas and Southwest Louisiana. Not on the map? If we can get equipment to the site, we'll quote it.</p></div>
 <div class="mapx"><div>{art.area_map(AREAS, "tomball")}</div>
  <div><ul class="cities">{btns}</ul>
   <div class="city-card" aria-live="polite"><h3>{t[1]}, {t[2]}</h3><p class="muted"><span data-county>{E(county(t))}</span><br><span data-dist>Our home base</span></p><a class="tlink" style="color:#fff" href="{p}service-areas/#tomball">Local notes for this area {ic("arrow")}</a></div>
  </div></div>
</div></section>'''

# ================================================================= SERVICES
def service_page(s):
    path = f'services/{s["slug"]}/index.html'; p = rel(path)
    items = [("Home", "/"), ("Services", "/services/"), (s["name"], f'/services/{s["slug"]}/')]
    svc_ld = {"@context": "https://schema.org", "@type": "Service", "name": s["name"], "serviceType": s["name"], "description": s["desc"],
              "provider": {"@id": S["url"] + "/#business"}, "url": f'{S["url"]}/services/{s["slug"]}/',
              "areaServed": [{"@type": "City", "name": f"{a[1]}, {a[2]}"} for a in AREAS]}
    inc = "".join(f'<li><b>{E(n)}</b><span>{E(d)}</span></li>' for n, d in s["included"])
    signs = "".join(f'<li>{ic("check")}<span>{E(x)}</span></li>' for x in s["signs"])
    cost = "".join(f'<li>{ic("check")}<span>{E(x)}</span></li>' for x in s["cost"])
    steps = "".join(f'<li><span class="n">{i+1}</span><b>{E(t)}</b><span>{E(b)}</span></li>' for i, (t, b) in enumerate([PROCESS[0], PROCESS[1], ("Do the work", "Scope is confirmed in writing, then we schedule the work and keep you posted to the finish."), PROCESS[6]]))
    others = "".join(f'<a href="{p}services/{o["slug"]}/">{E(o["name"])}</a>' for o in SERVICES if o is not s)
    areas = ", ".join(a[1] for a in AREAS[:-1]) + " and " + AREAS[-1][1]
    body = f'''{head(path, s["title"], s["desc"], (crumbs_ld(items), svc_ld, faq_ld(s["faq"])))}
{header(path, True, "services")}
<main id="main" tabindex="-1">
<section class="phead phead--art grid-bg--fine"><div class="wrap svc-hero">
 <div style="padding-bottom:clamp(40px,6vw,80px)">{crumbs(path, items)}<h1><span class="kicker">{E(s["name"])}</span><span class="d-l">{E(s["h1"])}</span></h1><p class="lead">{E(s["lead"])}</p>
  <div class="actions"><a class="btn btn--cta btn--lg" href="{p}contact/?service={s["slug"]}">Request an estimate {ic("arrow")}</a><a class="btn btn--line btn--lg" href="{S["call"]}">{ic("phone")} {S["phone"]}</a></div></div>
 <div class="svc-hero__art art-dark">{art.SERVICE_ART[s["art"]]()}</div>
</div></section>

<section class="sheet" aria-labelledby="inc-h"><div class="wrap">
 <div class="sec-head"><h2 id="inc-h" class="h2">What the work includes</h2><p class="lead muted">Every job starts with a site visit and a written, itemized proposal. Scope is confirmed in writing before work begins.</p></div>
 <ul class="inc">{inc}</ul>
</div></section>

<section class="sheet sheet--white sheet--tight" aria-labelledby="sig-h"><div class="wrap cols2">
 <div class="panel"><h2 id="sig-h" class="h3" style="margin-bottom:1.2rem">Signs you need this</h2><ul class="checks">{signs}</ul></div>
 <div class="panel"><h2 class="h3" style="margin-bottom:.6rem">What drives the price</h2><p class="muted">We don't quote from a price list. Your written proposal is built from what's on your site, mainly:</p><ul class="checks" style="margin-top:1rem">{cost}</ul></div>
</div></section>

<section class="sheet sheet--tight" aria-labelledby="how-h"><div class="wrap">
 <h2 id="how-h" class="h2" style="margin-bottom:clamp(28px,4vw,48px)">How it works</h2>
 <ol class="steps-mini">{steps}</ol>
 <p class="muted" style="margin-top:24px">Who we work with: {E(s["who"])} {"" if s["slug"]=="remodels-rollouts" else "Serving " + E(areas) + "."}</p>
 {trust_list("hero__trust on-light-trust")}
</div></section>

<section class="sheet sheet--white" aria-labelledby="sfaq-h"><div class="wrap cols2">
 <div><h2 id="sfaq-h" class="h2">{E(s["name"])} questions</h2><p class="lead muted" style="margin-top:1.2rem">Something else? Call or text {S["phone"]}.</p></div>
 {faq_block(s["faq"])}
</div></section>

<section class="sheet sheet--tight"><div class="wrap"><h2 class="h3" style="margin-bottom:20px">Other services</h2><div class="related">{others}</div></div></section>
{cta_band(path, f"Get a written proposal for {s['short'].lower()}")}
</main>
{footer(path)}'''
    write(path, body)

def services_index():
    path = "services/index.html"; p = rel(path)
    items = [("Home", "/"), ("Services", "/services/")]
    rows = "".join(f'<a class="svc-row" href="{p}services/{s["slug"]}/"><div>{art.SERVICE_ART[s["art"]]()}</div><div><h2>{E(s["name"])}</h2><p>{E(s["lead"])}</p></div><span class="go">{ic("arrow")}</span></a>' for s in SERVICES)
    body = f'''{head(path, "Construction Services in Tomball & Greater Houston | Bluebonnet Construction Group",
       "Drainage, site work and excavation, concrete, bollards, commercial property maintenance, remodels and rollouts, and holiday lighting across Greater Houston. Call " + S["phone"] + ".", (crumbs_ld(items),))}
{header(path, True, "services")}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap">{crumbs(path, items)}<h1><span class="kicker">Services</span><span class="d-l">What we build, repair and install</span></h1><p class="lead">For homeowners, landowners and commercial properties across Greater Houston, Southeast Texas and Southwest Louisiana.</p></div></section>
<section class="sheet sheet--white"><div class="wrap svc-list">{rows}</div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

# ================================================================= PROJECTS
def projects():
    path = "projects/index.html"; p = rel(path)
    items = [("Home", "/"), ("Projects", "/projects/")]
    shown = [x for x in PROJECTS if x["show"]]
    if shown:
        grid = '<div class="cap-grid">' + "".join(
            f'<figure class="cap"><img src="{p}{x["photo"]}" alt="{E(x["title"])} in {E(x["place"])}" loading="lazy"><div><h3>{E(x["title"])}</h3><p>{E(x["place"])}. {E(x["summary"])}</p></div></figure>' for x in shown) + "</div>"
    else:
        grid = f'''<div class="empty"><h2 class="h3">Field photos are on the way</h2><p class="muted" style="margin-top:.6rem;max-width:60ch">We're photographing current jobs so this page shows real work: the site before, the work in progress and the finished result, with the town and scope for each. Until then, ask us for photos of work like yours. Text {S["phone"]} and we'll send them.</p><div class="actions"><a class="btn btn--cta" href="{SMS}">{ic("msg")} Text for project photos</a><a class="btn btn--line" href="{p}contact/">Request an estimate</a></div></div>'''
    caps = "".join(f'<a class="cap" href="{p}services/{s["slug"]}/">{art.SERVICE_ART[s["art"]]()}<div><h3>{E(s["name"])}</h3><p>{E(s["card"])}</p></div></a>' for s in SERVICES)
    body = f'''{head(path, "Projects | Bluebonnet Construction Group", "Drainage, site work, concrete and commercial projects by Bluebonnet Construction Group across Greater Houston and Southeast Texas.", (crumbs_ld(items),))}
{header(path, True, "projects")}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap">{crumbs(path, items)}<h1><span class="kicker">Projects</span><span class="d-l">Work in the field</span></h1><p class="lead">Before, during and after, with the town and the scope for every job.</p></div></section>
<section class="sheet sheet--tight"><div class="wrap">{grid}</div></section>
<section class="sheet sheet--white" aria-labelledby="ba-h"><div class="wrap">
 <div class="sec-head"><h2 id="ba-h" class="h2">A typical drainage correction</h2><p class="lead muted">Drag to compare. This is a drawing of a common problem and its fix, not a photo of a specific job.</p></div>
 <div class="ba" data-ba><div class="ba__before">{art.yard(False)}</div><div class="ba__after">{art.yard(True)}</div>
  <input class="ba__range" type="range" min="0" max="100" value="50" aria-label="Before and after comparison. Use the arrow keys to reveal the after drawing."><span class="ba__line"></span><span class="ba__knob" aria-hidden="true"><svg class="ic" viewBox="0 0 24 24"><path d="m9 6-6 6 6 6M15 6l6 6-6 6"/></svg></span><span class="ba__tag ba__tag--b">Before</span><span class="ba__tag ba__tag--a">After</span></div>
</div></section>
<section class="sheet"><div class="wrap"><h2 class="h2" style="margin-bottom:clamp(28px,4vw,48px)">The kinds of work we take on</h2><div class="cap-grid">{caps}</div></div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

# ============================================================ SERVICE AREAS
AREA_NOTES = {
 "Harris": "In unincorporated Harris County, the County Engineer requires a permit for development, a permit for any driveway in the public right-of-way, and a site plan and fill affidavit for fill; floodplain work has stricter rules.",
 "Montgomery": "Montgomery County's development regulations count grading and filling as development. An engineered drainage plan is generally required for a single home only when 15,000 square feet or more is disturbed.",
}
def service_areas():
    path = "service-areas/index.html"; p = rel(path)
    items = [("Home", "/"), ("Service areas", "/service-areas/")]
    base = tomball()
    secs = ""
    for a in AREAS:
        mi = art.miles(base, (a[3], a[4]))
        dist = "Home base. Our office is at 410 Chestnut Business Park Drive." if a[0] == "tomball" else f"About {round(mi)} miles from our Tomball office, straight line."
        secs += f'<section id="{a[0]}" aria-labelledby="a-{a[0]}"><h3 id="a-{a[0]}">{E(a[1])}, {a[2]}</h3><p>{E(county(a))}. {dist}</p></section>'
    body = f'''{head(path, "Service Areas: Tomball, Magnolia, The Woodlands, Katy & More | Bluebonnet Construction Group",
       "Bluebonnet Construction Group works from Tomball across Greater Houston, Southeast Texas and Southwest Louisiana: Magnolia, Cypress, Spring, The Woodlands, Conroe, Katy, Houston, Beaumont and Lake Charles.", (crumbs_ld(items),))}
{header(path, True, "areas")}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap">{crumbs(path, items)}<h1><span class="kicker">Service areas</span><span class="d-l">Where we work</span></h1><p class="lead">Based in Tomball, working across Greater Houston, Southeast Texas and Southwest Louisiana. If we can get equipment to the site, we'll quote it.</p></div></section>
{area_section(path).replace('id="map-h" class="d-l"', 'id="map-h" class="h2"')}
<section class="sheet"><div class="wrap">
 <div class="sec-head"><h2 class="h2">Towns we serve</h2><p class="lead muted">Call {S["phone"]} for anywhere in between.</p></div>
 <div class="area-list">{secs}</div>
</div></section>
<section class="sheet sheet--white"><div class="wrap cols2">
 <div><h2 class="h2">What's different about building here</h2><p class="lead muted" style="margin-top:1.2rem">Local ground and local rules shape the work as much as the plans do.</p></div>
 <div class="prose">
  <h3>Clay that moves</h3><p>Much of the Houston area sits on clay-rich soils that swell when wet, shrink and crack when dry, and drain slowly. That's why pads are built in compacted layers and why drainage is planned before concrete is poured. The USDA describes these soils in its <a href="https://www.nrcs.usda.gov/conservation-basics/natural-resource-concerns/soil/vertisols">Vertisols overview</a>.</p>
  <h3>Heavy rain, twice a year</h3><p>The National Weather Service's 1991 to 2020 normals put Bush Intercontinental Airport at about 52 inches of rain a year, with June and October the wettest months. Drainage has to handle the storm, not the average.</p>
  <h3>Rules change at the county line</h3><p>{AREA_NOTES["Harris"]}</p><p>{AREA_NOTES["Montgomery"]}</p><p>The City of Tomball requires a driveway permit. Rules inside other cities differ again, so we check what applies to your address before work starts. More in <a href="{p}planning/">how to plan your project</a>.</p>
 </div>
</div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

# ================================================================= PLANNING
def planning():
    path = "planning/index.html"; p = rel(path)
    items = [("Home", "/"), ("Plan your project", "/planning/")]
    faqs = [
        ("How much notice does Texas require before digging?", "Texas law requires notice to the one-call center (Texas811) no later than 48 hours before excavation, not counting weekends and legal holidays, and no earlier than 14 days before. Utility locates are free."),
        ("Do I need a permit for drainage, fill or a driveway?", "It depends on where the property is. Unincorporated Harris County, Montgomery County and the City of Tomball each have their own rules, and floodplain lots have extra ones. We check before work starts."),
        ("What should I send before the site visit?", "Photos of the problem area (during or right after rain is best for drainage), the address, a survey or plat if you have one, and any HOA rules that apply."),
    ]
    body = f'''{head(path, "Plan Your Site Work, Drainage or Concrete Project | Bluebonnet Construction Group",
       "What to have ready before a site visit, how permits differ in Harris County, Montgomery County and Tomball, the Texas 811 rule, and what drives the cost of site work.", (crumbs_ld(items), faq_ld(faqs)))}
{header(path, True)}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap">{crumbs(path, items)}<h1><span class="kicker">Plan your project</span><span class="d-l">What to know before the dirt moves</span></h1><p class="lead">A short guide to the things that change the scope, the schedule and the price of site work, drainage and concrete around Houston.</p></div></section>
<section class="sheet"><div class="wrap cols2">
 <div class="prose">
  <h2 style="margin-top:0">Before the site visit</h2>
  <ul><li>Take photos of the problem. For drainage, photos during or right after rain show the most.</li><li>Find your survey or plat if you have one. It shows property lines, easements and sometimes elevations.</li><li>Check HOA rules if you're in an HOA. Some need approval for grading, driveways or structures.</li><li>Note where gates are and how wide. Equipment access affects the method and the price.</li></ul>
  <p>Text photos to <a href="{SMS}">{S["phone"]}</a>. It helps us come prepared.</p>
  <h2>Call 811 before anyone digs</h2>
  <p>Texas law requires notice to the one-call center no later than 48 hours before excavation, not counting weekends and legal holidays, and no earlier than 14 days before. Utility owners then mark their lines. The service is free. <a href="https://www.texas811.org/homeowner">Texas811 explains how it works</a>.</p>
  <h2>Permits depend on your address</h2>
  <p>{AREA_NOTES["Harris"]} See the <a href="https://oce.harriscountytx.gov/Services/Permits/FAQ">Harris County Engineering permit FAQ</a>.</p>
  <p>{AREA_NOTES["Montgomery"]}</p>
  <p>The City of Tomball requires a driveway permit, with a higher fee when a culvert is part of the work. Other cities have their own rules. We check what applies before work starts.</p>
  <div class="note-box">This page is general information, not legal or engineering advice. Requirements change. Your proposal lists the permits we expect for your job.</div>
 </div>
 <div>
  <div class="panel"><h2 class="h3" style="margin-bottom:.8rem">What drives the price of site work</h2>
   <ul class="checks"><li>{ic("check")}<span>Size: square feet, linear feet, acres or cubic yards</span></li><li>{ic("check")}<span>Access for equipment and trucks</span></li><li>{ic("check")}<span>Soil conditions and how wet the site is</span></li><li>{ic("check")}<span>How far fill, spoils or water have to travel</span></li><li>{ic("check")}<span>Permits, inspections and engineering if required</span></li><li>{ic("check")}<span>Restoration of grass, beds and concrete afterward</span></li></ul>
   <p class="muted" style="margin-top:1rem">Every job gets a written, itemized proposal so you can see what each part costs.</p></div>
  <div class="mt-l">{faq_block(faqs)}</div>
 </div>
</div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

# ===================================================== FINANCING / ABOUT / PG
def financing():
    path = "financing/index.html"; p = rel(path)
    items = [("Home", "/"), ("Financing", "/financing/")]
    steps = [("Request an estimate", "Tell us you're interested in financing when you reach out."), ("Get a written proposal", "You get an itemized proposal for the work."), ("Apply with the lender", "Approval and terms come from the third-party lender."), ("Schedule the work", "Once approved, we put the job on the calendar.")]
    li = "".join(f'<li><span class="n">{i+1}</span><b>{E(t)}</b><span>{E(b)}</span></li>' for i, (t, b) in enumerate(steps))
    body = f'''{head(path, "21-Month 0% Financing for Construction Work | Bluebonnet Construction Group", "Spread the cost of drainage, site work, concrete and other projects over 21 months at 0% interest for qualified customers, subject to credit approval.", (crumbs_ld(items),))}
{header(path, True, "financing")}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap">{crumbs(path, items)}<h1><span class="kicker">Financing</span><span class="d-l">21 months. 0% interest.*</span></h1><p class="lead">Get the work done now and spread the cost over 21 months with 0% interest financing for qualified customers.</p>
 <div class="actions"><a class="btn btn--cta btn--lg" href="{p}contact/?financing=yes">Ask about financing {ic("arrow")}</a><a class="btn btn--line btn--lg" href="{S["call"]}">{ic("phone")} {S["phone"]}</a></div></div></section>
<section class="sheet"><div class="wrap"><h2 class="h2" style="margin-bottom:clamp(28px,4vw,48px)">How it works</h2><ol class="steps-mini">{li}</ol>
<p class="fine" style="margin-top:24px;max-width:80ch">*Financing is provided by a third-party lender and is subject to credit approval. Terms and availability may change. Ask us for current details and the lender's disclosures before you apply.</p></div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

def about():
    path = "about/index.html"; p = rel(path)
    items = [("Home", "/"), ("About", "/about/")]
    body = f'''{head(path, "About Bluebonnet Construction Group | Owner-Operated in Tomball, TX", "Bluebonnet Construction Group is an owner-operated construction company in Tomball, Texas, led by Brennan Brooks, serving Greater Houston and Southeast Texas.", (crumbs_ld(items),))}
{header(path, True, "about")}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap">{crumbs(path, items)}<h1><span class="kicker">About</span><span class="d-l">Safety. Quality. Trust.</span></h1><p class="lead">Bluebonnet Construction Group is an owner-operated construction company based in Tomball, Texas, serving Greater Houston, Southeast Texas and Southwest Louisiana.</p></div></section>
<section class="sheet"><div class="wrap cols2">
 <div class="prose"><h2 style="margin-top:0">One owner on every job</h2><p>Founded and led by {S["owner"]}, Bluebonnet takes on drainage and civil work, site work and excavation, concrete, bollard installation, commercial property maintenance, remodels and rollouts, and holiday lighting.</p><p>From the first site visit to the final cleanup, Brennan stays hands-on with every project and holds the work to the standard he'd expect on his own property.</p>
 <h2>What we stand for</h2><p><b>Safety</b> means insured crews and a site that's controlled while we work. <b>Quality</b> means doing the part underground right, because that's the part nobody sees later. <b>Trust</b> means written proposals with clear terms and a job site we leave clean.</p></div>
 <div><dl class="spec">{"".join(f'<div><dt>{E(t[0].rstrip("*"))}</dt><dd>{E(t[1])}</dd></div>' for t in TRUST)}<div><dt>Based in</dt><dd>{S["street"]}, {S["city"]}, {S["region"]} {S["zip"]}</dd></div></dl>
 <div class="panel mt-l"><img class="pg-logo" src="{p}assets/img/logo-pg-navy.png" alt="Bluebonnet PlayGuard LLC" width="161" height="153" loading="lazy"><h2 class="h3" style="margin:1rem 0 .6rem">Playground services</h2><p class="muted">Our sister company, <a href="https://playguardpros.com">Bluebonnet PlayGuard LLC</a>, provides playground safety inspections led by a Certified Playground Safety Inspector (CPSI), impact testing, and playground installation and repair.</p></div></div>
</div></section>
{cta_band(path)}
</main>
{footer(path)}'''
    write(path, body)

def playgrounds():
    path = "playgrounds/index.html"; p = rel(path)
    items = [("Home", "/"), ("Playground services", "/playgrounds/")]
    body = f'''{head(path, "Playground Inspections & Installation | Bluebonnet PlayGuard", "Playground inspections, impact testing, installation and repair are provided by our sister company, Bluebonnet PlayGuard LLC, led by a Certified Playground Safety Inspector (CPSI).", (crumbs_ld(items),))}
{header(path, True)}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap narrow">{crumbs(path, items)}<img class="pg-logo" src="{p}assets/img/logo-pg-navy.png" alt="Bluebonnet PlayGuard LLC" width="161" height="153" style="margin-bottom:24px"><h1 class="d-l">Playground services</h1><p class="lead">Playground inspections, impact (HIC) testing, installation and repair are provided by our sister company, Bluebonnet PlayGuard LLC, led by a Certified Playground Safety Inspector (CPSI).</p>
<div class="actions"><a class="btn btn--cta btn--lg" href="https://playguardpros.com">Visit Bluebonnet PlayGuard {ic("arrow")}</a><a class="btn btn--line btn--lg" href="{S["call"]}">{ic("phone")} {S["phone"]}</a></div></div></section>
</main>
{footer(path)}'''
    write(path, body)

def simple(path, title, desc, h1, inner, noindex=False, crumb=None):
    items = [("Home", "/"), (crumb or h1, "/" + path.replace("index.html", ""))]
    body = f'''{head(path, title, desc, (crumbs_ld(items),), noindex)}
{header(path, True)}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine"><div class="wrap narrow">{crumbs(path, items)}<h1 class="d-l">{E(h1)}</h1></div></section>
<section class="sheet sheet--tight"><div class="wrap narrow prose">{inner}</div></section>
</main>
{footer(path)}'''
    write(path, body)

# ================================================================== CONTACT
def contact():
    path = "contact/index.html"; p = rel(path)
    items = [("Home", "/"), ("Contact", "/contact/")]
    tiles = "".join(f'<label class="tile"><input type="radio" name="service" value="{s["slug"]}" required><span>{E(s["name"])}<small>{E(s["card"])}</small></span></label>' for s in SERVICES)
    tiles += '<label class="tile"><input type="radio" name="service" value="playground" required><span>Playground work<small>Inspection or installation through Bluebonnet PlayGuard.</small></span></label>'
    tiles += '<label class="tile"><input type="radio" name="service" value="other" required><span>Something else<small>Not sure what it\'s called? Pick this.</small></span></label>'
    def radios(name, opts, checked=None):
        return "".join(f'<label class="tile"><input type="radio" name="{name}" value="{E(o)}"{" checked" if o == checked else ""}><span>{E(o)}</span></label>' for o in opts)
    body = f'''{head(path, "Request an Estimate | Bluebonnet Construction Group", "Request an estimate for drainage, site work, concrete, bollards or commercial work in Greater Houston. Call or text " + S["phone"] + " or send the form.", (crumbs_ld(items),))}
{header(path, False)}
<main id="main" tabindex="-1">
<section class="sheet sheet--tight"><div class="wrap">
 {crumbs(path, items).replace('class="crumbs"', 'class="crumbs" style="color:var(--steel)"')}
 <h1 class="d-l" style="max-width:16ch">Request an estimate</h1>
 <p class="lead muted" style="margin:1rem 0 clamp(28px,4vw,48px)">Three short steps. We reply within one business day, and every job gets a written, itemized proposal after a site visit.</p>
 <div class="form-wrap">
 <form class="qf" id="quote" method="post" action="#" novalidate data-endpoint="{E(S["form_endpoint"])}" data-email="{S["email"]}" data-phone="{S["phone"]}" data-thanks="{p}thank-you/" aria-label="Estimate request">
  <div class="qf__prog" aria-hidden="true"><span class="on"></span><span></span><span></span></div>
  <p class="form__status" role="alert" hidden></p>
  <fieldset class="step"><legend>What do you need?</legend><p class="step-note">Pick the closest match. You can explain more in the next step.</p>
   <div class="tiles">{tiles}</div><p class="err" id="svc-err" hidden>Choose a service, or pick "Something else".</p></fieldset>
  <fieldset class="step"><legend>About the project</legend><p class="step-note">All optional. Anything you share helps us come prepared.</p>
   <div class="fld"><span class="lbl" id="pt-l">Property type</span><div class="tiles" role="radiogroup" aria-labelledby="pt-l">{radios("property_type", ["Home or land", "Commercial", "School, church or HOA", "Municipal"])}</div></div>
   <div class="fld"><span class="lbl" id="tm-l">When do you need it?</span><div class="tiles" role="radiogroup" aria-labelledby="tm-l">{radios("timing", ["Urgent", "Within a month", "In 1 to 3 months", "Just planning"])}</div></div>
   <div class="fld"><label for="f-budget">Budget range</label><select class="inp" id="f-budget" name="budget"><option value="">Prefer not to say</option><option>Under $5,000</option><option>$5,000 to $15,000</option><option>$15,000 to $50,000</option><option>Over $50,000</option></select></div>
   <div class="fld"><label for="f-location">Project address or nearest town</label><input class="inp" id="f-location" name="location" autocomplete="street-address"></div>
   <div class="fld"><label for="f-details">What's going on?</label><textarea class="inp" id="f-details" name="details" rows="4" aria-describedby="f-details-help"></textarea><span class="help" id="f-details-help">Size of the area, what's happening and your timing. You can text photos to {S["phone"]}.</span></div>
   <label class="chk"><input type="checkbox" name="financing" value="yes" id="f-fin"><span>I'm interested in 21-month 0% financing.</span></label></fieldset>
  <fieldset class="step"><legend>How do we reach you?</legend><p class="step-note">We'll call or text to set up a site visit.</p>
   <div class="row2"><div class="fld"><label for="f-name">Full name <span class="req" aria-hidden="true">*</span></label><input class="inp" id="f-name" name="name" autocomplete="name" required aria-describedby="f-name-err"><span class="err" id="f-name-err" hidden>Enter your name.</span></div>
   <div class="fld"><label for="f-phone">Phone <span class="req" aria-hidden="true">*</span></label><input class="inp" id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="f-phone-err"><span class="err" id="f-phone-err" hidden>Enter a 10-digit phone number.</span></div></div>
   <div class="fld"><label for="f-email">Email</label><input class="inp" id="f-email" name="email" type="email" autocomplete="email" aria-describedby="f-email-err"><span class="err" id="f-email-err" hidden>Enter an email address like name@example.com.</span></div>
   <label class="chk"><input type="checkbox" name="contact_consent" value="yes"><span>Bluebonnet may contact me by phone, text or email about this request. Message and data rates may apply. Reply STOP to opt out.</span></label>
   <div class="hp" aria-hidden="true"><label for="f-company">Leave this empty</label><input id="f-company" name="company_website" tabindex="-1" autocomplete="off"></div></fieldset>
  <div class="qf__nav"><button class="btn btn--line" type="button" data-back hidden>Back</button><button class="btn btn--cta btn--lg" type="button" data-next hidden>Next {ic("arrow")}</button><button class="btn btn--cta btn--lg" type="submit" data-send>Send my request</button></div>
 </form>
 <aside aria-label="Other ways to reach us">
  <div class="panel panel--dark"><h2 class="h3" style="margin-bottom:1rem">Rather talk?</h2>
   <div class="contact-lines">
    <a href="{SMS}">{ic("msg")}<div><b>Text photos</b><span>Send pictures to {S["phone"]}.</span></div></a>
    <a href="{S["call"]}">{ic("phone")}<div><b>{S["phone"]}</b><span>Call. 24/7 for urgent problems.</span></div></a>
    <a href="mailto:{S["email"]}">{ic("mail")}<div><b style="font-size:1rem;overflow-wrap:anywhere">{S["email"]}</b><span>Email</span></div></a>
    <div>{ic("pin")}<div><b style="font-size:1rem">{S["street"]}</b><span>{S["city"]}, {S["region"]} {S["zip"]}</span></div></div>
   </div></div>
 </aside>
 </div>
</div></section>
</main>
{footer(path)}'''
    write(path, body)

def thank_you():
    path = "thank-you/index.html"; p = rel(path)
    body = f'''{head(path, "Thank You | Bluebonnet Construction Group", "Your request was received.", (), True)}
{header(path, True)}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine" style="min-height:70vh"><div class="wrap narrow"><h1 class="d-l">Thanks. We got your request.</h1><p class="lead">We'll reach out within one business day. Need us sooner? Call {S["phone"]}.</p>
<div class="actions"><a class="btn btn--cta btn--lg" href="{S["call"]}">{ic("phone")} Call {S["phone"]}</a><a class="btn btn--line btn--lg" href="{p}">Back to home</a></div></div></section>
</main>
{footer(path)}'''
    write(path, body)

def not_found():
    path = "404.html"; pre = "/" if not STAGING else "./"
    body = f'''{head(path, "Page not found | Bluebonnet Construction Group", "That page doesn't exist.", (), True, pre=pre)}
{header(path, True, pre=pre)}
<main id="main" tabindex="-1">
<section class="phead grid-bg--fine" style="min-height:70vh"><div class="wrap narrow"><h1 class="d-l">That page isn't here.</h1><p class="lead">It may have moved when the site was rebuilt. Try a service below, or call {S["phone"]}.</p>
<div class="actions"><a class="btn btn--cta btn--lg" href="{pre}services/">See services</a><a class="btn btn--line btn--lg" href="{pre}">Home</a></div></div></section>
</main>
{footer(path, pre=pre)}'''
    write(path, body)

def redirects():
    """Old /areas/<town> URLs from the previous site still show in Google."""
    def stub(path, target):
        t = S["url"] + target
        write(path, f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{t}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={t}"><script>location.replace("{t}")</script></head><body><p>This page moved to <a href="{t}">{t}</a>.</p></body></html>')
    stub("areas/index.html", "/service-areas/")
    for a in AREAS:
        stub(f"areas/{a[0]}/index.html", f"/service-areas/#{a[0]}")

def sitemap():
    pages = [x for x in PAGES if not x.startswith("areas/") and x not in ("404.html", "thank-you/index.html")]
    pri = lambda x: "1.0" if x == "index.html" else "0.9" if x.startswith("services/") else "0.6" if x in ("privacy/index.html", "accessibility/index.html") else "0.8"
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'  <url><loc>{url(x)}</loc><lastmod>{TODAY}</lastmod><priority>{pri(x)}</priority></url>\n' for x in pages) + "</urlset>\n"
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f: f.write(xml)
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /_build/\nDisallow: /preview/\nDisallow: /thank-you/\n\nSitemap: {S['url']}/sitemap.xml\n")

if __name__ == "__main__":
    home(); services_index()
    for s in SERVICES: service_page(s)
    projects(); service_areas(); planning(); financing(); about(); playgrounds(); contact(); thank_you()
    simple("privacy/index.html", "Privacy Policy | Bluebonnet Construction Group", "How Bluebonnet Construction Group handles the information you send us.", "Privacy policy",
      f'''<p class="muted">Last updated December 10, 2026</p><p>When you request an estimate, call, text or email us, we collect the information you choose to send, such as your name, phone number, email, project address and project details, and use it only to respond, prepare proposals, schedule and perform work, and send invoices.</p><p>We do not sell your information. We share it only with service providers that help us run the business (for example our form-delivery, email, scheduling and payment providers) and when required by law.</p><p>If you agreed to be contacted by text message, you can reply STOP at any time to opt out.</p><p>This site does not use advertising trackers. To ask what information we hold about you, or to have it deleted, contact {S["email"]} or {S["phone"]}.</p>''')
    simple("accessibility/index.html", "Accessibility | Bluebonnet Construction Group", "Our commitment to an accessible website.", "Accessibility",
      f'''<p>We want everyone to be able to use this website. It is designed to meet the Web Content Accessibility Guidelines (WCAG) 2.2 at Level AA: it works with a keyboard and screen readers, supports text zoom, respects your device's reduced-motion setting, and uses color contrast that meets AA requirements. Every drawing on the site has a text description.</p><p>If anything on this site is hard to use, tell us at {S["phone"]} or {S["email"]} and we'll get you the information another way and fix the problem.</p>''')
    not_found()
    if not STAGING: redirects()
    sitemap()
    # One shared contact setting for any script on the site (same values as content.BUSINESS_CONTACT)
    with open(os.path.join(ROOT, "assets", "js", "business-contact.js"), "w") as f:
        f.write("/* Generated from _build/content.py BUSINESS_CONTACT. Edit there, not here. */\nwindow.businessContact = " + json.dumps(BUSINESS_CONTACT, indent=2) + ";\n")
    print(f"built {len(PAGES)} pages into {ROOT}")
