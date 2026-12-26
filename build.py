"""Builds the Rhythm Punjab website. Run: python3 build.py

Edit page content in src/*.html (the lines above --- are page settings),
then run this script. It writes:
  - the live pages (index.html, about.html, ...) with SEO tags, Google Tag Manager,
    structured data, image sizes and clean links (/about, /fees, ...)
  - sitemap.xml, robots.txt, llms.txt, _headers (security + caching), .assetsignore
  - spa/index.html, a one-file preview used only for the Claude artifact
"""
import hashlib
import json
import re
from pathlib import Path

from PIL import Image

SITE = "https://rhythmpunjabfolk.ca"
GTM_ID = "GTM-T8BP46XZ"
NAME = "Rhythm Punjab Folk Arts Academy"
PAGES = [("index.html", "Home"), ("about.html", "About"), ("programs.html", "Programs"), ("classes.html", "Classes"),
         ("trial.html", "Trial Class"), ("fees.html", "Fees"), ("pay.html", "Pay Online"), ("contact.html", "Contact")]
EXTRA = [("privacy.html", "Privacy Policy")]          # built and in the sitemap, linked from the footer only
IG = "https://www.instagram.com/rhythmpunjabfolk"
FB = "https://www.facebook.com/p/Rhythm-Punjab-Folk-Arts-Academy-61574737941746/"
DESIGNER = ("Inspire Web Studio", "https://inspirewebstudio.com")

IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.5 5.8a1 1 0 1 1 0 2 1 1 0 0 1 0-2z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.3 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3H14z"/></svg>'


def ver(path):
    return hashlib.md5(Path(path).read_bytes()).hexdigest()[:8]


CSS_V, FORMS_V = ver("style.css"), ver("assets/forms.js")


def read_src(f):
    meta, body = (Path("src") / f).read_text().split("\n---\n", 1)
    return dict(l.split(": ", 1) for l in meta.strip().splitlines()), body


def clean_url(f):
    return "/" if f == "index.html" else "/" + f[:-5]


# ---------- structured data (schema.org JSON-LD) ----------
ORG = {
    "@type": ["LocalBusiness", "EducationalOrganization"],
    "@id": SITE + "/#org",
    "name": NAME,
    "alternateName": "Rhythm Punjab",
    "description": "Bhangra and Dhol classes for kids age 4 and up in Edmonton, Alberta, led by Head Coach Gurmandeep Heera.",
    "url": SITE + "/",
    "logo": SITE + "/assets/logo-512.png",
    "image": SITE + "/assets/og-image.jpg",
    "telephone": "+1-780-288-4002",
    "email": "rhythmpunjabfolk@gmail.com",
    "foundingDate": "2025-04-04",
    "address": {"@type": "PostalAddress", "streetAddress": "337 Woodvale Road West NW",
                "addressLocality": "Edmonton", "addressRegion": "AB", "addressCountry": "CA"},
    "areaServed": {"@type": "City", "name": "Edmonton"},
    "sameAs": [IG, FB],
    "employee": {"@type": "Person", "name": "Gurmandeep Heera", "jobTitle": "Head Coach"},
    "knowsAbout": ["Bhangra", "Dhol", "Punjabi folk dance", "Jhoomar", "Dhamaal"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Classes", "itemListElement": [
        {"@type": "Offer", "name": "Bhangra classes, 1 child, 4 classes", "price": "60.00", "priceCurrency": "CAD",
         "itemOffered": {"@type": "Service", "name": "Bhangra classes"}},
        {"@type": "Offer", "name": "Bhangra classes, 2 children, 4 classes", "price": "100.00", "priceCurrency": "CAD",
         "itemOffered": {"@type": "Service", "name": "Bhangra classes"}},
        {"@type": "Offer", "name": "Dhol classes, per child, 1 month", "price": "150.00", "priceCurrency": "CAD",
         "itemOffered": {"@type": "Service", "name": "Dhol classes"}}]},
}
WEBSITE = {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": NAME,
           "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-CA"}


def jsonld(f, m, label):
    url = SITE + clean_url(f)
    page = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": m["title"],
            "description": m["description"], "isPartOf": {"@id": SITE + "/#website"},
            "about": {"@id": SITE + "/#org"}, "inLanguage": "en-CA"}
    graph = [ORG, WEBSITE, page]
    if f != "index.html":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": label, "item": url}]})
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph},
                                                              ensure_ascii=False) + "</script>"


GTM_HEAD = f"""<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>"""
GTM_BODY = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM_ID}" height="0" width="0" style="display:none;visibility:hidden" title="Google Tag Manager"></iframe></noscript>'


def css_tag(prod):
    """Live pages inline the stylesheet (one less round trip before the first paint)."""
    if prod:
        return "<style>" + re.sub(r"\s*\n\s*", "", Path("style.css").read_text()) + "</style>"
    return f'<link rel="stylesheet" href="style.css?v={CSS_V}">'


def head(m, active, label, prod):
    def link(f, n):
        cur = ' aria-current="page"' if f == active else ""
        cls = ' class="pay"' if f == "pay.html" else ""
        return f'<a href="{f}"{cur}{cls}>{n}</a>'
    left = "".join(link(f, n) for f, n in PAGES[:4])
    right = "".join(link(f, n) for f, n in PAGES[4:])
    mobile = "".join(link(f, n).replace(' class="pay"', "") for f, n in PAGES)
    url = SITE + clean_url(active)
    seo = ""
    if prod:
        seo = f"""<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{m['title']}">
<meta property="og:description" content="{m['description']}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/og-image.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="CA-AB"><meta name="geo.placename" content="Edmonton">
{jsonld(active, m, label)}
"""
    preload = f'<link rel="preload" href="{m["preload"]}" as="image" fetchpriority="high">\n' if m.get("preload") else ""
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{GTM_HEAD if prod else ""}
<title>{m['title']}</title>
<meta name="claude:search" content="{m['desc']}">
<meta name="description" content="{m['description']}">
<meta name="theme-color" content="#7a0f2e">
{seo}<link rel="icon" href="assets/favicon.png" sizes="64x64">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/rozha-one-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/mukta-mahee-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/mukta-mahee-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}{css_tag(prod)}
</head>
<body>
{GTM_BODY if prod else ""}
<a class="skip" href="#main">Skip to content</a>
<header class="site-head">
  <div class="head-in">
    <nav class="l" aria-label="Main">{left}</nav>
    <a class="brand" href="index.html" aria-label="{NAME} home"><img src="assets/logo-sm.webp" alt="{NAME} logo" width="96" height="96" fetchpriority="low"></a>
    <nav class="r" aria-label="More">{right}</nav>
    <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mobileNav" aria-label="Open menu">&#9776;</button>
  </div>
  <nav class="mobile-nav" id="mobileNav" aria-label="Mobile">{mobile}</nav>
</header>
<main id="main">
"""


FOOT = f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <img src="assets/logo-sm.webp" alt="" width="104" height="104" loading="lazy" decoding="async">
    <div class="motto">Dedication. Discipline. Dance.</div>
    <nav class="foot-links" aria-label="Footer">{''.join(f'<a href="{f}">{n}</a>' for f, n in PAGES)}</nav>
    <address class="contact-line">337 Woodvale Road West NW, Edmonton, AB &middot; <a href="tel:+17802884002">(780) 288-4002</a> &middot; <a href="mailto:rhythmpunjabfolk@gmail.com">rhythmpunjabfolk@gmail.com</a></address>
    <div class="social">
      <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a>
      <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a>
    </div>
    <small>&copy; <span id="yr">2026</span> {NAME}. Established April 4, 2025. &middot; <a href="privacy.html">Privacy Policy</a></small>
    <small class="credit">Website designed by <a href="{DESIGNER[1]}" target="_blank" rel="noopener">{DESIGNER[0]}</a></small>
  </div>
</footer>
<script>
{{const b=document.getElementById('menuBtn'),n=document.getElementById('mobileNav');
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');b.innerHTML=o?'&#10005;':'&#9776;'}});
document.getElementById('yr').textContent=new Date().getFullYear();}}
</script>
"""

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""

_dims = {}


def img_attrs(html):
    """Adds width/height (prevents layout shift) and lazy loading to every local image."""
    def fix(mt):
        tag, src = mt.group(0), mt.group(1)
        if "width=" not in tag and Path(src).exists():
            if src not in _dims:
                _dims[src] = Image.open(src).size
            w, h = _dims[src]
            tag = tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
        if "loading=" not in tag and "fetchpriority" not in tag:
            tag = tag.replace("<img ", '<img loading="lazy" decoding="async" ', 1)
        return tag
    return re.sub(r'<img [^>]*?src="(assets/[^"?]+)"[^>]*>', fix, html)


def prod_links(html):
    html = re.sub(r'href="(index|about|programs|classes|trial|fees|pay|contact|privacy)\.html(#[\w-]+)?"',
                  lambda m: f'href="{clean_url(m.group(1) + ".html")}{m.group(2) or ""}"', html)
    return html.replace('src="assets/forms.js"', f'src="assets/forms.js?v={FORMS_V}"')


ALL = PAGES + EXTRA
labels = dict(ALL)
for f, label in ALL:
    m, body = read_src(f)
    out = head(m, f, label, True) + body + FOOT
    if m.get("forms") == "yes":
        out += HOT + "\n"
    out += "</body>\n</html>\n"
    Path(f).write_text(prod_links(img_attrs(out)))
    print("built", f)

# ---------- sitemap, robots, llms.txt ----------
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for f, _ in ALL:
    sm.append(f"  <url><loc>{SITE}{clean_url(f)}</loc><priority>{'1.0' if f == 'index.html' else '0.8' if f != 'privacy.html' else '0.3'}</priority></url>")
sm.append("</urlset>")
Path("sitemap.xml").write_text("\n".join(sm) + "\n")
Path("robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")

Path("llms.txt").write_text(f"""# {NAME}

> Bhangra and Dhol classes for kids age 4 and up in Edmonton, Alberta, Canada. Founded April 4, 2025 and led by Head Coach Gurmandeep Heera, who has taught Bhangra since 2006 and competed since 2008, teaching more than 1,000 students.

## Key facts
- Location: 337 Woodvale Road West NW, Edmonton, AB (weekend classes)
- Phone / text: 780-288-4002
- Email: rhythmpunjabfolk@gmail.com
- Instagram: {IG}
- Facebook: {FB}
- Teaches: Bhangra (beginner, intermediate, competitive team) and Dhol; folk styles include Jhoomar and Dhamaal
- Achievement: 1st Place, India Film Festival of Alberta (IFFA) Dancefest 2026

## Class schedule
- Saturday 4 to 5pm: Intermediate Bhangra
- Saturday 5 to 6pm: Competitive Bhangra (Live)
- Saturday 6 to 7pm: Competitive Bhangra (Music)
- Sunday 3:30 to 4:30pm: Dhol
- Sunday 4 to 5pm: Beginner Bhangra, age 4 to 7

## Fees (plus 5% GST)
- Bhangra, 1 child: $60 per 4 classes
- Bhangra, 2 children: $100 per 4 classes
- Dhol: $150 per child per month

## Pages
- [Home]({SITE}/): overview, highlights, fees and class times
- [About]({SITE}/about): academy story, mission and Head Coach
- [Programs]({SITE}/programs): Bhangra and Dhol programs by level
- [Classes]({SITE}/classes): weekly class schedule
- [Trial Class]({SITE}/trial): book a trial class
- [Fees]({SITE}/fees): class fees and payment terms
- [Pay Online]({SITE}/pay): pay fees by card through Stripe
- [Contact]({SITE}/contact): phone, email, social links and enquiry form
""")

# ---------- security + caching headers (Cloudflare static assets) ----------
CSP = ("default-src 'self'; "
       "script-src 'self' 'unsafe-inline' https://www.googletagmanager.com https://*.googletagmanager.com https://static.cloudflareinsights.com; "
       "style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data: https://*.google-analytics.com https://*.googletagmanager.com https://*.doubleclick.net; "
       "font-src 'self'; "
       "connect-src 'self' https://api.web3forms.com https://cloudflareinsights.com https://*.google-analytics.com https://*.analytics.google.com https://*.googletagmanager.com https://*.doubleclick.net; "
       "frame-src https://www.googletagmanager.com; "
       "form-action 'self'; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; upgrade-insecure-requests")
Path("_headers").write_text((f"""/*
  Content-Security-Policy: {CSP}
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Content-Type-Options: nosniff
  X-Frame-Options: DENY
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=()
  Cross-Origin-Opener-Policy: same-origin

/style.css
  Cache-Control: public, max-age=31536000, immutable

/assets/fonts/*
  Cache-Control: public, max-age=31536000, immutable

/assets/forms.js
  Cache-Control: public, max-age=31536000, immutable

/assets/photos/*
  Cache-Control: public, max-age=2592000
""" + "".join(f"\n/assets/{n}\n  Cache-Control: public, max-age=2592000\n" for n in
               ("logo.webp", "logo-sm.webp", "favicon.png", "apple-touch-icon.png", "logo-512.png", "og-image.jpg"))))
Path(".assetsignore").write_text("build.py\nsrc\nspa\nREADME.md\n.nojekyll\n__pycache__\n.git\n.github\n")
print("built sitemap.xml, robots.txt, llms.txt, _headers, .assetsignore")

# ---------- one-file preview for the Claude artifact (hash routing) ----------
NAMES = {f: ("home" if f == "index.html" else f[:-5]) for f, _ in ALL}


def relink(html):
    return re.sub(r'href="(index|about|programs|classes|trial|fees|pay|contact|privacy)\.html(#[\w-]+)?"',
                  lambda m: f'href="#{NAMES[m.group(1) + ".html"]}"', html)


pages_html, titles = [], {}
for f, _ in ALL:
    m, body = read_src(f)
    titles[NAMES[f]] = m["title"]
    pages_html.append(f"<div class=\"page\" id=\"page-{NAMES[f]}\" data-title=\"{m['title']}\">\n{relink(body)}\n</div>")
hm, _ = read_src("index.html")
hm = dict(hm, desc="Website for a Punjabi folk arts academy in Edmonton teaching Bhangra and Dhol, with home, about, programs, class schedule, trial class booking, fees, online payment through Stripe and contact pages. Minimal white design with phulkari colour accents, a hero photo slideshow and the crest logo centred in the header. Dance school website.")
spa = relink(head(hm, "index.html", "Home", False)) + "\n".join(pages_html) + relink(FOOT)
spa += """<style>.page{display:none}.page.on{display:block}</style>
<script>
{const pages=[...document.querySelectorAll('.page')].map(p=>p.id.slice(5));
const links=[...document.querySelectorAll('.site-head a[href^="#"],.foot-links a')];
function go(first){const h=location.hash.slice(1);const name=h===''?'home':h;if(!pages.includes(name))return;
document.querySelectorAll('.page').forEach(p=>p.classList.toggle('on',p.id==='page-'+name));
links.forEach(a=>{if(a.getAttribute('href')==='#'+name)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
document.title=document.getElementById('page-'+name).dataset.title;
document.getElementById('mobileNav').classList.remove('open');
if(!first)window.scrollTo(0,0)}
addEventListener('hashchange',()=>go(false));go(true);}
</script>
""" + HOT + "\n</body>\n</html>\n"
Path("spa").mkdir(exist_ok=True)
Path("spa/index.html").write_text(img_attrs(spa).replace('href="#main"', 'href="#page-home"'))
print("built spa/index.html")
