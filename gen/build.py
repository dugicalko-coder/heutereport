# -*- coding: utf-8 -*-
import os, json, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from content import *

OUT = sys.argv[1]
E = html.escape
TODAY = "2026-12-17"

ORG = {
  "name": "Digital Denker e.U.", "owner": "Alminko Dugic", "fn": "FN 512208y",
  "street": "Huttengasse 18-24/3/7", "zip": "1160", "city": "Wien",
}
MAPQ = "Huttengasse+18,+1160+Wien"

ICON = {
 "wien": '<circle cx="32" cy="28" r="18"/><circle cx="32" cy="28" r="3"/><path d="M32 10v36M14 28h36M19 15l26 26M45 15L19 41M24 58l8-12 8 12M18 58h28"/>',
 "politik": '<path d="M10 24L32 10l22 14zM14 28v22M24 28v22M40 28v22M50 28v22M8 54h48"/>',
 "chronik": '<path d="M32 8L58 54H6z"/><path d="M32 24v14M32 44v3"/>',
 "wirtschaft": '<path d="M8 54h48M12 46l12-12 10 8 18-22"/><path d="M42 20h10v10"/>',
 "bauen-wohnen": '<path d="M8 32L32 12l24 20M14 28v26h36V28"/><path d="M27 54V40h10v14"/><circle cx="50" cy="12" r="5"/>',
 "kultur-freizeit": '<path d="M32 8l7 15 16 2-12 11 3 16-14-8-14 8 3-16L9 25l16-2z"/>',
 "gastro": '<path d="M12 22h32v16a14 14 0 0 1-14 14h-4a14 14 0 0 1-14-14zM44 26h4a6 6 0 0 1 0 12h-4M20 8c0 4 4 4 4 8M30 8c0 4 4 4 4 8"/>',
 "sport": '<circle cx="32" cy="32" r="22"/><path d="M32 22l9 7-3 11H26l-3-11zM32 10v12M41 29l12-4M38 40l7 10M26 40l-7 10M23 29l-12-4"/>',
}

def photo(name, P, alt, cls="ph", eager=False):
    return f'<figure class="{cls}"><img src="{P}img/{name}.jpg" alt="{E(alt)}" width="1200" height="800"{"" if eager else " loading=lazy"} decoding="async"><span class="ki">KI-Symbolbild</span></figure>'

def art(r, cls="art"):
    return f'<div class="{cls}" style="--c:{RCOL[r]}" aria-hidden="true"><svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round">{ICON[r]}</svg></div>'

SKYLINE = '''<svg class="sky" viewBox="0 0 800 420" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a6b"/><stop offset="1" stop-color="#1f3cff"/></linearGradient></defs>
<rect width="800" height="420" fill="url(#g)"/>
<g fill="#fff" opacity=".9"><circle cx="90" cy="60" r="2"/><circle cx="210" cy="40" r="1.6"/><circle cx="330" cy="80" r="1.4"/><circle cx="520" cy="50" r="2"/><circle cx="690" cy="90" r="1.5"/><circle cx="760" cy="30" r="1.8"/><circle cx="420" cy="30" r="1.2"/></g>
<circle cx="660" cy="80" r="34" fill="#ffe9a8"/>
<g stroke="#ffd2c4" stroke-width="3" fill="none"><circle cx="610" cy="230" r="95"/><circle cx="610" cy="230" r="10"/>
<path d="M610 135v190M515 230h190M543 163l134 134M677 163L543 297"/><path d="M565 400l45-80 45 80"/></g>
<g fill="#ff4d2e"><rect x="600" y="128" width="20" height="14" rx="3"/><rect x="600" y="318" width="20" height="14" rx="3"/><rect x="508" y="223" width="20" height="14" rx="3"/><rect x="692" y="223" width="20" height="14" rx="3"/></g>
<g fill="#2b3fb8">
<path d="M250 420V250l12-20 6-90 6 90 12 20v170z"/><path d="M238 420V300h60v120z"/>
<rect x="0" y="330" width="90" height="90"/><rect x="80" y="300" width="70" height="120"/><path d="M150 420V320l30-30 30 30v100z"/>
<rect x="300" y="320" width="80" height="100"/><path d="M380 420V290h40v-20h30v20h40v130z"/><rect x="490" y="340" width="60" height="80"/>
<rect x="700" y="320" width="100" height="100"/></g>
<g fill="#ffe9a8" opacity=".85"><rect x="20" y="350" width="8" height="10"/><rect x="45" y="350" width="8" height="10"/><rect x="95" y="320" width="8" height="10"/><rect x="120" y="345" width="8" height="10"/><rect x="320" y="340" width="8" height="10"/><rect x="350" y="365" width="8" height="10"/><rect x="400" y="310" width="8" height="10"/><rect x="460" y="330" width="8" height="10"/><rect x="720" y="345" width="8" height="10"/><rect x="760" y="370" width="8" height="10"/></g>
</svg>'''

BLOG = {b["slug"]: b for b in BLOGS}
NEWSDATA = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"news.json")))
for n in NEWSDATA: n["kind"]="news"
for n in NEWSDATA:
    n["img"] = n["slug"] if os.path.exists(os.path.join(OUT,"img",n["slug"]+".jpg")) else "r-"+n["ressort"]
NEWSDATA.sort(key=lambda n:(n["date"],n["time"]), reverse=True)
import datetime as _dt
_d=_dt.date.fromisoformat(NEWSDATA[0]["date"])
# Datum im Seitenkopf ohne JavaScript: Tag der neuesten Meldung
TODAY="%s, %d. %s %d"%(["Montag","Dienstag","Mittwoch","Donnerstag","Freitag","Samstag","Sonntag"][_d.weekday()],_d.day,["Jänner","Februar","März","April","Mai","Juni","Juli","August","September","Oktober","November","Dezember"][_d.month-1],_d.year)
DESKS = {
 "redaktion-wien": ("Redaktion Wien", "Stadt, Bezirke, Öffis, Chronik und Wetter."),
 "politik-wirtschaft": ("Ressort Politik & Wirtschaft", "Gemeinderat, Bund, Budget, Unternehmen und Geld im Alltag."),
 "bauen-wohnen": ("Ressort Bauen & Wohnen", "Photovoltaik, Sanierung, Heizung, Mieten und Immobilien."),
 "kultur-leben": ("Ressort Kultur & Leben", "Kultur, Events, Gastro, Freizeit und Sport."),
}
RDESK = {"wien":"redaktion-wien","chronik":"redaktion-wien","politik":"politik-wirtschaft","wirtschaft":"politik-wirtschaft","bauen-wohnen":"bauen-wohnen","kultur-freizeit":"kultur-leben","gastro":"kultur-leben","sport":"kultur-leben"}
def burl(b): return f"{'news' if b.get('kind')=='news' else 'blogs'}/{b['slug']}.html"
def bclean(b): return f"/{'news' if b.get('kind')=='news' else 'blogs'}/{b['slug']}"
def dfmt(d):
    y, m, t = d.split("-"); return f"{int(t)}.{int(m)}.{y}"

NEWS = [  # Beispiel-Meldungen
 ("Adventwochenende: Wiener Linien verstärken den Takt auf mehreren U-Bahn-Linien", "wien", "vor 12 Min."),
 ("Gemeinderat: Budget für 2027 steht diese Woche zur Abstimmung", "politik", "vor 38 Min."),
 ("Glätte am Morgen: Mehrere Auffahrunfälle auf der Südosttangente", "chronik", "vor 1 Std."),
 ("Weihnachtsgeschäft: Wiener Handel zieht eine erste Zwischenbilanz", "wirtschaft", "vor 2 Std."),
 ("Neue Begegnungszone im Bezirk: Anrainer diskutieren mit", "wien", "vor 3 Std."),
 ("Hallensaison: Wiener Amateurvereine starten in die Winterpause", "sport", "vor 4 Std."),
]

BEZIRKE = ["Innere Stadt","Leopoldstadt","Landstraße","Wieden","Margareten","Mariahilf","Neubau","Josefstadt","Alsergrund","Favoriten","Simmering","Meidling","Hietzing","Penzing","Rudolfsheim-Fünfhaus","Ottakring","Hernals","Währing","Döbling","Brigittenau","Floridsdorf","Donaustadt","Liesing"]

HOME_FAQ = [
 ("Was ist heutereport.at?", "heutereport.at ist ein unabhängiges Nachrichtenportal für Wien. Wir berichten über die Bezirke, Politik, Chronik, Wirtschaft, Bauen und Wohnen, Kultur, Gastro und Sport."),
 ("Kann ich einen Beitrag oder Hinweis einreichen?", "Ja. Schick uns Hinweise, Termine oder Gastbeiträge über die Kontaktseite. Die Redaktion prüft jede Einsendung vor der Veröffentlichung."),
 ("Kann ich auf heutereport.at werben?", "Ja, wir bieten Banner, gekennzeichnete Kooperationen und Newsletter-Platzierungen für Wiener Unternehmen an. Anfragen bitte über Kontakt."),
 ("Wie oft erscheinen neue Artikel?", "Täglich. Die Startseite wird laufend aktualisiert, Ratgeber erscheinen mehrmals pro Woche im Bereich Blogs."),
]

def all_sub_links():
    out = []
    for r, subs in SUBS.items():
        for s in subs: out.append((f"{r}/{s[0]}.html", s[1]))
    return out

def faq_html(faq):
    return '<div class="faq">' + "".join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faq) + '</div>'

def faq_schema(faq):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}

def crumbs_schema(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}

PUBLISHER = {"@type":"NewsMediaOrganization","name":"heutereport.at","url":SITE+"/","logo":{"@type":"ImageObject","url":SITE+"/logo.png"}}

def page(path, title, desc, body, clean, schemas=(), active=None):
    depth = path.count("/")
    P = "../" * depth
    nav = "".join(f'<a href="{P}{r}.html"{" aria-current=page" if active==r else ""}>{E(n)}</a>' for r,n,_,_ in RESSORTS)
    nav += f'<a href="{P}blogs.html"{" aria-current=page" if active=="blogs" else ""}>Blogs</a>'
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    ticker = " ".join(f'<a href="{P}{burl(n)}"><b>{E(RNAME[n["ressort"]])}</b> {E(n["title"])}</a>' for n in NEWSDATA[:8])
    kw = "".join(f'<a href="{P}{u}">{E(n)}</a>' for u,n in all_sub_links())
    kw += "".join(f'<a href="{P}{burl(b)}">{E(b["kw"].split(",")[0].strip().capitalize())}</a>' for b in BLOGS)
    res = "".join(f'<a href="{P}{r}.html">{E(n)}</a>' for r,n,_,_ in RESSORTS)
    doc = f'''<!DOCTYPE html>
<html lang="de-AT">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="Vorschau des Wiener Nachrichtenportals heutereport.at mit Top-Story, Eilmeldungs-Ticker, Ressorts, Meistgelesen und Ratgeber-Blogs. Weißes Zeitungslayout mit kräftigem Blau und Korallrot. Ähnlich einem lokalen Online-Newsportal oder Stadtmagazin.">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{clean}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="heutereport.at"><meta property="og:locale" content="de_AT">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{SITE}{clean}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,600;8..60,700;8..60,800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{P}assets/style.css">
{sch}
</head>
<body>
<div class="top"><div class="w"><span id="today">{TODAY}</span><span>Wien, Österreich</span><span class="sp"></span><a href="{P}index.html#newsletter">Newsletter</a><a href="{P}kontakt.html">Hinweis geben</a></div></div>
<header class="mast"><div class="w">
<a class="logo" href="{P}index.html" aria-label="heutereport.at Startseite"><span class="mk">hr</span><span><b>heute</b>report<i>.at</i></span></a>
<p class="claim">Nachrichten für Wien. Jeden Tag.</p>
</div>
<nav class="nav" aria-label="Ressorts"><div class="w scroll">{nav}</div></nav>
</header>
<div class="tick" role="region" aria-label="Aktuelle Meldungen"><div class="w"><span class="lbl">Aktuell</span><div class="run"><div class="rail">{ticker} {ticker}</div></div></div></div>
<main>
{body}
</main>
<footer class="foot"><div class="w">
<div class="fgrid">
<div><a class="logo inv" href="{P}index.html"><span class="mk">hr</span><span><b>heute</b>report<i>.at</i></span></a>
<p>Unabhängiges Nachrichtenportal für Wien: Bezirke, Politik, Chronik, Wirtschaft, Bauen &amp; Wohnen, Kultur, Gastro und Sport.</p>
<p class="addr">{ORG["name"]}<br>{ORG["street"]}, {ORG["zip"]} {ORG["city"]}</p></div>
<div><h3>Ressorts</h3><nav class="fl">{res}<a href="{P}blogs.html">Blogs &amp; Ratgeber</a></nav></div>
<div><h3>Service</h3><nav class="fl"><a href="{P}ueber-uns.html">Über uns</a><a href="{P}redaktion.html">Redaktion</a><a href="{P}news.html">Alle Nachrichten</a><a href="{P}kontakt.html">Kontakt &amp; Anfahrt</a><a href="{P}faq.html">FAQ</a><a href="{P}impressum.html">Impressum</a><a href="{P}datenschutz.html">Datenschutz</a><a href="{P}sitemap.xml">Sitemap</a></nav></div>
</div>
<div class="kw"><h3>Beliebte Themen</h3><nav>{kw}</nav></div>
<p class="copy">Alle Fotos auf heutereport.at sind als Symbolbilder gekennzeichnet und mit KI (ChatGPT) erstellt.<br>© 2026 heutereport.at · Medieninhaber: {ORG["name"]}, Wien</p>
</div></footer>
<script>{{const d=new Date(),el=document.getElementById('today');if(el)el.textContent=d.toLocaleDateString('de-AT',{{weekday:'long',day:'numeric',month:'long',year:'numeric'}});
for(const f of document.querySelectorAll('form[data-lead]'))f.addEventListener('submit',async e=>{{e.preventDefault();const m=f.querySelector('.msg'),b=f.querySelector('button'),d=Object.fromEntries(new FormData(f));d.consent=f.consent.checked;
if(!d.name||!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(d.email)||!d.consent){{m.textContent='Bitte Name, gültige E-Mail und Zustimmung angeben.';return}}
b.disabled=true;m.textContent='Wird gesendet …';try{{const r=await fetch('/api/lead',{{method:'POST',headers:{{'Content-Type':'application/json'}},body:JSON.stringify(d)}});const j=await r.json().catch(()=>({{}}));
if(r.ok&&j.ok){{f.reset();m.textContent='Danke! Deine Anfrage ist angekommen, wir melden uns in Kürze.'}}else m.textContent=j.error||'Senden fehlgeschlagen, bitte später erneut versuchen.'}}catch(x){{m.textContent='Senden fehlgeschlagen, bitte später erneut versuchen.'}}b.disabled=false}});
for(const f of document.querySelectorAll('form[data-nl]'))f.addEventListener('submit',e=>{{e.preventDefault();const m=f.querySelector('.msg');if(m)m.textContent='Danke! In der Live-Version kommt jetzt die Bestätigungs-Mail.';f.reset()}})}}</script>
</body></html>'''
    fp = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w").write(doc)

def card(b, P, size=""):
    return f'''<article class="card {size}"><a href="{P}{burl(b)}">{photo(b.get("img",b["slug"]),P,b["title"])}<span class="chip" style="--c:{RCOL[b["ressort"]]}">{E(RNAME[b["ressort"]])}</span><h3>{E(b["title"])}</h3><p>{E(b["lead"])}</p><time datetime="{b["date"]}">{dfmt(b["date"])}{(", "+b["time"]+" Uhr") if b.get("time") else ""}</time></a></article>'''

LEAD_RES = {"bauen-wohnen","wirtschaft"}
def lead_form(topic, page, P):
    t = E(topic)
    return f'''<section class="lead-box" id="anfrage"><h2>Kostenloses Angebot zu {t} anfragen</h2>
<p>Unverbindlich und kostenlos: Wir leiten deine Anfrage an geprüfte Fachbetriebe aus Wien und Umgebung weiter. Du bekommst in der Regel innerhalb von 48 Stunden eine Rückmeldung.</p>
<form class="lf" data-lead novalidate><input type="hidden" name="topic" value="{t}"><input type="hidden" name="page" value="{E(page)}">
<div class="lfg"><div><label for="lf-n">Name *</label><input id="lf-n" name="name" autocomplete="name" required></div>
<div><label for="lf-e">E-Mail *</label><input id="lf-e" name="email" type="email" autocomplete="email" required></div>
<div><label for="lf-t">Telefon</label><input id="lf-t" name="phone" type="tel" autocomplete="tel"></div>
<div><label for="lf-p">PLZ</label><input id="lf-p" name="plz" inputmode="numeric" maxlength="5" autocomplete="postal-code"></div></div>
<label for="lf-m">Dein Vorhaben</label><textarea id="lf-m" name="message" rows="4" placeholder="z. B. Einfamilienhaus in 1220 Wien, Dachfläche ca. 40 m², Umsetzung im Frühjahr"></textarea>
<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="cb"><input type="checkbox" name="consent" required> Ich stimme zu, dass meine Angaben zur Bearbeitung der Anfrage gespeichert und an passende Fachbetriebe weitergegeben werden. Details in der <a href="{P}datenschutz.html">Datenschutzerklärung</a>. *</label>
<button>Anfrage senden</button><p class="msg" aria-live="polite"></p></form></section>'''

def crumb_html(items, P):
    return '<nav class="crumb" aria-label="Brotkrumen">' + " / ".join(f'<a href="{P}{u}">{E(n)}</a>' for n,u in items) + '</nav>'

# ---------- Startseite
def home():
    P = ""
    top = next((n for n in NEWSDATA if n.get("top")), NEWSDATA[0])
    rest = [n for n in NEWSDATA if n is not top]
    side = (rest + [BLOG[s] for s in ["photovoltaik-wien-kosten","wohnung-mieten-wien-tipps","brunch-wien-tipps"]])[:3]
    most = [BLOG[s] for s in ["photovoltaik-wien-kosten","christkindlmarkt-wien-2026","dachgeschossausbau-wien-kosten","partyraum-mieten-wien","heizung-tauschen-wien"]]
    news = "".join(f'<li><span class="t">{dfmt(n["date"])[:-4]} {n["time"]}</span><a href="{burl(n)}"><span class="chip" style="--c:{RCOL[n["ressort"]]}">{E(RNAME[n["ressort"]])}</span> {E(n["title"])}</a></li>' for n in NEWSDATA[:8])
    mostl = "".join(f'<li><a href="{burl(b)}">{E(b["title"])}</a></li>' for b in most)
    bau = "".join(card(b,P) for b in [b for b in BLOGS if b["ressort"]=="bauen-wohnen"][:4])
    frei = "".join(card(b,P) for b in BLOGS if b["ressort"] in ("kultur-freizeit","gastro","wien","wirtschaft"))
    bez = "".join(f'<a href="wien/bezirke.html#b{i+1}">{i+1}. {E(n)}</a>' for i,n in enumerate(BEZIRKE))
    subs = "".join(f'<a href="{u}">{E(n)}</a>' for u,n in all_sub_links())
    body = f'''
<section class="hero"><div class="w hgrid">
<article class="lead"><a href="{burl(top)}">{photo(top["img"],"",top["title"],"ph hero",True)}<div class="ltxt"><span class="chip" style="--c:{RCOL[top["ressort"]]}">Top-Story · {E(RNAME[top["ressort"]])}</span><h1>{E(top["title"])}</h1><p>{E(top["lead"])}</p></div></a></article>
<div class="side">{"".join(f'<article class="mini"><a href="{burl(b)}">{photo(b.get("img",b["slug"]),"",b["title"],"ph sm")}<div><span class="chip" style="--c:{RCOL[b["ressort"]]}">{E(RNAME[b["ressort"]])}</span><h2>{E(b["title"])}</h2></div></a></article>' for b in side)}</div>
</div></section>
<section class="w two">
<div><h2 class="sec">Neueste Meldungen</h2><ul class="news">{news}</ul><p class="note"><a href="news.html">Alle Nachrichten</a> · Erstellt mit KI-Unterstützung auf Basis verlinkter Quellen.</p></div>
<aside class="most"><h2 class="sec">Meistgelesen</h2><ol>{mostl}</ol></aside>
</section>
<section class="w"><h2 class="sec"><a href="bauen-wohnen.html">Bauen &amp; Wohnen</a></h2><div class="grid">{bau}</div></section>
<section class="band"><div class="w"><h2 class="sec">Wien erleben</h2><div class="grid">{frei}</div></div></section>
<section class="w"><h2 class="sec"><a href="wien/bezirke.html">Nachrichten aus deinem Bezirk</a></h2><nav class="pills">{bez}</nav></section>
<section class="w"><h2 class="sec">Gesucht auf heutereport.at</h2><nav class="pills alt">{subs}</nav></section>
<section class="nl" id="newsletter"><div class="w nlg"><div><h2>Der Wien-Report am Morgen</h2><p>Die wichtigsten Nachrichten aus Wien, jeden Werktag um 7 Uhr in deinem Postfach. Kostenlos und jederzeit abbestellbar.</p></div>
<form data-nl><label for="nlmail">E-Mail-Adresse</label><div class="row"><input id="nlmail" type="email" required placeholder="name@beispiel.at"><button>Anmelden</button></div><p class="msg" aria-live="polite"></p></form></div></section>
<section class="w narrow"><h2 class="sec">Häufige Fragen</h2>{faq_html(HOME_FAQ)}</section>
'''
    sch = [
      {"@context":"https://schema.org","@type":"NewsMediaOrganization","name":"heutereport.at","url":SITE+"/","logo":SITE+"/logo.png",
       "address":{"@type":"PostalAddress","streetAddress":ORG["street"],"postalCode":ORG["zip"],"addressLocality":"Wien","addressCountry":"AT"},
       "publishingPrinciples":SITE+"/ueber-uns","areaServed":"Wien"},
      {"@context":"https://schema.org","@type":"WebSite","name":"heutereport.at","url":SITE+"/","inLanguage":"de-AT"},
      faq_schema(HOME_FAQ)]
    page("index.html","heutereport.at – Nachrichten aus Wien, heute","Aktuelle Nachrichten aus Wien: Bezirke, Politik, Chronik, Wirtschaft, Bauen & Wohnen, Kultur, Gastro und Sport. Täglich neu auf heutereport.at.", body, "/", sch)

# ---------- Ressorts
def ressorts():
    for r,n,c,d in RESSORTS:
        P=""
        arts = [b for b in BLOGS if b["ressort"]==r]
        news = [x for x in NEWSDATA if x["ressort"]==r]
        subs = SUBS.get(r, [])
        subnav = "".join(f'<a href="{r}/{s[0]}.html">{E(s[1])}</a>' for s in subs)
        cards = "".join(card(b,P) for b in arts) or ""
        nl = "".join(card(x,P) for x in news)
        more = "".join(card(b,P) for b in [b for b in BLOGS if b["ressort"]!=r][:3])
        body = f'''<section class="rhead img" style="--c:{c};--bgi:url(img/r-{r}.jpg)"><div class="w">{crumb_html([("Startseite","index.html"),(n,f"{r}.html")],P)}<h1>{E(n)}</h1><p>{E(d)}</p>{f'<nav class="pills inv">{subnav}</nav>' if subnav else ""}</div></section>
<section class="w">{f'<h2 class="sec">Aktuelle Nachrichten</h2><div class="grid">{nl}</div>' if nl else ""}
{f'<h2 class="sec">Artikel &amp; Ratgeber</h2><div class="grid">{cards}</div>' if cards else ""}
<h2 class="sec">Auch interessant</h2><div class="grid">{more}</div></section>'''
        page(f"{r}.html", f"{n} – Nachrichten Wien | heutereport.at", d, body, f"/{r}",
             [crumbs_schema([("Startseite","/"),(n,f"/{r}")]),{"@context":"https://schema.org","@type":"CollectionPage","name":n,"description":d,"url":f"{SITE}/{r}"}], active=r)

# ---------- Unterseiten
def subs():
    for r, lst in SUBS.items():
        for slug,h1,intro,faq,bl in lst:
            path=f"{r}/{slug}.html"; P="../"
            rel = [BLOG[s] for s in bl] or [b for b in BLOGS if b["ressort"]==r][:3] or BLOGS[:3]
            sib = "".join(f'<a href="{P}{r}/{s[0]}.html"{" aria-current=page" if s[0]==slug else ""}>{E(s[1])}</a>' for s in lst)
            extra = ""
            if slug=="bezirke":
                extra = '<ol class="bez">' + "".join(f'<li id="b{i+1}"><b>{i+1}.</b> {E(b)} <span>{1000+(i+1)*10} Wien</span></li>' for i,b in enumerate(BEZIRKE)) + '</ol>'
            body = f'''<section class="rhead img" style="--c:{RCOL[r]};--bgi:url(../img/r-{r}.jpg)"><div class="w">{crumb_html([("Startseite","index.html"),(RNAME[r],f"{r}.html"),(h1,path)],P)}<h1>{E(h1)}</h1><p>{E(intro)}</p><nav class="pills inv">{sib}</nav></div></section>
<section class="w">{extra}<h2 class="sec">Artikel zu {E(h1)}</h2><div class="grid">{"".join(card(b,P) for b in rel)}</div></section>
<section class="w narrow">{lead_form(h1, f"/{r}/{slug}", P)}</section>
<section class="w narrow"><h2 class="sec">{E(h1)}: häufige Fragen</h2>{faq_html(faq)}</section>'''
            page(path, f"{h1}: News, Tipps & Kosten 2026 | heutereport.at", intro, body, f"/{r}/{slug}",
                 [crumbs_schema([("Startseite","/"),(RNAME[r],f"/{r}"),(h1,f"/{r}/{slug}")]), faq_schema(faq)], active=r)

# ---------- Blogs
def blogs():
    P=""
    body = f'''<section class="rhead" style="--c:#111"><div class="w">{crumb_html([("Startseite","index.html"),("Blogs","blogs.html")],P)}<h1>Blogs &amp; Ratgeber</h1><p>Ausführliche Ratgeber zu Bauen, Wohnen, Freizeit und Alltag in Wien. Recherchiert, verständlich und laufend aktualisiert.</p></div></section>
<section class="w"><div class="grid">{"".join(card(b,P) for b in BLOGS)}</div></section>'''
    page("blogs.html","Blogs & Ratgeber für Wien | heutereport.at","Ratgeber für Wien: Photovoltaik Kosten, Dachausbau, Zubau, Heizung tauschen, Wohnung mieten, Brunch, Partyraum und Christkindlmärkte.", body, "/blogs",
         [crumbs_schema([("Startseite","/"),("Blogs","/blogs")]),{"@context":"https://schema.org","@type":"Blog","name":"heutereport.at Blogs","url":SITE+"/blogs","blogPost":[{"@type":"BlogPosting","headline":b["title"],"url":SITE+bclean(b),"datePublished":b["date"]} for b in BLOGS]}], active="blogs")
    for b in BLOGS:
        P="../"; r=b["ressort"]
        toc = "".join(f'<a href="#s{i}">{E(h)}</a>' for i,(h,_) in enumerate(b["body"]))
        secs = "".join(f'<h2 id="s{i}">{E(h)}</h2><p>{E(t)}</p>' for i,(h,t) in enumerate(b["body"]))
        rel = [x for x in BLOGS if x["slug"]!=b["slug"] and x["ressort"]==r][:2] + [x for x in BLOGS if x["ressort"]!=r][:3]
        rel = rel[:3]
        subl = "".join(f'<a href="{P}{r}/{s[0]}.html">{E(s[1])}</a>' for s in SUBS.get(r,[]))
        body = f'''<article class="post">
<header class="phead" style="--c:{RCOL[r]}"><div class="w narrow">{crumb_html([("Startseite","index.html"),("Blogs","blogs.html"),(RNAME[r],f"{r}.html")],P)}
<span class="chip inv">{E(RNAME[r])}</span><h1>{E(b["title"])}</h1><p class="lede">{E(b["lead"])}</p>
<p class="by">Von <a href="{P}redaktion.html#{RDESK[r]}">{E(DESKS[RDESK[r]][0])}</a> · KI-unterstützt · <time datetime="{b["date"]}">{dfmt(b["date"])}</time> · Lesezeit {max(3,len(" ".join(t for _,t in b["body"]).split())//200+1)} Min.</p></div></header>
<div class="w narrow pbody"><figure class="ph wide"><img src="{P}img/{b["slug"]}.jpg" alt="{E(b["title"])}" width="1200" height="800" decoding="async"><figcaption>Symbolbild, KI-generiert (erstellt mit ChatGPT). Das Foto zeigt keine reale Situation.</figcaption></figure>
<nav class="toc" aria-label="Inhalt"><b>Inhalt</b>{toc}</nav>
{secs}
<p class="hint">Alle Preise sind Richtwerte zur Orientierung (Stand {dfmt(b["date"])}). Für dein Projekt immer aktuelle Angebote und Förderbedingungen einholen.</p>
{lead_form(b.get("lead_topic") or b["title"].split(":")[0], bclean(b), P) if (b.get("lead_topic") or r in LEAD_RES) else ""}
<h2>Häufige Fragen</h2>{faq_html(b["faq"])}
{f'<h2>Mehr zum Thema</h2><nav class="pills alt">{subl}</nav>' if subl else ""}
</div>
<section class="w"><h2 class="sec">Weiterlesen</h2><div class="grid">{"".join(card(x,P) for x in rel)}</div></section>
</article>'''
        sch = [{"@context":"https://schema.org","@type":"NewsArticle","headline":b["title"],"description":b["lead"],"datePublished":b["date"]+"T08:00:00+01:00","dateModified":b["date"]+"T08:00:00+01:00",
                "author":{"@type":"Organization","name":DESKS[RDESK[r]][0],"url":SITE+"/redaktion"},"publisher":PUBLISHER,"mainEntityOfPage":SITE+bclean(b),
                "articleSection":RNAME[r],"keywords":b["kw"],"inLanguage":"de-AT","image":[SITE+f"/img/{b['slug']}.jpg"]},
               crumbs_schema([("Startseite","/"),("Blogs","/blogs"),(b["title"],bclean(b))]), faq_schema(b["faq"])]
        page(burl(b), b["title"]+" | heutereport.at", b["lead"], body, bclean(b), sch, active="blogs")

# ---------- Statische Seiten
def static():
    P=""
    allfaq = HOME_FAQ + [f for lst in SUBS.values() for s in lst for f in s[3]]
    body = f'''<section class="rhead" style="--c:#111"><div class="w">{crumb_html([("Startseite","index.html"),("FAQ","faq.html")],P)}<h1>Häufige Fragen</h1><p>Antworten zu heutereport.at und zu den meistgesuchten Wien-Themen.</p></div></section><section class="w narrow">{faq_html(allfaq)}</section>'''
    page("faq.html","FAQ – häufige Fragen | heutereport.at","Antworten auf häufige Fragen zu heutereport.at, Wohnen, Bauen, Öffis und Freizeit in Wien.", body, "/faq", [faq_schema(allfaq)])

    mapblock = f'''<div class="map"><iframe title="Karte: {ORG["street"]}, {ORG["zip"]} Wien" src="https://www.google.com/maps?q={MAPQ}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
<div class="mapfb"><b>{ORG["name"]}</b><br>{ORG["street"]}<br>{ORG["zip"]} {ORG["city"]}<br><a href="https://www.google.com/maps/dir/?api=1&amp;destination={MAPQ}">Route in Google Maps planen</a></div></div>'''
    body = f'''<section class="rhead" style="--c:#1f3cff"><div class="w">{crumb_html([("Startseite","index.html"),("Kontakt","kontakt.html")],P)}<h1>Kontakt &amp; Anfahrt</h1><p>Hinweis, Termin, Gastbeitrag oder Werbeanfrage? Schreib der Redaktion.</p></div></section>
<section class="w two"><div><form data-nl class="cform"><label for="cn">Name</label><input id="cn" required><label for="cm">E-Mail</label><input id="cm" type="email" required><label for="ct">Anliegen</label><select id="ct"><option>Hinweis an die Redaktion</option><option>Termin / Veranstaltung</option><option>Gastbeitrag einreichen</option><option>Werbung &amp; Kooperation</option></select><label for="cx">Nachricht</label><textarea id="cx" rows="6" required></textarea><button>Absenden</button><p class="msg" aria-live="polite"></p></form></div>
<div>{mapblock}<p class="note">Redaktionsadresse laut Impressum. Öffentlich erreichbar mit U3 Ottakring und Linie 46.</p></div></section>'''
    page("kontakt.html","Kontakt & Anfahrt | heutereport.at","Kontakt zur Redaktion von heutereport.at in Wien-Ottakring: Hinweise, Termine, Gastbeiträge und Werbung.", body, "/kontakt",
         [{"@context":"https://schema.org","@type":"ContactPage","name":"Kontakt heutereport.at","url":SITE+"/kontakt"}])

    body = f'''<section class="rhead" style="--c:#111"><div class="w">{crumb_html([("Startseite","index.html"),("Impressum","impressum.html")],P)}<h1>Impressum</h1><p>Angaben gemäß § 5 ECG, § 25 MedienG und § 14 UGB.</p></div></section>
<section class="w narrow legal">
<h2>Medieninhaber und Herausgeber</h2><p><b>{ORG["name"]}</b><br>Inhaber: {ORG["owner"]}<br>{ORG["street"]}<br>{ORG["zip"]} {ORG["city"]}, Österreich</p>
<h2>Unternehmensdaten</h2><p>Rechtsform: eingetragenes Einzelunternehmen<br>Firmenbuchnummer: {ORG["fn"]}<br>Firmenbuchgericht: Handelsgericht Wien<br>UID-Nummer: <mark>wird ergänzt</mark><br>Mitglied der Wirtschaftskammer Wien</p>
<h2>Kontakt</h2><p>E-Mail: <mark>wird ergänzt</mark><br>Telefon: <mark>wird ergänzt</mark></p>
<h2>Blattlinie (§ 25 Abs. 4 MedienG)</h2><p>heutereport.at ist ein unabhängiges Online-Nachrichtenportal mit Schwerpunkt Wien. Es informiert über lokale Politik, Chronik, Wirtschaft, Bauen und Wohnen, Kultur, Gastronomie und Sport. Bezahlte Inhalte werden als „Anzeige“ oder „Werbung“ gekennzeichnet.</p>
<h2>Haftung für Inhalte und Links</h2><p>Die Inhalte wurden mit größter Sorgfalt erstellt. Für Richtigkeit, Vollständigkeit und Aktualität wird keine Gewähr übernommen. Für Inhalte verlinkter externer Seiten sind ausschließlich deren Betreiber verantwortlich.</p>
<h2>Online-Streitbeilegung</h2><p>Verbraucher können Beschwerden an die Online-Streitbeilegungsplattform der EU richten: <a href="https://ec.europa.eu/consumers/odr">ec.europa.eu/consumers/odr</a>.</p>
</section>'''
    page("impressum.html","Impressum | heutereport.at","Impressum und Offenlegung von heutereport.at, Medieninhaber Digital Denker e.U., Wien.", body, "/impressum")

    body = f'''<section class="rhead" style="--c:#111"><div class="w">{crumb_html([("Startseite","index.html"),("Datenschutz","datenschutz.html")],P)}<h1>Datenschutzerklärung</h1><p>Wie heutereport.at mit deinen Daten umgeht.</p></div></section>
<section class="w narrow legal"><h2>Verantwortlicher</h2><p>{ORG["name"]}, {ORG["street"]}, {ORG["zip"]} Wien.</p>
<h2>Zugriffsdaten</h2><p>Beim Aufruf der Website verarbeitet der Webserver technisch notwendige Daten (IP-Adresse, Zeitpunkt, aufgerufene Seite) zur Bereitstellung und Sicherheit (Art. 6 Abs. 1 lit. f DSGVO).</p>
<h2>Kontaktformular und Newsletter</h2><p>Angaben aus dem Kontaktformular verwenden wir nur zur Bearbeitung der Anfrage. Für den Newsletter speichern wir deine E-Mail-Adresse nach Bestätigung (Double-Opt-in), Abmeldung jederzeit möglich.</p>
<h2>Angebotsanfragen</h2><p>Wenn du über ein Anfrageformular ein Angebot anforderst, verarbeiten wir Name, E-Mail, Telefon, PLZ und Nachricht auf Grundlage deiner Einwilligung (Art. 6 Abs. 1 lit. a DSGVO), um die Anfrage zu bearbeiten und an passende Fachbetriebe weiterzugeben. Der Versand erfolgt über den E-Mail-Dienst FormSubmit. Die Einwilligung kannst du jederzeit widerrufen.</p>
<h2>Google Maps</h2><p>Auf der Kontaktseite ist eine Karte von Google Maps eingebunden. Dabei können Daten an Google übertragen werden. Details in der Datenschutzerklärung von Google.</p>
<h2>Deine Rechte</h2><p>Auskunft, Berichtigung, Löschung, Einschränkung, Datenübertragbarkeit und Widerspruch. Beschwerden an die Österreichische Datenschutzbehörde.</p>
<p class="note">Vorlage: vor Livegang an eingesetzte Dienste (Hosting, Analyse, Werbung) anpassen.</p></section>'''
    page("datenschutz.html","Datenschutz | heutereport.at","Datenschutzerklärung von heutereport.at.", body, "/datenschutz")

    body = f'''<section class="rhead" style="--c:#1f3cff"><div class="w">{crumb_html([("Startseite","index.html"),("Über uns","ueber-uns.html")],P)}<h1>Über heutereport.at</h1><p>Nachrichten für Wien. Jeden Tag.</p></div></section>
<section class="w narrow legal"><p>heutereport.at berichtet über das, was Wienerinnen und Wiener im Alltag betrifft: was in den Bezirken passiert, was der Gemeinderat beschließt, was Wohnen und Bauen kostet und wohin es am Wochenende geht.</p>
<h2>Unsere Grundsätze</h2><p>Wir trennen Nachricht und Meinung, kennzeichnen Werbung klar und korrigieren Fehler transparent. Ratgeber werden regelmäßig überprüft und mit Stand-Datum versehen.</p>
<h2>Mitmachen</h2><p>Hinweise, Fotos und Gastbeiträge nehmen wir gerne über die <a href="kontakt.html">Kontaktseite</a> entgegen.</p></section>'''
    page("ueber-uns.html","Über uns | heutereport.at","Über heutereport.at: unabhängiges Nachrichtenportal für Wien.", body, "/ueber-uns")

def newspages():
    P=""
    body = f'''<section class="rhead img" style="--c:#1f3cff;--bgi:url(img/r-wien.jpg)"><div class="w">{crumb_html([("Startseite","index.html"),("Nachrichten","news.html")],P)}<h1>Alle Nachrichten</h1><p>Täglich neue Meldungen aus Wien, recherchiert aus verlinkten Quellen und mit KI-Unterstützung geschrieben.</p></div></section>
<section class="w"><div class="grid">{"".join(card(n,P) for n in NEWSDATA)}</div></section>'''
    page("news.html","Nachrichten aus Wien | heutereport.at","Alle aktuellen Nachrichten aus Wien auf heutereport.at.", body, "/news", [crumbs_schema([("Startseite","/"),("Nachrichten","/news")])])
    for n in NEWSDATA:
        P="../"; r=n["ressort"]; d=DESKS[n["desk"]]
        secs = "".join((f'<h2>{E(h)}</h2>' if h else "")+f'<p>{E(t)}</p>' for h,t in n["body"])
        src = "".join(f'<li><a href="{E(u)}" rel="noopener">{E(t)}</a></li>' for t,u in n["sources"])
        rel = [x for x in NEWSDATA if x is not n][:3]
        body = f'''<article class="post">
<header class="phead" style="--c:{RCOL[r]}"><div class="w narrow">{crumb_html([("Startseite","index.html"),("Nachrichten","news.html"),(RNAME[r],f"{r}.html")],P)}
<span class="chip inv">{E(RNAME[r])}</span><h1>{E(n["title"])}</h1><p class="lede">{E(n["lead"])}</p>
<p class="by">Von <a href="{P}redaktion.html#{n["desk"]}">{E(d[0])}</a> · <time datetime="{n["date"]}T{n["time"]}">{dfmt(n["date"])}, {n["time"]} Uhr</time></p></div></header>
<div class="w narrow pbody"><figure class="ph wide"><img src="{P}img/{n["img"]}.jpg" alt="{E(n["title"])}" width="1200" height="800" decoding="async"><figcaption>Symbolbild, KI-generiert (erstellt mit ChatGPT). Das Foto zeigt keine reale Situation.</figcaption></figure>
{secs}
{lead_form(n.get("lead_topic") or RNAME[r], bclean(n), P) if (n.get("lead_topic") or r in LEAD_RES) else ""}
<div class="hint"><b>Quellen</b><ul>{src}</ul>Dieser Artikel wurde mit KI-Unterstützung auf Basis der genannten Quellen erstellt.</div>
</div>
<section class="w"><h2 class="sec">Weitere Nachrichten</h2><div class="grid">{"".join(card(x,P) for x in rel)}</div></section>
</article>'''
        sch=[{"@context":"https://schema.org","@type":"NewsArticle","headline":n["title"],"description":n["lead"],"datePublished":f'{n["date"]}T{n["time"]}:00+01:00',"dateModified":f'{n["date"]}T{n["time"]}:00+01:00',
              "author":{"@type":"Organization","name":d[0],"url":SITE+"/redaktion"},"publisher":PUBLISHER,"mainEntityOfPage":SITE+bclean(n),"articleSection":RNAME[r],"inLanguage":"de-AT","image":[SITE+f"/img/{n['img']}.jpg"],"isBasedOn":[u for _,u in n["sources"]]},
             crumbs_schema([("Startseite","/"),("Nachrichten","/news"),(n["title"],bclean(n))])]
        page(burl(n), n["title"]+" | heutereport.at", n["lead"], body, bclean(n), sch, active=r)
    P=""
    desks = "".join(f'<section id="{k}" class="desk"><h2>{E(v[0])}</h2><p>{E(v[1])}</p><p class="note">{sum(1 for n in NEWSDATA if n["desk"]==k)} Nachrichten</p></section>' for k,v in DESKS.items())
    body = f'''<section class="rhead" style="--c:#111"><div class="w">{crumb_html([("Startseite","index.html"),("Redaktion","redaktion.html")],P)}<h1>Redaktion</h1><p>So entstehen die Inhalte auf heutereport.at.</p></div></section>
<section class="w narrow legal"><p>heutereport.at arbeitet mit vier Ressorts. Nachrichten werden aus öffentlich zugänglichen Quellen wie Presseaussendungen der Stadt Wien und Wiener Medien recherchiert, mit Unterstützung von künstlicher Intelligenz geschrieben und mit den Quellen verlinkt. Alle Fotos sind KI-generierte Symbolbilder und als solche gekennzeichnet.</p>
{desks}
<h2>Verantwortlich</h2><p>Medieninhaber und Herausgeber: {ORG["name"]}, {ORG["street"]}, {ORG["zip"]} Wien. Hinweise und Korrekturen bitte über die <a href="kontakt.html">Kontaktseite</a>.</p></section>'''
    page("redaktion.html","Redaktion | heutereport.at","Die Ressorts von heutereport.at und wie Nachrichten entstehen.", body, "/redaktion")

def seo_files():
    urls = [("/","1.0","hourly"),("/blogs","0.9","daily")] + [(f"/{r[0]}","0.8","hourly") for r in RESSORTS]
    urls += [(f"/{r}/{s[0]}","0.7","weekly") for r,l in SUBS.items() for s in l]
    urls += [(bclean(b),"0.7","monthly") for b in BLOGS]
    urls += [("/news","0.9","hourly"),("/redaktion","0.4","monthly")] + [(bclean(n),"0.8","daily") for n in NEWSDATA]
    urls += [(u,"0.3","yearly") for u in ["/faq","/kontakt","/ueber-uns","/impressum","/datenschutz"]]
    lm = {bclean(b): b["date"] for b in BLOGS+NEWSDATA}
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'  <url><loc>{SITE}{u}</loc><lastmod>{lm.get(u,TODAY)}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>\n' for u,p,c in urls) + '</urlset>\n'
    open(os.path.join(OUT,"sitemap.xml"),"w").write(xml)
    news = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n' + "".join(
        f'  <url><loc>{SITE}{bclean(b)}</loc><news:news><news:publication><news:name>heutereport.at</news:name><news:language>de</news:language></news:publication><news:publication_date>{b["date"]}{("T"+b["time"]+":00+01:00") if b.get("time") else ""}</news:publication_date><news:title>{E(b["title"])}</news:title></news:news></url>\n' for b in NEWSDATA+BLOGS) + '</urlset>\n'
    open(os.path.join(OUT,"news-sitemap.xml"),"w").write(news)
    open(os.path.join(OUT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\nSitemap: {SITE}/news-sitemap.xml\n")
    open(os.path.join(OUT,".htaccess"),"w").write("""RewriteEngine On
# https + ohne www
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://heutereport.at%{REQUEST_URI} [L,R=301]
# /index.html -> /
RewriteRule ^index\\.html$ / [L,R=301]
# .html in URLs entfernen
RewriteCond %{THE_REQUEST} \\s/+(.+?)\\.html[\\s?] [NC]
RewriteRule ^ /%1 [L,R=301]
RewriteCond %{REQUEST_FILENAME} !-d
RewriteCond %{REQUEST_FILENAME}.html -f
RewriteRule ^(.+?)/?$ $1.html [L]
""")

home(); ressorts(); subs(); blogs(); newspages(); static(); seo_files()
import shutil; os.makedirs(os.path.join(OUT,"assets"),exist_ok=True); shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),"style.css"),os.path.join(OUT,"assets","style.css"))
