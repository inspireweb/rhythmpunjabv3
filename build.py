"""Builds the static pages with a shared header and footer. Run: python3 build.py"""
from pathlib import Path

PAGES = [("index.html", "Home"), ("about.html", "About"), ("programs.html", "Programs"), ("classes.html", "Classes"), ("trial.html", "Trial Class"),
         ("fees.html", "Fees"), ("pay.html", "Pay Online"), ("contact.html", "Contact")]
IG = "https://www.instagram.com/rhythmpunjabfolk"
FB = "https://www.facebook.com/p/Rhythm-Punjab-Folk-Arts-Academy-61574737941746/"

IG_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2h10a5 5 0 0 1 5 5v10a5 5 0 0 1-5 5H7a5 5 0 0 1-5-5V7a5 5 0 0 1 5-5zm0 2a3 3 0 0 0-3 3v10a3 3 0 0 0 3 3h10a3 3 0 0 0 3-3V7a3 3 0 0 0-3-3H7zm5 3.5a4.5 4.5 0 1 1 0 9 4.5 4.5 0 0 1 0-9zm0 2a2.5 2.5 0 1 0 0 5 2.5 2.5 0 0 0 0-5zM17.5 5.8a1 1 0 1 1 0 2 1 1 0 0 1 0-2z"/></svg>'
FB_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.3 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.6l.4-3H14z"/></svg>'


def head(title, desc, active):
    def link(f, n):
        cur = ' aria-current="page"' if f == active else ""
        cls = ' class="pay"' if f == "pay.html" else ""
        return f'<a href="{f}"{cur}{cls}>{n}</a>'
    left = "".join(link(f, n) for f, n in PAGES[:4])
    right = "".join(link(f, n) for f, n in PAGES[4:])
    mobile = "".join(link(f, n).replace(' class="pay"', "") for f, n in PAGES)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{desc}">
<meta name="description" content="Rhythm Punjab Folk Arts Academy teaches traditional Bhangra and Dhol in Edmonton, Alberta. Led by Head Coach Gurmandeep Heera.">
<link rel="icon" href="assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Mukta+Mahee:wght@400;600;700&family=Rozha+One&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="site-head">
  <div class="head-in">
    <nav class="l" aria-label="Main">{left}</nav>
    <a class="brand" href="index.html" aria-label="Rhythm Punjab Folk Arts Academy home"><img src="assets/logo-sm.jpg" alt="Rhythm Punjab Folk Arts Academy logo"></a>
    <nav class="r" aria-label="More">{right}</nav>
    <button class="menu-btn" id="menuBtn" aria-expanded="false" aria-controls="mobileNav" aria-label="Open menu">&#9776;</button>
  </div>
  <nav class="mobile-nav" id="mobileNav" aria-label="Mobile">{mobile}</nav>
</header>
<main>
"""


FOOT = f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <img src="assets/logo-sm.jpg" alt="" width="120" height="120">
    <div class="motto">Dedication. Discipline. Dance.</div>
    <div class="foot-links">{''.join(f'<a href="{f}">{n}</a>' for f, n in PAGES)}</div>
    <div class="contact-line">337 Woodvale Road West NW, Edmonton, AB &middot; <a href="tel:+17802884002">(780) 288-4002</a> &middot; <a href="mailto:rhythmpunjabfolk@gmail.com">rhythmpunjabfolk@gmail.com</a></div>
    <div class="social">
      <a href="{IG}" target="_blank" rel="noopener" aria-label="Instagram">{IG_SVG}</a>
      <a href="{FB}" target="_blank" rel="noopener" aria-label="Facebook">{FB_SVG}</a>
    </div>
    <small>&copy; <span id="yr">2026</span> Rhythm Punjab Folk Arts Academy. Established April 4, 2025.</small>
  </div>
</footer>
<script>
{{const b=document.getElementById('menuBtn'),n=document.getElementById('mobileNav');
b.addEventListener('click',()=>{{const o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.innerHTML=o?'&#10005;':'&#9776;'}});
document.getElementById('yr').textContent=new Date().getFullYear();}}
</script>
"""

HOT = """<script type="module">const h=self.claude?.hot,$=i=>document.getElementById(i),v=e=>/checkbox|radio/.test(e.type)?e.checked:e.value,was={},t={},L=new Promise(r=>addEventListener('DOMContentLoaded',r)).then(()=>document.querySelectorAll('input,textarea,select').forEach(e=>{if(/^[cr]|-o/.test(e.type)||!/[^a-z](file|select-m.*|pass(wd|words?|code|phrase|port)?|pwd|[a-z]*(secret|token)|(api|private)[\\W_]*keys?|cc(n.*)?|(credit|debit)?card(n.*)?|cv[vc]|security[\\W_]*(code|num.*)|ssn|iban|pin(code)?|t?otp|(account|routing)[\\W_]*n(um(ber)?|o)|one-time)[^a-z]/i.test(['',e.type,e.id,e.name,e.autocomplete,e.ariaLabel,e.placeholder,e.labels?.[0]?.textContent,''].join().replace(/[A-Z]+/g,c=>' '+c)))was[e.id]=v(e)}));let n=0;for(const x of['keydown','pointerdown'])addEventListener(x,e=>e.isTrusted&&(n=0),true);addEventListener('input',e=>{t[e.target.id]=1;h?.snapshot(()=>({_:Object.keys(t).filter(i=>i in was&&$(i)).map(i=>[i,was[i],v($(i))]),n:n+1}))},true);h?.ready(async d=>{await L;if((n=d.n|0)<9)d._?.forEach(([i,a,b])=>{const e=$(i),c=e&&v(e);if(e&&was[i]===a&&c!==b)if(b===!!b)e.click();else if(e.value=b,e.value!==b)e.value=c;else for(const x of['input','change'])e.dispatchEvent(new Event(x,{bubbles:true}))})})</script>"""

for f, _ in PAGES:
    src = Path("src") / f
    text = src.read_text()
    meta, body = text.split("\n---\n", 1)
    m = dict(l.split(": ", 1) for l in meta.strip().splitlines())
    out = head(m["title"], m["desc"], f) + body + FOOT
    if m.get("forms") == "yes":
        out += HOT + "\n"
    out += "</body>\n</html>\n"
    Path(f).write_text(out)
    print("built", f)

# ---- Single-page version for the Claude artifact preview (hash routing) ----
import re
NAMES = {"index.html": "home", "about.html": "about", "programs.html": "programs",
         "classes.html": "classes", "trial.html": "trial", "fees.html": "fees", "pay.html": "pay", "contact.html": "contact"}

def relink(html):
    return re.sub(r'href="(index|about|programs|classes|trial|fees|pay|contact)\.html(#[\w-]+)?"',
                  lambda m: f'href="#{NAMES[m.group(1) + ".html"]}"', html)

pages_html, titles = [], {}
for f, _ in PAGES:
    meta, body = (Path("src") / f).read_text().split("\n---\n", 1)
    m = dict(l.split(": ", 1) for l in meta.strip().splitlines())
    titles[NAMES[f]] = m["title"]
    pages_html.append(f"<div class=\"page\" id=\"page-{NAMES[f]}\" data-title=\"{m['title']}\">\n{relink(body)}\n</div>")

spa = head(titles["home"], "Eight-page website for a Punjabi folk arts academy in Edmonton teaching Bhangra and Dhol, with home, about, programs, class schedule, trial class booking, fees and online payment through Stripe and contact pages. Minimal white design with phulkari colour accents, a trial class booking form and a fee calculator that adds the total per child with GST, with the crest logo centred in the header. Dance school website.", "index.html")
spa = relink(spa) + "\n".join(pages_html) + relink(FOOT)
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
Path("spa/index.html").write_text(spa)
print("built spa/index.html")
