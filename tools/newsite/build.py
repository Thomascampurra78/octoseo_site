#!/usr/bin/env python3
"""Genera il sito statico Octoseo in site/newsite/.

Uso:  python3 tools/newsite/build.py
Header, footer e menu sono definiti una sola volta qui e applicati a tutte le pagine.
Gli articoli Insights stanno in articles.py.
"""
import glob
import re
import hashlib
import json
import os
import shutil
import sys
from datetime import date
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from articles import ARTICLES  # noqa: E402

OUT = os.path.normpath(os.path.join(HERE, "..", "..", "site", "newsite"))
# Indirizzo pubblico del sito: usato per canonical, sitemap, robots e dati strutturati.
# Il sito è online su https://octoseo.it/ (dal 16/12/2026). Gli URL sono senza ".html" (vedi .htaccess).
BASE_URL = os.environ.get("OCTOSEO_BASE_URL", "https://octoseo.it/")
INDEXABLE = os.environ.get("OCTOSEO_INDEXABLE", "1") == "1"
EMAIL = "info@octoseo.it"
SITEMAP = []  # pagine scritte da includere nella sitemap
WHATSAPP = "+39 366 3216046"
# Autore degli articoli Insights
AUTHOR = {"name": "Thomas Campurra", "initials": "TC",
          "bio": "Responsabile di Octoseo. Si occupa di SEO, GEO e siti web per hotel, resort e strutture ricettive."}
ASSET = {}  # nome sorgente -> nome con hash (evita la cache di SiteGround)


def fingerprint(rel):
    """Copia assets/<rel> in un file con hash nel nome e restituisce il nuovo percorso."""
    src = os.path.join(OUT, "assets", rel)
    base, ext = os.path.splitext(src)
    for old in glob.glob(f"{base}.*{ext}"):
        os.remove(old)
    h = hashlib.md5(open(src, "rb").read()).hexdigest()[:8]
    shutil.copyfile(src, f"{base}.{h}{ext}")
    d, b = os.path.split(rel)
    return f"{d}/{os.path.splitext(b)[0]}.{h}{ext}"
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio",
        "agosto", "settembre", "ottobre", "novembre", "dicembre"]


def it_date(iso):
    d = date.fromisoformat(iso)
    return f"{d.day} {MESI[d.month - 1]} {d.year}"


def read_time(html):
    words = len(html.replace("<", " <").split())
    return max(2, round(words / 200))


# ---------------------------------------------------------------- logo
# Logo vettoriale con lente arancione: versione scura per sfondi chiari, "-chiaro" per sfondi scuri.
# Per cambiarlo usare nomi file nuovi (cache SiteGround).
LOGO = "assets/img/logo-octoseo-arancio.svg"
LOGO_CHIARO = "assets/img/logo-octoseo-arancio-chiaro.svg"


def logo(root, footer=False):
    def im(src, cls, extra=""):
        return f'<img class="{cls}" src="{root}{src}" alt="" width="1332" height="234"{extra}>'
    # Nell'header la versione chiara serve solo a menu mobile aperto (sfondo scuro)
    imgs = (im(LOGO_CHIARO, "logo-img", ' loading="lazy"') if footer
            else im(LOGO, "logo-img logo-scuro") + im(LOGO_CHIARO, "logo-img logo-chiaro", ' loading="lazy"'))
    return f'<a class="logo" href="{root}index.html" aria-label="Octoseo, torna alla home">{imgs}</a>'


# ---------------------------------------------------------------- immagini provvisorie
PLACEHOLDERS = {
    # nome: (colore1, colore2, etichetta)
    "chi-siamo": ("#2b4a55", "#e7c9a8", "Chi siamo"),
}


def placeholder_svg(name, c1, c2, label):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<radialGradient id="r" cx=".75" cy=".3" r=".6"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
<radialGradient id="s" cx=".2" cy=".85" r=".55"><stop offset="0" stop-color="{c1}" stop-opacity=".8"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="1600" height="1000" fill="url(#g)"/>
<rect width="1600" height="1000" fill="url(#r)"/>
<rect width="1600" height="1000" fill="url(#s)"/>
<g fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="2">
<path d="M0 720 C 400 640 800 800 1600 660"/><path d="M0 780 C 500 700 900 860 1600 730"/><path d="M0 840 C 450 770 1000 900 1600 800"/>
<path d="M1166 210h168l118 118v168l-118 118h-168l-118-118V328Z" stroke-opacity=".18"/>
</g>
<text x="60" y="940" fill="#fff" fill-opacity=".55" font-family="Arial,sans-serif" font-size="22" letter-spacing="5">FOTO PROVVISORIA · {label.upper()}</text>
</svg>
'''


# ---------------------------------------------------------------- icone servizi
ICONS = {
    "seo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>',
    "geo": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8Z"/><path d="M18 15l.8 2.2L21 18l-2.2.8L18 21l-.8-2.2L15 18l2.2-.8Z"/></svg>',
    "audit": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/></svg>',
    "fix": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0-5.4 5.2L3 17.8V21h3.2l6.3-6.3a4 4 0 0 0 5.2-5.4l-2.6 2.6-2.4-.6-.6-2.4Z"/></svg>',
    "tech": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m8 7-5 5 5 5M16 7l5 5-5 5M14 4l-4 16"/></svg>',
    "web": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M7 6.5h.01M10 6.5h.01"/></svg>',
    "shop": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M5 8h14l-1.2 11.2a1 1 0 0 1-1 .8H7.2a1 1 0 0 1-1-.8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    "app": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
    "help": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
}

# Pagine servizio (menu Servizi): (nome file senza .html, titolo)
SERVIZI = [
    ("consulenza-seo-geo", "Consulenza SEO/GEO"),
    ("analisi-tecnica-seo-geo", "Analisi tecnica SEO/GEO"),
    ("risoluzione-problemi-visibilita", "Risoluzione problemi di visibilità"),
    ("sviluppo-siti-web", "Sviluppo e realizzazione siti web"),
    ("web-reputation-hotel", "Web reputation per hotel"),
]

# ---------------------------------------------------------------- layout
def nav(root, current):
    def cur(name):
        return ' aria-current="page"' if current == name else ""
    sub = "".join(f'<li><a href="{root}{slug}.html"{cur(slug)}>{escape(t)}</a></li>' for slug, t in SERVIZI)
    return f'''<nav class="nav" id="menu" aria-label="Menu principale">
<ul>
<li class="has-sub"><button type="button" aria-expanded="false">Servizi</button><ul class="sub">{sub}</ul></li>
<li class="has-sub"><button type="button" aria-expanded="false">Per chi lavoriamo</button><ul class="sub">
<li><a href="{root}per-hotel.html"{cur("per-hotel")}>Hotel</a></li><li><a href="{root}per-resort.html"{cur("per-resort")}>Resort</a></li><li><a href="{root}per-strutture-ricettive.html"{cur("per-strutture-ricettive")}>Strutture ricettive</a></li></ul></li>
<li><a href="{root}insights/index.html"{cur("insights")}>Insights</a></li>
<li><a href="{root}chi-siamo.html"{cur("chi")}>Chi siamo</a></li>
</ul>
<a class="btn" href="{root}contatti.html">Contattaci <span class="arr">→</span></a>
</nav>'''


ORG = {"@type": ["Organization", "ProfessionalService"], "@id": "{{BASE}}#org", "name": "Octoseo",
       "url": "{{BASE}}", "logo": "{{BASE}}" + LOGO, "email": EMAIL, "telephone": "+39 366 3216046",
       "founder": {"@type": "Person", "name": "Thomas Campurra"},
       "description": "Consulenza SEO e GEO e siti web per hotel, resort e strutture ricettive.",
       "areaServed": {"@type": "Country", "name": "Italia"},
       "knowsAbout": ["SEO", "Generative Engine Optimization", "SEO per hotel", "Web reputation per hotel", "Prenotazioni dirette", "Sviluppo siti web"]}
WEBSITE = {"@type": "WebSite", "@id": "{{BASE}}#website", "url": "{{BASE}}", "name": "Octoseo",
           "inLanguage": "it-IT", "publisher": {"@id": "{{BASE}}#org"}}


def service_node(name, desc, audience="Hotel, resort e strutture ricettive"):
    return {"@type": "Service", "@id": "{{URL}}#service", "name": name, "description": desc,
            "serviceType": name, "provider": {"@id": "{{BASE}}#org"}, "areaServed": {"@type": "Country", "name": "Italia"},
            "audience": {"@type": "BusinessAudience", "audienceType": audience}}


def page(*, title, desc, body, root="", current="", light=True, jsonld=None, crumbs=None, page_type="WebPage",
         og_type="website", extra_head="", page_extra=None):
    """crumbs: lista di (nome, percorso relativo alla root del sito) dopo la Home; l'ultimo è la pagina stessa."""
    header_cls = "site-header light" if light else "site-header"
    graph = [ORG, WEBSITE, {"@type": page_type, "@id": "{{URL}}#webpage", "url": "{{URL}}", "name": title,
                           "description": desc, "inLanguage": "it-IT", "isPartOf": {"@id": "{{BASE}}#website"},
                           "publisher": {"@id": "{{BASE}}#org"}}]
    graph[2].update(page_extra or {})
    if crumbs:
        items = [("Home", "")] + crumbs
        graph.append({"@type": "BreadcrumbList", "@id": "{{URL}}#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": "{{BASE}}" + u} for i, (n, u) in enumerate(items, 1)]})
    if jsonld:
        graph += jsonld if isinstance(jsonld, list) else [jsonld]
    for node in graph:
        node.pop("@context", None)
    ld = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)}</script>\n'
    year = date.today().year
    ROBOTS_META = ('<meta name="robots" content="index, follow, max-image-preview:large">' if INDEXABLE else
                   '<!-- Sito in anteprima: con INDEXABLE = True in build.py diventa indicizzabile -->\n<meta name="robots" content="noindex, follow">')
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
{ROBOTS_META}
<link rel="canonical" href="{{{{URL}}}}">
<meta name="theme-color" content="#0f1d27">
<meta property="og:type" content="{og_type}">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{{{{URL}}}}">
<meta property="og:site_name" content="Octoseo">
{extra_head}<link rel="icon" href="{root}assets/img/favicon-octoseo-lente.svg" type="image/svg+xml">
<link rel="icon" href="{root}favicon-lente.ico" sizes="32x32">
<link rel="apple-touch-icon" href="{root}assets/img/apple-touch-icon-lente.png">
<link rel="preload" href="{root}assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/{ASSET['css']}">
{ld}</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
<header class="{header_cls}">
<div class="wrap">
{logo(root)}
<button class="menu-toggle" type="button" aria-controls="menu" aria-expanded="false" aria-label="Apri il menu"><span></span><span></span><span></span></button>
{nav(root, current)}
</div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="footer-grid">
<div>
{logo(root, footer=True)}
<p>SEO, GEO e siti web veloci per hotel e strutture ricettive: portiamo la tua struttura dove gli ospiti la cercano, su Google e nelle risposte dell'intelligenza artificiale.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a href="https://wa.me/{WHATSAPP.replace("+", "").replace(" ", "")}" target="_blank" rel="noopener">WhatsApp {WHATSAPP}</a></p>
</div>
<div><h4>Servizi</h4><ul>
{"".join(f'<li><a href="{root}{slug}.html">{escape(t)}</a></li>' for slug, t in SERVIZI)}
</ul></div>
<div><h4>Octoseo</h4><ul>
<li><a href="{root}chi-siamo.html">Chi siamo</a></li>
<li><a href="{root}insights/index.html">Insights</a></li>
<li><a href="{root}contatti.html">Contatti</a></li>
</ul></div>
<div><h4>Per chi lavoriamo</h4><ul>
<li><a href="{root}per-hotel.html">Hotel</a></li>
<li><a href="{root}per-resort.html">Resort</a></li>
<li><a href="{root}per-strutture-ricettive.html">Strutture ricettive</a></li>
<li><a href="{root}contatti.html">Analisi gratuita del sito</a></li>
</ul></div>
</div>
<div class="footer-bottom">
<span>© <span data-year>{year}</span> Octoseo · Responsabile: Thomas Campurra</span>
<a href="{root}privacy.html">Privacy policy</a>
</div>
</div>
</footer>
<script src="{root}assets/{ASSET['js']}" defer></script>
</body>
</html>
'''


def img(root, name, alt="", eager=False, w=1600, h=1000, cls=""):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{root}assets/img/{name}.svg" alt="{escape(alt)}" width="{w}" height="{h}" {load}>'


def photo(root, name, alt, pos="50% 50%", w=900, h=1350):
    """Foto vera: webp con fallback jpg, stesso nome base in assets/img/."""
    return (f'<picture><source type="image/webp" srcset="{root}assets/img/{name}.webp">'
            f'<img src="{root}assets/img/{name}.jpg" alt="{escape(alt)}" width="{w}" height="{h}" '
            f'loading="lazy" decoding="async" style="object-position:{pos}"></picture>')


def post_card(a, root):
    href = f"{root}insights/{a['slug']}.html"
    return f'''<article class="card post-card reveal">
<a class="card-img" href="{href}" tabindex="-1" aria-hidden="true">{photo(root, a["photo"], a["photo_alt"], w=a["w"], h=a["h"])}</a>
<div class="card-body">
<div class="meta">{escape(a["category"])} · {read_time(a["body"])} min</div>
<h3><a href="{href}">{escape(a["title"])}</a></h3>
<p>{escape(a["excerpt"])}</p>
<p class="post-by">{AUTHOR["name"]} · <time datetime="{a["date"]}">{it_date(a["date"])}</time></p>
</div>
</article>'''


def contact_section(root, heading=True):
    opts = "".join(f"<option>{escape(t)}</option>" for _, t in SERVIZI)
    h = ('<span class="kicker">Contatti</span>\n<h2>I tuoi obiettivi. La nostra <em>competenza</em>. Un piano chiaro.</h2>'
         if heading else '<span class="kicker">Scrivici</span>\n<h2>Raccontaci il tuo <em>progetto</em>.</h2>')
    return f'''<section class="contact" id="contatti">
<div class="wrap grid">
<div class="reveal">
{h}
<p class="lead">Compila il modulo: ti rispondiamo entro un giorno lavorativo. La prima analisi della visibilità della tua struttura è gratuita e senza impegno.</p>
<div class="contact-info">
<a href="mailto:{EMAIL}" aria-label="Email {EMAIL}"><span class="ci"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/></svg></span>{EMAIL}</a>
<a class="wa" href="https://wa.me/{WHATSAPP.replace("+", "").replace(" ", "")}" target="_blank" rel="noopener" aria-label="WhatsApp {WHATSAPP}"><span class="ci"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M19.05 4.91A9.82 9.82 0 0 0 12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91a9.85 9.85 0 0 0-2.91-7.01Zm-7.01 15.24h-.01a8.23 8.23 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.23 8.25-8.23a8.2 8.2 0 0 1 5.83 2.42 8.18 8.18 0 0 1 2.41 5.83c0 4.54-3.7 8.22-8.24 8.22Zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.17.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.23.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.28Z"/></svg></span>{WHATSAPP}</a>
</div>
</div>
<form class="reveal" action="{root}contatti.php" method="post" data-ajax novalidate>
<div class="hp" aria-hidden="true"><label for="f-web2">Lascia vuoto</label><input id="f-web2" name="website2" tabindex="-1" autocomplete="off"></div>
<input type="hidden" name="t" value="">
<div class="row">
<div class="field"><label for="f-nome">Nome *</label><input id="f-nome" name="nome" autocomplete="given-name" required></div>
<div class="field"><label for="f-cognome">Cognome *</label><input id="f-cognome" name="cognome" autocomplete="family-name" required></div>
</div>
<div class="row">
<div class="field"><label for="f-email">Email *</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div class="field"><label for="f-tel">Telefono</label><input id="f-tel" name="telefono" type="tel" autocomplete="tel"></div>
</div>
<div class="row">
<div class="field"><label for="f-azienda">Azienda</label><input id="f-azienda" name="azienda" autocomplete="organization"></div>
<div class="field"><label for="f-sito">Sito web</label><input id="f-sito" name="sito" type="url" placeholder="https://"></div>
</div>
<div class="field"><label for="f-servizio">Servizio di interesse</label><select id="f-servizio" name="servizio"><option value="">Seleziona…</option>{opts}<option>Analisi gratuita del sito</option></select></div>
<div class="field"><label for="f-msg">Messaggio *</label><textarea id="f-msg" name="messaggio" required></textarea></div>
<label class="check"><input type="checkbox" name="privacy" required> <span>Ho letto la <a href="{root}privacy.html">privacy policy</a> e acconsento al trattamento dei dati per ricevere una risposta.</span></label>
<button class="btn" type="submit">Invia richiesta <span class="arr">→</span></button>
<p class="form-note" role="status" aria-live="polite"></p>
</form>
</div>
</section>'''


# ---------------------------------------------------------------- pagine
CLIENTI = [('cliente-punta-campanella', 'Punta Campanella Resort & Spa', 407, 90), ('cliente-hotel-castle-roma', 'Hotel Castle Roma', 510, 132), ('cliente-residence-principe', 'Residence Principe', 237, 120), ('cliente-cardilli-roma', 'Cardilli Luxury Rooms Roma', 333, 120), ('cliente-residence-mercurio', 'Residence Mercurio', 324, 120), ('cliente-quality-in-rome', 'Quality in Rome', 430, 90)]


def clienti_section():
    li = "".join(f'''<li class="logo-card"><picture><source type="image/webp" srcset="assets/img/clienti/{n}.webp"><img src="assets/img/clienti/{n}.png" alt="Logo {escape(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async"></picture></li>'''
                 for n, alt, w, h in CLIENTI)
    return f'''<section class="clienti" id="clienti">
<div class="wrap">
<div class="section-head reveal center-head"><div><span class="kicker">Ci hanno scelto</span>
<h2>Hotel e strutture che crescono <em>con noi</em>.</h2></div></div>
<div class="marquee reveal"><ul class="marquee-track">{li}{li.replace('<li class="logo-card">', '<li class="logo-card" aria-hidden="true">').replace(' alt="Logo ', ' alt="" data-alt="')}</ul></div>
</div>
</section>'''


def home():
    r = ""
    svc_cards = [
        (("servizio-seo-lente", "Mano che regge una lente davanti alle montagne"), "SEO per hotel", "Posizioniamo la tua struttura sulle ricerche dei viaggiatori, su Google e su Google Maps, per aumentare le prenotazioni dirette.", "consulenza-seo-geo.html"),
        (("servizio-geo-mano", "Mano robotica blu"), "GEO per il turismo", "Facciamo consigliare il tuo hotel da ChatGPT, Gemini, Perplexity e dalle AI Overview quando gli ospiti pianificano un viaggio.", "consulenza-seo-geo.html#geo"),
        (("servizio-web-codice", "Codice di un sito web"), "Siti web per hotel", "Siti veloci ed eleganti, collegati al booking engine e pensati per trasformare le visite in prenotazioni.", "sviluppo-siti-web.html"),
    ]
    svc_html = "".join(f'''<article class="card reveal">
<div class="card-img">{photo(r, *im, w=1200, h=900)}</div>
<div class="card-body"><h3>{t}</h3><p>{d}</p><a class="link-arrow" href="{a}">Scopri di più <span>→</span></a></div>
</article>''' for im, t, d, a in svc_cards)
    aud = [
        (("per-chi-hotel-campanello", "Campanello della reception di un hotel", "50% 100%"), "Hotel", "per-hotel.html", "Hotel di città, business e boutique: più visibilità sulle ricerche della destinazione e più prenotazioni dirette."),
        (("per-chi-resort-piscina", "Piscina di un resort con palme", "50% 50%"), "Resort", "per-resort.html", "Resort e strutture di lusso: raccontiamo esperienze e servizi agli ospiti giusti, in Italia e all'estero."),
        (("per-chi-strutture-cameriere", "Cameriere con guanti bianchi che serve la colazione", "50% 100%"), "Strutture ricettive", "per-strutture-ricettive.html", "B&amp;B, agriturismi, residence e case vacanza: farsi trovare sulla mappa e ridurre la dipendenza dalle OTA."),
    ]
    aud_html = "".join(f'''<article class="card reveal">
<div class="card-img">{photo(r, *im)}</div>
<div class="card-body"><h3>{t}</h3><p>{d}</p><a class="link-arrow" href="{href}">Scopri di più <span>→</span></a></div>
</article>''' for im, t, href, d in aud)
    steps = [
        ("Analisi", "Studiamo la tua struttura, la destinazione, i competitor e come ti vedono oggi Google e gli assistenti AI."),
        ("Strategia", "Definiamo obiettivi di visibilità e di prenotazioni dirette, con priorità e tempi chiari."),
        ("Ottimizzazione", "Interveniamo su sito, contenuti, scheda Google e recensioni, partendo da ciò che rende di più."),
        ("Misurazione", "Monitoriamo traffico e prenotazioni, condividiamo report chiari e miglioriamo stagione dopo stagione."),
    ]
    steps_html = "".join(f'<div class="step reveal"><div class="num">0{i}</div><h3>{t}</h3><p>{d}</p></div>'
                         for i, (t, d) in enumerate(steps, 1))
    body = f'''<section class="hero hero-photo">
<div class="wrap">
<div>
<span class="kicker">SEO · GEO · Siti web per hotel</span>
<h1>Porta il tuo hotel <em>dove gli ospiti</em> lo cercano: su Google e nelle risposte dell'AI.</h1>
<a class="btn" href="consulenza-seo-geo.html">Aumenta le prenotazioni dirette <span class="arr">→</span></a>
</div>
<div class="hero-media"><picture>
<source type="image/webp" srcset="assets/img/hero-tramonto-1200.webp 1200w, assets/img/hero-tramonto-2400.webp 2400w" sizes="100vw">
<img class="hero-bg" src="assets/img/hero-tramonto-2400.jpg" alt="Persona che salta su una collina al tramonto" width="2400" height="1694" fetchpriority="high">
</picture></div>
</div>
<a class="scroll-down" href="#intro" aria-label="Scorri alla sezione successiva"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v15M5.5 12.5 12 19l6.5-6.5"/></svg></a>
</section>

<section class="intro" id="intro">
<div class="wrap">
<div class="grid">
<div class="reveal"><span class="kicker">Visibilità per l'ospitalità</span>
<h2>Strategie su misura per farti <em>scegliere</em> dagli ospiti.</h2></div>
<div class="reveal">
<p class="lead">Octoseo è un'agenzia specializzata in SEO, GEO (Generative Engine Optimization) e siti web per hotel, resort e strutture ricettive.</p>
<p>Oggi un viaggio inizia da una ricerca su Google, da Google Maps o da una domanda a un assistente AI. Facciamo in modo che in quel momento compaia la tua struttura, con un sito veloce che trasforma le visite in prenotazioni dirette e riduce la dipendenza dalle OTA. Ogni progetto parte da un'analisi della tua struttura e della tua destinazione, perché non esistono due hotel uguali.</p>
<a class="link-arrow" href="chi-siamo.html">Chi siamo <span>→</span></a>
</div>
</div>
<div class="wide-img reveal"><picture>
<source type="image/webp" srcset="assets/img/intro-barchetta-1200.webp 1200w, assets/img/intro-barchetta-2400.webp 2400w" sizes="(max-width:1248px) 100vw, 1200px">
<img src="assets/img/intro-barchetta-2400.jpg" alt="Barchetta di carta fatta con una mappa che galleggia sull'acqua" width="2400" height="1600" loading="lazy" decoding="async" style="object-position:50% 40%">
</picture></div>
</div>
</section>

<section class="audience" id="per-chi">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Per chi lavoriamo</span><h2>Visibilità pensata per il <em>tuo</em> settore.</h2></div></div>
<div class="cards">{aud_html}</div>
</div>
</section>

{clienti_section()}

<section>
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Servizi</span><h2>Tutto ciò che serve per riempire le <em>camere</em>.</h2></div></div>
<div class="cards">{svc_html}</div>
</div>
</section>

<section style="padding-top:0">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Il metodo</span><h2>Un percorso chiaro, <em>passo dopo passo</em>.</h2></div></div>
<div class="steps">{steps_html}</div>
</div>
</section>

<section class="band">
<div class="wrap reveal">
<h2>Siti veloci. Perché la velocità <em>è visibilità</em>.</h2>
<p>Ogni secondo di attesa costa visite e prenotazioni. Costruiamo siti per hotel leggeri, sicuri e ottimizzati per i Core Web Vitals, anche da smartphone.</p>
<a class="btn" href="sviluppo-siti-web.html">Scopri come lavoriamo <span class="arr">→</span></a>
</div>
<div class="speed" aria-hidden="true"></div>
</section>

{contact_section(r)}'''
    return page(title="SEO e GEO per hotel e strutture ricettive | Octoseo",
                desc="Octoseo aiuta hotel, resort e strutture ricettive a farsi trovare su Google e nelle risposte dell'AI: più prenotazioni dirette, meno commissioni.",
                body=body, light=False)


def chi_siamo():
    values = [
        ("Specializzati nel turismo", "Lavoriamo solo con hotel, resort e strutture ricettive: conosciamo stagionalità, portali, booking engine e il modo in cui gli ospiti scelgono."),
        ("Il canale diretto al centro", "Ogni attività ha un obiettivo concreto: più prenotazioni dal sito ufficiale e meno commissioni pagate agli intermediari."),
        ("Trasparenza e dati", "Obiettivi chiari, report comprensibili e nessuna promessa impossibile. Sai sempre cosa facciamo, perché e con quali risultati."),
        ("Sempre aggiornati", "Dalla SEO classica alla GEO: seguiamo ogni cambiamento di Google e dei motori AI, e lo trasformiamo in vantaggio per la tua struttura."),
    ]
    vals = "".join(f'<div class="value reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in values)
    direct = [
        ("Sito ufficiale in primo piano", "Il tuo sito deve comparire prima dei portali quando l'ospite cerca il nome della struttura."),
        ("Booking engine senza ostacoli", "Un percorso di prenotazione semplice, veloce da smartphone e misurato in ogni passaggio."),
        ("Contenuti che convincono", "Camere, servizi e destinazione raccontati in modo da rispondere ai dubbi prima della prenotazione."),
        ("Fiducia e reputazione", "Recensioni, scheda Google e informazioni coerenti: curiamo la <a href=\"web-reputation-hotel.html\">web reputation</a> che rassicura l'ospite a scegliere te."),
    ]
    direct_html = "".join(f'<div class="step reveal"><div class="num">0{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(direct, 1))
    body = f'''<section class="page-hero">
<div class="wrap">
<span class="kicker">Chi siamo</span>
<h1>Vent'anni di visibilità per <em>l'ospitalità</em>.</h1>
<p class="lead">Octoseo aiuta hotel, resort e strutture ricettive a farsi trovare sui motori di ricerca e a far crescere le prenotazioni dirette.</p>
</div>
</section>
<section>
<div class="wrap split">
<div class="reveal">
<span class="kicker">La nostra esperienza</span>
<h2>Il turismo è il nostro <em>settore</em>.</h2>
<p class="lead">Da oltre vent'anni ci occupiamo di visibilità sui motori di ricerca per hotel e strutture ricettive.</p>
<p>Abbiamo visto cambiare tutto: l'arrivo di Google, la crescita dei grandi portali di prenotazione, il passaggio allo smartphone, Google Maps e oggi gli assistenti di intelligenza artificiale. In ogni fase il nostro lavoro è rimasto lo stesso: fare in modo che una struttura venga trovata da chi sta cercando dove dormire.</p>
<p>In questi anni abbiamo maturato una solida esperienza nel <strong>rafforzamento del canale diretto</strong>: strategie, contenuti e interventi tecnici che spostano le prenotazioni dai portali al sito ufficiale, con meno commissioni e un rapporto più diretto con l'ospite.</p>
<p>Oggi uniamo SEO, GEO e sviluppo di siti veloci in un unico percorso, seguito dall'analisi iniziale fino ai risultati.</p>
</div>
<div class="img reveal">{img("", "chi-siamo", "Octoseo, visibilità sui motori di ricerca per hotel e strutture ricettive", w=800, h=1000)}</div>
</div>
</section>
<section class="chart-section">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Il canale diretto</span><h2>Più prenotazioni dal tuo <em>sito</em>.</h2>
<p class="lead" style="margin-top:18px">Ogni prenotazione diretta vale di più: niente commissioni, dati dell'ospite tuoi e la possibilità di farlo tornare. Ecco su cosa lavoriamo.</p></div></div>
<div class="steps">{direct_html}</div>
</div>
</section>
<section>
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Come lavoriamo</span><h2>I nostri <em>principi</em>.</h2></div></div>
<div class="values">{vals}</div>
</div>
</section>
<section class="band">
<div class="wrap reveal">
<h2>Pronto a farti <em>scegliere</em> dagli ospiti?</h2>
<p>Inizia con un'analisi preliminare gratuita della visibilità della tua struttura.</p>
<a class="btn" href="contatti.html">Contattaci <span class="arr">→</span></a>
</div>
<div class="speed" aria-hidden="true"></div>
</section>'''
    return page(title="Chi siamo: 20 anni di SEO per il turismo | Octoseo",
                desc="Oltre vent'anni di esperienza nella visibilità sui motori di ricerca per hotel e strutture ricettive e nel rafforzamento delle prenotazioni dirette.",
                body=body, current="chi", crumbs=[("Chi siamo", "chi-siamo.html")], page_type="AboutPage")


def contatti():
    body = f'''<div style="height:var(--header-h);background:var(--ink)"></div>
{contact_section("", heading=False)}'''
    return page(title="Contatti e analisi SEO gratuita | Octoseo",
                desc="Contatta Octoseo per una consulenza SEO e GEO o un nuovo sito per il tuo hotel. Prima analisi della visibilità gratuita e senza impegno.",
                body=body, current="contatti", crumbs=[("Contatti", "contatti.html")], page_type="ContactPage")


def privacy():
    body = f'''<section class="article-hero"><div class="narrow"><h1>Privacy policy</h1>
<p class="meta">Testo provvisorio</p></div></section>
<section style="padding-top:0"><div class="narrow prose">
<p>Questa pagina conterrà l'informativa sul trattamento dei dati personali ai sensi del Regolamento UE 2016/679 (GDPR).</p>
<p>Il sito non utilizza cookie di profilazione né strumenti di tracciamento. I font sono ospitati direttamente sul server, senza collegamenti a servizi esterni.</p>
<p>I dati inviati tramite il modulo di contatto vengono usati solo per rispondere alla richiesta. Per informazioni: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>'''
    return page(title="Privacy policy | Octoseo", desc="Informativa sul trattamento dei dati personali del sito Octoseo.",
                body=body, crumbs=[("Privacy policy", "privacy.html")])


def insights_index():
    r = "../"
    arts = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
    f = arts[0]
    href = f"{f['slug']}.html"
    featured = f'''<article class="featured reveal">
<a class="card-img" href="{href}" tabindex="-1" aria-hidden="true">{photo(r, f["photo"], f["photo_alt"], w=f["w"], h=f["h"]).replace('loading="lazy" decoding="async"', 'fetchpriority="high"')}</a>
<div class="card-body post-card"><div class="meta">In evidenza · {escape(f["category"])}</div>
<h3><a href="{href}">{escape(f["title"])}</a></h3><p>{escape(f["excerpt"])}</p>
<p class="post-by">{AUTHOR["name"]} · <time datetime="{f["date"]}">{it_date(f["date"])}</time> · {read_time(f["body"])} min di lettura</p>
<a class="link-arrow" href="{href}">Leggi l'articolo <span>→</span></a></div>
</article>'''
    cards = "".join(post_card(a, r).replace(f'href="{r}insights/', 'href="') for a in arts[1:])
    body = f'''<section class="page-hero">
<div class="wrap">
<span class="kicker">Insights</span>
<h1>Guide, novità e idee su <em>SEO, GEO</em> e web.</h1>
<p class="lead">Approfondimenti pratici per capire come cambia la ricerca e come restare visibili.</p>
</div>
</section>
<section>
<div class="wrap">
{featured}
<div class="cards insights-grid">{cards}</div>
</div>
</section>'''
    items = [{"@type": "ListItem", "position": i, "url": f"{{{{BASE}}}}insights/{a['slug']}.html", "name": a["title"]}
             for i, a in enumerate(arts, 1)]
    return page(title="Insights: guide SEO e GEO | Octoseo",
                desc="Articoli e guide pratiche su SEO, GEO, Core Web Vitals, dati strutturati e siti web, per farsi trovare su Google e nelle risposte dell'AI.",
                body=body, root=r, current="insights", crumbs=[("Insights", "insights/")], page_type="CollectionPage",
                jsonld={"@type": "ItemList", "itemListElement": items})


def slugify(text):
    t = re.sub(r"<[^>]+>", "", text).lower()
    for a, b in (("à", "a"), ("è", "e"), ("é", "e"), ("ì", "i"), ("ò", "o"), ("ù", "u"), ("'", "-"), ("’", "-")):
        t = t.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-")


def article(a):
    """Articolo in stile magazine: testata a due colonne (testo + foto), corpo con indice laterale, FAQ, correlati."""
    r = "../"
    toc = []

    def add_id(m):
        sid = slugify(m.group(1))
        toc.append((sid, re.sub(r"<[^>]+>", "", m.group(1))))
        return f'<h2 id="{sid}">{m.group(1)}</h2>'
    body_html = re.sub(r"<h2>(.*?)</h2>", add_id, a["body"].strip())
    toc.append(("faq", "Domande frequenti"))
    toc_html = "".join(f'<li><a href="#{i}">{escape(t)}</a></li>' for i, t in toc)
    faq_html = "".join(f'<details class="faq-item"><summary><span>{escape(q)}</span><i aria-hidden="true"></i></summary>'
                       f'<div class="faq-a"><p>{escape(ans)}</p></div></details>' for q, ans in a["faq"])
    others = [o for o in sorted(ARTICLES, key=lambda x: x["date"], reverse=True) if o["slug"] != a["slug"]][:3]
    rel = "".join(post_card(o, r).replace(f'href="{r}insights/', 'href="') for o in others)
    mins = read_time(a["body"])
    cover = photo(r, a["photo"], a["photo_alt"], w=a["w"], h=a["h"]).replace('loading="lazy" decoding="async"', 'fetchpriority="high"')
    byline = f'''<div class="byline"><span class="avatar" aria-hidden="true">{AUTHOR["initials"]}</span>
<div><a class="byline-name" href="../chi-siamo.html" rel="author">{AUTHOR["name"]}</a>
<span><time datetime="{a["date"]}">{it_date(a["date"])}</time> · {mins} min di lettura</span></div></div>'''
    body = f'''<section class="mag-hero">
<div class="wrap mag-hero-grid">
<div class="mag-hero-text">
<nav class="breadcrumb" aria-label="Percorso"><a href="../index.html">Home</a> / <a href="index.html">Insights</a> / <span>{escape(a["category"])}</span></nav>
<span class="kicker">{escape(a["category"])}</span>
<h1>{escape(a["title"])}</h1>
<p class="dek">{escape(a["dek"])}</p>
{byline}
</div>
<figure class="mag-cover">{cover}</figure>
</div>
</section>
<div class="wrap mag-layout">
<aside class="mag-aside">
<nav class="toc" aria-label="Indice dell'articolo"><p class="toc-title">In questo articolo</p><ol>{toc_html}</ol></nav>
<div class="aside-cta"><p>Vuoi sapere come sta andando il sito della tua struttura?</p><a class="link-arrow" href="../contatti.html">Analisi gratuita <span>→</span></a></div>
</aside>
<article class="prose mag-body">
{body_html}
<section class="article-faq" id="faq" aria-labelledby="faq-title">
<h2 id="faq-title">Domande frequenti</h2>
<div class="faq-list">{faq_html}</div>
</section>
<div class="author-box"><span class="avatar" aria-hidden="true">{AUTHOR["initials"]}</span>
<div><p class="author-label">Scritto da</p><p class="author-name">{AUTHOR["name"]}</p><p>{AUTHOR["bio"]}</p></div></div>
<div class="article-cta">
<h3>Vuoi capire come sta andando il tuo sito?</h3>
<p>Richiedi un'analisi preliminare gratuita: ti diciamo da dove partire.</p>
<a class="btn" href="../contatti.html">Richiedi l'analisi <span class="arr">→</span></a>
</div>
</article>
</div>
<section class="related">
<div class="wrap">
<div class="section-head"><div><span class="kicker">Continua a leggere</span><h2>Altri articoli dal <em>blog</em></h2></div>
<a class="link-arrow" href="index.html">Tutti gli insights <span>→</span></a></div>
<div class="cards insights-grid">{rel}</div>
</div>
</section>'''
    image_url = f"{{{{BASE}}}}assets/img/{a['photo']}.jpg"
    author = {"@type": "Person", "@id": "{{BASE}}#thomas-campurra", "name": AUTHOR["name"], "url": "{{BASE}}chi-siamo",
              "jobTitle": "Responsabile Octoseo", "worksFor": {"@id": "{{BASE}}#org"}}
    ld = [{"@type": "BlogPosting", "@id": "{{URL}}#article", "headline": a["title"], "alternativeHeadline": a["seo_title"],
           "description": a["desc"], "image": {"@type": "ImageObject", "url": image_url, "width": a["w"], "height": a["h"]},
           "datePublished": a["date"], "dateModified": a["date"], "inLanguage": "it-IT", "articleSection": a["category"],
           "wordCount": len(re.sub(r"<[^>]+>", " ", a["body"]).split()),
           "mainEntityOfPage": {"@id": "{{URL}}#webpage"}, "isPartOf": {"@id": "{{BASE}}#website"},
           "author": {"@id": "{{BASE}}#thomas-campurra"}, "publisher": {"@id": "{{BASE}}#org"}},
          author, faq_ld(a["faq"])]
    extra = (f'<meta property="og:image" content="{image_url}">\n'
             f'<meta property="article:published_time" content="{a["date"]}">\n'
             f'<meta property="article:author" content="{AUTHOR["name"]}">\n'
             f'<meta name="author" content="{AUTHOR["name"]}">\n')
    return page(title=f"{a['seo_title']} | Octoseo", desc=a["desc"], body=body, root=r, current="insights",
                crumbs=[("Insights", "insights/"), (a["title"], f"insights/{a['slug']}.html")], jsonld=ld,
                og_type="article", extra_head=extra)


# ---------------------------------------------------------------- FAQ
FAQ_CONSULENZA = [
    ("Che differenza c'è tra SEO e GEO?",
     "La SEO lavora per posizionare il sito tra i primi risultati di Google e degli altri motori di ricerca. La GEO (Generative Engine Optimization) fa in modo che la tua struttura venga citata e consigliata nelle risposte degli assistenti di intelligenza artificiale come ChatGPT, Gemini, Perplexity e nelle AI Overview di Google. Le due attività condividono le basi, ma la GEO richiede contenuti strutturati per essere estratti e citati."),
    ("In quanto tempo si vedono i risultati della SEO per un hotel?",
     "I primi miglioramenti arrivano di solito in 2-3 mesi, soprattutto sulle ricerche legate al nome della struttura e sugli interventi tecnici. Per le ricerche più competitive, come \"hotel + destinazione\", servono in genere dai 6 ai 12 mesi di lavoro costante. Per questo conviene iniziare con anticipo rispetto all'alta stagione."),
    ("La SEO può davvero ridurre le commissioni pagate alle OTA?",
     "Sì. Quando il sito ufficiale compare sopra i portali per il nome dell'hotel e per le ricerche principali, una parte degli ospiti prenota direttamente. Ogni prenotazione spostata dal portale al sito è una commissione risparmiata, oltre a un contatto diretto con l'ospite che potrai fidelizzare."),
    ("Serve rifare il sito per iniziare una consulenza SEO/GEO?",
     "Non necessariamente. Partiamo sempre da un'analisi del sito esistente: spesso bastano interventi mirati su contenuti, struttura e aspetti tecnici. Consigliamo un nuovo sito solo quando la piattaforma attuale impedisce di ottenere risultati, per esempio perché è troppo lenta o non permette di modificare elementi essenziali."),
    ("Come misurate i risultati della consulenza?",
     "Ogni mese condividiamo un report chiaro con posizionamenti, traffico organico, richieste e prenotazioni arrivate dal sito, insieme alla presenza del brand nelle risposte dell'AI. Usiamo Google Search Console, Google Analytics e i dati del booking engine, così vedi l'impatto reale sul fatturato diretto."),
]
FAQ_ANALISI = [
    ("Cosa comprende un'analisi tecnica SEO/GEO?",
     "Scansioniamo l'intero sito e verifichiamo indicizzazione, struttura degli URL, redirect, canonical, sitemap XML, robots.txt, velocità e Core Web Vitals, dati strutturati, versioni in lingua e leggibilità dei contenuti per i crawler di Google e dei motori AI. Il risultato è un report con le priorità di intervento."),
    ("Quanto tempo richiede l'analisi tecnica?",
     "Per il sito di un hotel o di una struttura ricettiva servono in genere da una a due settimane, a seconda del numero di pagine e delle lingue. Al termine presentiamo i risultati in una call e consegniamo il documento con tutti gli interventi."),
    ("Chi realizza gli interventi indicati nell'analisi?",
     "Puoi girare il report al tuo sviluppatore o alla web agency che gestisce il sito: ogni punto è spiegato in modo operativo. In alternativa possiamo occuparcene noi, in parte o del tutto, coordinandoci con chi gestisce il booking engine."),
    ("Perché i dati strutturati sono così importanti per un hotel?",
     "Perché descrivono in modo esplicito a Google e ai motori AI chi sei: tipologia di struttura, stelle, indirizzo, servizi, prezzi e recensioni. Possono generare risultati arricchiti più visibili e aiutano gli assistenti AI a rispondere correttamente a domande come \"hotel con spa e parcheggio a…\"."),
    ("Ogni quanto conviene ripetere un'analisi tecnica?",
     "Consigliamo un controllo completo almeno una volta l'anno e sempre dopo eventi importanti: un nuovo sito, un cambio di booking engine, una migrazione di dominio o un calo improvviso del traffico. Nel frattempo un monitoraggio periodico intercetta subito eventuali errori."),
]


def faq_block(items, title="Domande <em>frequenti</em>."):
    det = "".join(f'''<details class="faq-item"><summary><span>{escape(q)}</span><i aria-hidden="true"></i></summary><div class="faq-a"><p>{escape(a)}</p></div></details>'''
                  for q, a in items)
    return f'''<section class="faq-section" id="faq">
<div class="wrap faq-grid">
<div class="reveal"><span class="kicker">FAQ</span><h2>{title}</h2>
<p class="lead">Non trovi la risposta che cerchi? <a href="#contatti">Scrivici</a>, ti rispondiamo entro un giorno lavorativo.</p></div>
<div class="faq-list reveal">{det}</div>
</div>
</section>'''


def faq_ld(items):
    return {"@type": "FAQPage", "@id": "{{URL}}#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def not_found():
    body = '''<section class="page-hero" style="min-height:70vh;display:flex;align-items:center">
<div class="wrap"><span class="kicker">Errore 404</span>
<h1>Questa pagina <em>non esiste</em>.</h1>
<p class="lead">Forse l'indirizzo è cambiato. Torna alla home o scopri i nostri servizi.</p>
<p style="margin-top:30px"><a class="btn" href="{{BASE}}">Torna alla home <span class="arr">→</span></a></p></div>
</section>'''
    # i link usano percorsi assoluti: la pagina 404 può essere servita a qualsiasi profondità
    html = page(title="Pagina non trovata | Octoseo", desc="La pagina richiesta non esiste.", body=body, root="{{BASE}}")
    return html.replace('<link rel="canonical" href="{{URL}}">\n', "").replace('content="noindex, follow"', 'content="noindex"').replace('content="index, follow, max-image-preview:large"', 'content="noindex"')


# ---------------------------------------------------------------- pagine servizio
CHECK_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'


def service_hero(kicker, title, lead):
    return f'''<section class="page-hero">
<div class="wrap">
<nav class="breadcrumb" aria-label="Percorso"><a href="index.html">Home</a> / Servizi</nav>
<span class="kicker">{kicker}</span>
<h1>{title}</h1>
<p class="lead">{lead}</p>
</div>
</section>'''


def checklist(cid, question, intro, items, results):
    """Checklist interattiva: l'utente spunta i punti, JS calcola il risultato."""
    lis = "".join(f'''<li><label><input type="checkbox"><span class="box">{CHECK_ICON}</span><span><strong>{escape(t)}</strong><small>{escape(d)}</small></span></label></li>'''
                  for t, d in items)
    data = escape(json.dumps(results, ensure_ascii=False))
    return f'''<section class="checklist-section" id="{cid}">
<div class="wrap checklist-grid">
<div class="reveal checklist-head">
<span class="kicker">Checklist</span>
<h2>{question}</h2>
<p class="lead">{intro}</p>
<div class="score" aria-live="polite"><div class="score-num"><span data-score>0</span>/{len(items)}</div><p data-verdict>Spunta i punti già presenti sul tuo sito.</p>
<div class="score-bar"><i data-bar></i></div>
<a class="btn" href="#contatti">Richiedi un'analisi gratuita <span class="arr">→</span></a></div>
</div>
<ul class="checklist reveal" data-checklist data-results="{data}">{lis}</ul>
</div>
</section>'''


def seo_timeline():
    """Grafico: le 5 fasi dell'evoluzione della SEO, fino alla GEO."""
    phases = [
        ("Gli inizi della SEO", "Anni '90", "Primi motori di ricerca: contano parole chiave ripetute e meta tag."),
        ("Arriva Google", "Anni 2000", "I link diventano un voto di fiducia: nasce la SEO come disciplina di marketing."),
        ("Contenuti ed esperienza", "2010–2014", "Google premia contenuti utili e originali e penalizza le scorciatoie."),
        ("Mobile, semantica e AI", "2015–2019", "Ricerca da smartphone, Google Maps e algoritmi che capiscono il significato."),
        ("Ricerca conversazionale", "2020–oggi", "AI Overview, ChatGPT e Gemini rispondono direttamente: nasce la GEO."),
    ]
    lis = "".join(f'''<li class="reveal"><span class="tl-dot">{i}</span><div class="tl-text"><h3>{t}</h3><span class="tl-period">{p}</span><p>{d}</p></div></li>'''
                  for i, (t, p, d) in enumerate(phases, 1))
    return f'''<div class="timeline-wrap">
<svg class="tl-line" viewBox="0 0 100 220" preserveAspectRatio="none" aria-hidden="true"><polyline points="10,40 30,180 50,40 70,180 90,40"/></svg>
<ol class="timeline">{lis}</ol>
</div>'''


def sitemap_chart():
    pages = [("/camere/", ["camera-doppia", "suite-vista-mare"]), ("/offerte/", ["weekend-romantico"]),
             ("/ristorante/", []), ("/dove-siamo/", [])]
    out = ['<rect x="250" y="20" width="220" height="56" rx="12" class="sm-root"/><text x="360" y="54" class="sm-root-t">sitemap.xml</text>']
    xs = [90, 270, 450, 630]
    for (p, kids), x in zip(pages, xs):
        out.append(f'<path d="M360 76 V110 H{x} V140" class="sm-line"/>')
        out.append(f'<rect x="{x - 78}" y="140" width="156" height="46" rx="10" class="sm-node"/><text x="{x}" y="169" class="sm-t">{p}</text>')
        for j, k in enumerate(kids):
            y = 220 + j * 62
            out.append(f'<path d="M{x - 60} 186 V{y + 23} H{x - 46}" class="sm-line"/>')
            out.append(f'<rect x="{x - 46}" y="{y}" width="156" height="46" rx="10" class="sm-leaf"/><text x="{x + 32}" y="{y + 28}" class="sm-lt">{k}</text>')
    return f'''<figure class="chart reveal">
<svg viewBox="0 0 720 360" role="img" aria-label="Schema di una sitemap XML di un hotel: dal file sitemap.xml partono le pagine camere, offerte, ristorante e dove siamo, con le relative sottopagine.">
{"".join(out)}
</svg>
<figcaption>Esempio di struttura: la sitemap elenca a Google tutte le pagine importanti, comprese quelle più profonde come le singole camere e le offerte.</figcaption>
</figure>'''


def rich_result_mock():
    return '''<figure class="chart reveal">
<div class="serp">
<div class="serp-url">www.hotel-esempio.it › camere</div>
<div class="serp-title">Hotel Esempio ★★★★ · Lago di Garda | Sito ufficiale</div>
<div class="serp-rich"><span class="stars">★★★★★</span> 4,7 · 812 recensioni · Da 140 € a notte</div>
<div class="serp-desc">Camere con vista lago, spa e colazione inclusa. Prenota direttamente sul sito al miglior prezzo garantito.</div>
<div class="serp-faq"><span>È incluso il parcheggio?</span><span>Si accettano animali?</span></div>
</div>
<figcaption>Con i dati strutturati Google può mostrare stelle, recensioni, prezzi e domande frequenti direttamente nei risultati.</figcaption>
</figure>'''


def code_block(code, label):
    return f'<div class="code reveal"><div class="code-bar"><span></span><span></span><span></span><em>{label}</em></div><pre><code>{escape(code)}</code></pre></div>'


def steps_block(steps):
    return "".join(f'<div class="step reveal"><div class="num">0{i}</div><h3>{t}</h3><p>{d}</p></div>'
                   for i, (t, d) in enumerate(steps, 1))


def consulenza():
    items = [
        ("Il sito compare per il nome della tua struttura", "Cercando il nome dell'hotel su Google, il tuo sito ufficiale è il primo risultato, prima delle OTA."),
        ("Ti trovi per \"hotel + destinazione\"", "Compari nelle ricerche generiche come \"hotel sul lago di Garda\" o \"resort in Puglia\"."),
        ("Ogni pagina ha un titolo e una descrizione unici", "Title e meta description scritti per invogliare il clic, non generati in automatico."),
        ("Esiste una pagina per ogni camera e servizio", "Camere, spa, ristorante, eventi e offerte hanno pagine dedicate e ricche di contenuto."),
        ("La scheda Google Business è completa", "Foto aggiornate, orari, servizi, link al sito e risposte alle recensioni."),
        ("Il sito è veloce anche da smartphone", "Si carica in meno di 3 secondi: la maggior parte delle prenotazioni parte da mobile."),
        ("I contenuti parlano della destinazione", "Guide, eventi ed esperienze nei dintorni attirano viaggiatori in fase di ispirazione."),
        ("Il sito è disponibile in più lingue", "Versioni tradotte e correttamente segnalate a Google per gli ospiti stranieri."),
        ("Il brand compare nelle risposte dell'AI", "Chiedendo a ChatGPT o Gemini \"dove dormire a…\", la tua struttura viene citata."),
        ("Misuri traffico e prenotazioni dal sito", "Google Analytics e Search Console sono configurati e collegati al booking engine."),
    ]
    results = [
        [0, "C'è molto margine di crescita: oggi il tuo sito rischia di essere quasi invisibile."],
        [4, "Buone basi, ma diversi punti chiave mancano: stai lasciando prenotazioni alle OTA."],
        [7, "Ottimo lavoro! Con una strategia mirata puoi consolidare e superare i concorrenti."],
        [10, "Complimenti, il tuo sito è in forma. Possiamo aiutarti a farlo crescere anche nell'AI."],
    ]
    steps = [
        ("Analisi iniziale", "Studiamo sito, posizionamento attuale, concorrenti della destinazione e presenza del brand nelle risposte AI."),
        ("Studio della strategia", "Definiamo parole chiave, pagine da creare o migliorare, priorità tecniche e obiettivi di prenotazioni dirette."),
        ("Coordinazione", "Coordiniamo contenuti, interventi tecnici, scheda Google e chi gestisce il sito, con un piano condiviso."),
        ("Report", "Ogni mese un report chiaro: posizioni, traffico, richieste e prenotazioni, con i prossimi passi."),
    ]
    body = f'''{service_hero("Consulenza SEO/GEO", "Fai trovare il tuo hotel <em>prima delle OTA</em>.",
        "Una strategia SEO e GEO su misura per hotel, resort e strutture ricettive: più visibilità, più prenotazioni dirette, meno commissioni.")}
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">Perché è importante</span>
<h2>Il viaggio inizia da una <em>ricerca</em>.</h2></div>
<div class="reveal">
<p class="lead">Prima di prenotare, un ospite cerca su Google, confronta su Maps e sempre più spesso chiede consiglio a un assistente come ChatGPT o Gemini.</p>
<p>Se in quel momento la tua struttura non compare, la prenotazione va a un concorrente o passa da un portale che trattiene una commissione. La <strong>SEO</strong> lavora perché il tuo sito compaia tra i primi risultati per le ricerche che contano: il nome dell'hotel, la destinazione, il tipo di vacanza. La <strong>GEO</strong> (Generative Engine Optimization) fa in modo che il tuo brand venga citato e consigliato nelle risposte dell'intelligenza artificiale.</p>
<p>Il risultato è un flusso costante di visite qualificate che non paghi a clic, e una maggiore quota di prenotazioni dirette. Per questo SEO e GEO sono il cuore di ogni strategia di <a href="insights/hotel-web-marketing.html">hotel web marketing</a>.</p>
</div>
</div>
</section>
<section class="chart-section" id="geo">
<div class="wrap">
<div class="section-head reveal center-head"><div><span class="kicker">Il pilastro del marketing online</span>
<h2>Cinque fasi che hanno reso la SEO <em>indispensabile</em>.</h2>
<p class="lead">In trent'anni la ricerca è cambiata più volte, ma una cosa è rimasta: chi si fa trovare, vende. Oggi la SEO è la base su cui poggiano social, pubblicità, newsletter e recensioni, e con l'arrivo dell'AI si estende alla GEO.</p></div></div>
{seo_timeline()}
</div>
</section>
{checklist("checklist", "Il tuo sito è visibile nei <em>motori di ricerca</em>?",
    "Dieci punti per una verifica veloce. Spunta quelli già presenti sul tuo sito e scopri a che punto sei.", items, results)}
<section>
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Come procediamo</span><h2>Una strategia SEO in <em>quattro passi</em>.</h2></div></div>
<div class="steps">{steps_block(steps)}</div>
</div>
</section>
{faq_block(FAQ_CONSULENZA)}
{contact_section("", heading=False)}'''
    return page(title="Consulenza SEO e GEO per hotel | Octoseo",
                desc="Consulenza SEO e GEO per hotel, resort e strutture ricettive: più visibilità su Google e nelle risposte dell'AI, più prenotazioni dirette.",
                body=body, current="consulenza-seo-geo", crumbs=[("Consulenza SEO/GEO", "consulenza-seo-geo.html")],
                jsonld=[service_node("Consulenza SEO e GEO per hotel", "Strategia SEO e GEO per aumentare visibilità e prenotazioni dirette di hotel e strutture ricettive."), faq_ld(FAQ_CONSULENZA)])


SCHEMA_EXAMPLE = '''<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Hotel",
  "name": "Hotel Esempio",
  "starRating": { "@type": "Rating", "ratingValue": "4" },
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "Garda",
    "addressCountry": "IT"
  },
  "priceRange": "140-320 €",
  "checkinTime": "14:00",
  "petsAllowed": true,
  "aggregateRating": {
    "@type": "AggregateRating",
    "ratingValue": "4.7",
    "reviewCount": "812"
  }
}
</script>'''

SITEMAP_EXAMPLE = '''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://www.hotel-esempio.it/camere/suite-vista-mare/</loc>
    <lastmod>2026-12-01</lastmod>
  </url>
  <url>
    <loc>https://www.hotel-esempio.it/offerte/weekend-romantico/</loc>
    <lastmod>2026-11-20</lastmod>
  </url>
</urlset>'''


def analisi_tecnica():
    items = [
        ("Il sito usa HTTPS su tutte le pagine", "Certificato valido e nessun contenuto misto: è un requisito di fiducia per Google e per gli ospiti."),
        ("Esiste una sitemap XML aggiornata", "Elenca tutte le pagine importanti ed è inviata in Google Search Console."),
        ("Il file robots.txt non blocca pagine utili", "Camere, offerte e pagine di contenuto sono accessibili ai motori di ricerca e ai crawler AI."),
        ("Ogni pagina ha un solo URL", "Niente versioni duplicate con e senza www, con parametri o con lo slash finale: i canonical sono corretti."),
        ("Non ci sono errori 404 o catene di redirect", "I vecchi indirizzi portano direttamente alla pagina giusta, con un solo redirect 301."),
        ("I Core Web Vitals sono nella fascia verde", "LCP, INP e CLS rispettano le soglie di Google, soprattutto da smartphone."),
        ("Le immagini sono leggere e descritte", "Formati moderni (WebP/AVIF), dimensioni corrette e testo alternativo per ogni foto."),
        ("Sono presenti i dati strutturati", "Markup Hotel, LocalBusiness, FAQ e Offer implementato e senza errori."),
        ("Le versioni in lingua sono segnalate con hreflang", "Google mostra a ogni ospite la lingua giusta, senza contenuti duplicati."),
        ("I contenuti principali non dipendono dal JavaScript", "Testi e link sono leggibili anche dai crawler che non eseguono script, come molti crawler AI."),
    ]
    results = [
        [0, "Il sito ha probabilmente problemi tecnici che ne limitano la visibilità: serve un'analisi approfondita."],
        [4, "Alcune basi ci sono, ma ci sono punti tecnici importanti da sistemare."],
        [7, "Buona struttura tecnica: un audit può far emergere gli ultimi colli di bottiglia."],
        [10, "Ottimo! Il sito è tecnicamente solido. Possiamo verificarlo con dati reali e strumenti professionali."],
    ]
    body = f'''{service_hero("Analisi tecnica SEO/GEO", "Le fondamenta che rendono il sito <em>visibile</em>.",
        "Un audit tecnico completo per verificare che Google e i motori AI possano trovare, leggere e capire ogni pagina della tua struttura.")}
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">SEO on page</span>
<h2>Bei contenuti non bastano, se Google <em>non li legge</em>.</h2></div>
<div class="reveal">
<p class="lead">La SEO tecnica on page riguarda tutto ciò che accade dentro il sito: struttura, codice, velocità, indirizzi e segnali per i motori di ricerca.</p>
<p>È la parte invisibile agli ospiti, ma decisiva: se le pagine sono lente, duplicate, bloccate o difficili da interpretare, anche i testi migliori faticano a posizionarsi. Per un hotel questo significa camere e offerte che non compaiono nei risultati, o che compaiono con informazioni sbagliate.</p>
<p>Con un'analisi tecnica scansioniamo l'intero sito, incrociamo i dati di Search Console e delle prestazioni reali e ti consegniamo un elenco di interventi ordinati per impatto, pronto da girare a chi gestisce il sito.</p>
</div>
</div>
</section>
{checklist("checklist", "Il tuo sito è stato correttamente sviluppato per essere <em>visibile</em>?",
    "Dieci controlli tecnici essenziali. Spunta quelli che sai già verificati sul tuo sito.", items, results)}
<section>
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Esempio 1</span><h2>Dati <em>strutturati</em>.</h2></div></div>
<div class="example">
<div class="reveal prose-sm">
<p class="lead">I dati strutturati sono un piccolo blocco di codice, invisibile agli utenti, che descrive in modo esplicito chi sei: un hotel, con un nome, delle stelle, un indirizzo, dei servizi e delle recensioni.</p>
<p>Google li usa per capire meglio la pagina e può mostrare <strong>risultati arricchiti</strong> con stelle, prezzi e domande frequenti. Anche i motori AI leggono questi dati per rispondere in modo preciso a domande come "hotel con spa e parcheggio a Garda".</p>
<h3>Perché conta nel turismo</h3>
<ul>
<li>Un risultato con stelle e prezzo attira più clic di uno semplice.</li>
<li>Informazioni come servizi, check-in e animali ammessi arrivano direttamente nelle risposte.</li>
<li>Rafforzano il legame tra sito ufficiale, scheda Google e recensioni.</li>
</ul>
</div>
<div class="example-visual">{rich_result_mock()}{code_block(SCHEMA_EXAMPLE, "JSON-LD · Hotel")}</div>
</div>
</div>
</section>
<section style="padding-top:0">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Esempio 2</span><h2>Sitemap <em>XML</em>.</h2></div></div>
<div class="example">
<div class="reveal prose-sm">
<p class="lead">La sitemap XML è l'indice del sito pensato per i motori di ricerca: un file che elenca tutte le pagine da conoscere, con la data dell'ultimo aggiornamento.</p>
<p>Aiuta Google a scoprire rapidamente le pagine nuove o modificate, soprattutto quelle più "profonde" e poco collegate, e segnala quali sono davvero importanti.</p>
<h3>Perché conta nel turismo</h3>
<ul>
<li>Offerte e pacchetti stagionali cambiano spesso: devono essere indicizzati in tempo utile.</li>
<li>Ogni camera, servizio ed evento ha la sua pagina e può posizionarsi da solo.</li>
<li>Con siti multilingua la sitemap indica anche le versioni nelle diverse lingue.</li>
</ul>
</div>
<div class="example-visual">{sitemap_chart()}{code_block(SITEMAP_EXAMPLE, "sitemap.xml")}</div>
</div>
</div>
</section>
{faq_block(FAQ_ANALISI)}
{contact_section("", heading=False)}'''
    return page(title="Analisi tecnica SEO e GEO per siti di hotel | Octoseo",
                desc="Audit tecnico SEO e GEO per siti di hotel e strutture ricettive: velocità, indicizzazione, dati strutturati, sitemap XML e Core Web Vitals.",
                body=body, current="analisi-tecnica-seo-geo", crumbs=[("Analisi tecnica SEO/GEO", "analisi-tecnica-seo-geo.html")],
                jsonld=[service_node("Analisi tecnica SEO e GEO", "Audit tecnico on page di siti per hotel e strutture ricettive."), faq_ld(FAQ_ANALISI)])


def simple_service(slug, kicker, title, lead, intro_h, intro_p, cards, meta_title, meta_desc):
    cards_html = "".join(f'<div class="value reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in cards)
    body = f'''{service_hero(kicker, title, lead)}
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">Il servizio</span><h2>{intro_h}</h2></div>
<div class="reveal">{intro_p}</div>
</div>
</section>
<section style="padding-top:0">
<div class="wrap"><div class="values">{cards_html}</div></div>
</section>
{contact_section("", heading=False)}'''
    name = dict(SERVIZI)[slug]
    return page(title=meta_title, desc=meta_desc, body=body, current=slug, crumbs=[(name, f"{slug}.html")],
                jsonld=service_node(name, meta_desc))


def risoluzione():
    return simple_service(
        "risoluzione-problemi-visibilita", "Risoluzione problemi di visibilità",
        "Traffico in calo? Troviamo la <em>causa</em> e la risolviamo.",
        "Diagnosi e recupero per siti di hotel che hanno perso posizioni, visite o prenotazioni dirette.",
        "Quando il sito <em>sparisce</em> da Google.",
        '''<p class="lead">Un calo improvviso di visite o richieste ha quasi sempre una causa precisa: un aggiornamento di Google, una migrazione, un errore tecnico o la concorrenza.</p>
<p>Analizziamo i dati di Search Console, la cronologia del sito e i cambiamenti nei risultati di ricerca per capire cosa è successo. Poi definiamo un piano di recupero con interventi ordinati per priorità, e lo seguiamo fino al ritorno della visibilità.</p>''',
        [("Calo dopo un aggiornamento di Google", "Valutiamo come i nuovi criteri hanno inciso sulle tue pagine e cosa migliorare nei contenuti e nell'esperienza."),
         ("Problemi dopo un nuovo sito", "Redirect mancanti, pagine perse o indirizzi cambiati: ricostruiamo ciò che si è rotto nella migrazione."),
         ("Pagine non indicizzate", "Camere o offerte che non compaiono su Google: troviamo il blocco tecnico e lo rimuoviamo."),
         ("Penalizzazioni e link dannosi", "Verifichiamo azioni manuali e profili di link sospetti, e prepariamo le correzioni necessarie.")],
        "Recupero visibilità su Google per hotel | Octoseo",
        "Calo di traffico o di prenotazioni dirette? Diagnosi e recupero della visibilità su Google per hotel e strutture ricettive.")


def sviluppo():
    return simple_service(
        "sviluppo-siti-web", "Sviluppo e realizzazione siti web",
        "Siti per hotel <em>veloci</em>, belli e pensati per prenotare.",
        "Progettiamo e sviluppiamo siti web per hotel, resort e strutture ricettive, ottimizzati per Google e per le prenotazioni dirette.",
        "Il sito è la tua <em>reception</em> online.",
        '''<p class="lead">Per molti ospiti il sito ufficiale è il primo contatto con la struttura: deve trasmettere atmosfera, rispondere alle domande e rendere la prenotazione semplice.</p>
<p>Realizziamo siti su misura, leggeri e sicuri, con la SEO tecnica integrata fin dal primo giorno. Ci occupiamo di design, contenuti, collegamento al booking engine, versioni in lingua e messa online, così come della manutenzione nel tempo.</p>
<p>Un bel sito, da solo, non basta: rende davvero quando fa parte di un <a href="insights/hotel-web-marketing.html">piano di marketing online per l'hotel</a>, insieme a SEO, GEO e reputazione.</p>''',
        [("Design su misura", "Un'immagine coerente con la tua struttura, con foto protagoniste e una navigazione chiara da smartphone."),
         ("Velocità e prestazioni", "Pagine che si caricano in un istante e superano i Core Web Vitals di Google."),
         ("Prenotazioni dirette", "Integrazione con il booking engine e chiamate all'azione pensate per ridurre gli abbandoni."),
         ("SEO e GEO integrate", "Struttura, dati strutturati, sitemap e contenuti pronti per Google e per i motori AI.")],
        "Siti web per hotel veloci e ottimizzati SEO | Octoseo",
        "Siti web per hotel, resort e strutture ricettive: veloci, eleganti, ottimizzati per Google e collegati al booking engine.")


FAQ_REPUTATION = [
    ("Che differenza c'è tra web reputation e brand reputation di un hotel?",
     "La web reputation riguarda ciò che si trova online sulla struttura. La brand reputation è la percezione complessiva del nome dell'hotel, dentro e fuori dal web."),
    ("Si può cancellare una recensione negativa?",
     "Non perché è negativa. Si può segnalare alla piattaforma se viola le regole o la legge, per esempio perché è falsa. Negli altri casi conviene rispondere bene."),
    ("Posso offrire uno sconto in cambio di una recensione?",
     "È meglio evitarlo. La legge 34/2026 richiede recensioni spontanee, non legate a sconti o altri vantaggi. Puoi invece invitare tutti gli ospiti a lasciare un parere sincero."),
    ("Le recensioni incidono sulla posizione su Google?",
     "Per i risultati locali e su Maps Google indica anche numero e punteggio delle recensioni tra i fattori che possono contare, insieme a pertinenza e distanza."),
    ("Quanto tempo serve per migliorare la reputazione online?",
     "Scheda Google e informazioni sul sito si possono sistemare subito. Voto medio e percezione cambiano più lentamente, perché dipendono dalle nuove recensioni."),
    ("La reputazione conta anche per ChatGPT e Gemini?",
     "Sì, può contare. Gli assistenti si basano su ciò che trovano online, quindi informazioni chiare e coerenti li aiutano a descrivere bene la struttura."),
]


def reputation_chart():
    """Schema: le fonti online formano la reputazione, che porta alla scelta dell'ospite."""
    boxes = [(10, 10, "Google e Maps"), (250, 10, "Portali"), (10, 88, "Sito ufficiale"), (250, 88, "Assistenti AI")]
    out = ['<path d="M240 38 V200" class="sm-line"/>', '<path d="M240 264 V318" class="sm-line"/>']
    for x, y, t in boxes:
        x2 = 230 if x < 200 else 250
        out.append(f'<path d="M{x2} {y + 28} H240" class="sm-line"/>')
        out.append(f'<rect x="{x}" y="{y}" width="220" height="56" rx="6" class="sm-leaf"/><text x="{x + 110}" y="{y + 35}" class="sm-lt rep-t">{t}</text>')
    out.append('<rect x="70" y="200" width="340" height="64" rx="6" class="sm-root"/><text x="240" y="239" class="sm-root-t rep-t">La reputazione dell\'hotel</text>')
    out.append('<path d="M230 308 L240 320 L250 308" class="sm-line" style="stroke-dasharray:none"/>')
    out.append('<rect x="70" y="324" width="340" height="56" rx="6" class="sm-node"/><text x="240" y="359" class="sm-t rep-t">La scelta dell\'ospite</text>')
    return f'''<figure class="chart reveal">
<svg viewBox="0 0 480 390" role="img" aria-label="Schema: Google e Maps, portali, sito ufficiale e assistenti AI formano insieme la reputazione dell'hotel, che orienta la scelta dell'ospite.">
{"".join(out)}
</svg>
<figcaption>Quattro fonti, una sola impressione: l'ospite le confronta prima di scegliere dove prenotare.</figcaption>
</figure>'''


def web_reputation():
    title = "Web reputation per hotel: servizi e consulenza | Octoseo"
    desc = "Web reputation per hotel: analisi, recensioni, scheda Google e sito ufficiale per rafforzare la brand reputation e le prenotazioni dirette."
    servizi = [
        ("Analisi della reputazione", "Leggiamo recensioni, schede e risultati di ricerca sul nome della struttura per trovare i temi che tornano più spesso."),
        ("Scheda Google", "Controlliamo categorie, foto, servizi e informazioni, e la teniamo coerente con il sito."),
        ("Sito ufficiale", 'Portiamo nelle pagine i punti di forza che gli ospiti citano davvero. Se serve, partiamo da un <a href="sviluppo-siti-web.html">nuovo sito per l\'hotel</a>.'),
        ("Presenza nelle risposte AI", 'Verifichiamo come gli assistenti descrivono la struttura e lavoriamo sulle fonti con una <a href="consulenza-seo-geo.html">consulenza SEO e GEO</a>.'),
    ]
    cards = "".join(f'<div class="value reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in servizi)
    steps = [
        ("Analisi", "Guardiamo insieme come appare oggi la tua struttura."),
        ("Priorità", "Scegliamo i pochi interventi che contano di più."),
        ("Interventi", "Lavoriamo su scheda Google, sito e contenuti."),
        ("Verifica", "Controlliamo nel tempo voti, temi ricorrenti e ricerche sul nome dell'hotel."),
    ]
    body = f'''<section class="page-hero photo-hero">
<picture><source type="image/webp" srcset="assets/img/hero-strutture-cameriere.webp"><img class="hero-bg" src="assets/img/hero-strutture-cameriere.jpg" alt="Cameriere con guanti bianchi che serve la colazione in hotel" width="1920" height="1080" fetchpriority="high"></picture>
<div class="wrap">
<nav class="breadcrumb" aria-label="Percorso"><a href="index.html">Home</a> / Servizi</nav>
<span class="kicker">Web reputation per hotel</span>
<h1>Web reputation per hotel: dalla fiducia alla <em>prenotazione</em>.</h1>
<p class="lead">Prima di prenotare, un ospite legge cosa dicono gli altri. Ti aiutiamo a capire come viene percepita la tua struttura online e a migliorare ciò che Google, i portali e gli assistenti AI raccontano di te.</p>
<p><a class="btn" href="#contatti">Richiedi un'analisi gratuita <span class="arr">→</span></a></p>
</div>
</section>
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">La definizione</span><h2>Che cos'è la web reputation di un <em>hotel</em>.</h2></div>
<div class="reveal">
<p class="lead">La <strong>web reputation per hotel</strong> è l'immagine che una persona si fa della tua struttura leggendo ciò che trova online: recensioni, foto, risposte della direzione, scheda Google, portali, social e sito ufficiale.</p>
<p>La <strong>brand reputation</strong> è più ampia e comprende anche il passaparola e l'esperienza vissuta in hotel. Le due cose si alimentano a vicenda: un buon soggiorno genera buone recensioni, e buone recensioni portano nuovi ospiti. Ne parliamo nell'approfondimento su <a href="insights/sito-hotel-brand-reputation.html">sito ufficiale e forza del brand</a>.</p>
</div>
</div>
</section>
<section class="chart-section">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Le fonti</span><h2>Dove si forma la reputazione della tua <em>struttura</em>.</h2></div></div>
<div class="example">
<div class="reveal prose-sm">
<ul>
<li><strong>Google e Maps:</strong> voto, recensioni e foto compaiono spesso già cercando il nome dell'hotel.</li>
<li><strong>Booking.com, TripAdvisor e gli altri portali:</strong> qui l'ospite ti confronta con le strutture vicine.</li>
<li><strong>Sito ufficiale:</strong> è l'unico spazio che controlli tu, e deve confermare ciò che di buono si legge altrove.</li>
<li><strong>Assistenti AI:</strong> ChatGPT, Gemini e le AI Overview riassumono in poche righe quello che il web dice di te.</li>
</ul>
</div>
<div class="example-visual">{reputation_chart()}</div>
</div>
</div>
</section>
<section id="servizi">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Il servizio</span><h2>Cosa facciamo per la reputazione del tuo <em>hotel</em>.</h2></div></div>
<div class="values">{cards}</div>
</div>
</section>
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">In pratica</span><h2>Come rispondere a una recensione <em>negativa</em>.</h2></div>
<div class="reveal prose-sm">
<p class="lead">Una risposta non serve solo a chi ha scritto: la leggono soprattutto gli ospiti che stanno ancora scegliendo.</p>
<ol>
<li>Ringrazia e riconosci il problema concreto, senza formule copiate.</li>
<li>Spiega che cosa è successo o che cosa hai cambiato, in poche righe.</li>
<li>Proponi un contatto diretto per i dettagli, senza pubblicare dati dell'ospite.</li>
<li>Segnala il tema a chi può risolverlo: se torna tre volte, non è più un caso.</li>
</ol>
</div>
</div>
</section>
<section class="chart-section">
<div class="wrap split-text">
<div class="reveal"><span class="kicker">Trasparenza</span><h2>Recensioni: cosa non <em>facciamo</em>.</h2></div>
<div class="reveal">
<p class="lead">Non compriamo recensioni, non le scriviamo al posto degli ospiti e non promettiamo di cancellare quelle negative.</p>
<p>In Italia la legge 34/2026 considera lecite le recensioni spontanee, scritte da chi ha usato davvero il servizio ed entro 30 giorni dall'esperienza. Il modo più solido per averne di buone è chiederle a tutti gli ospiti, al momento giusto.</p>
</div>
</div>
</section>
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">Una sola strategia</span><h2>Reputation e web marketing per hotel lavorano <em>insieme</em>.</h2></div>
<div class="reveal">
<p class="lead">Puoi investire in campagne, SEO e social, ma se chi arriva trova recensioni senza risposta e un sito trascurato, una parte di quel lavoro si perde.</p>
<p>Per questo la reputazione va inserita in un piano di <a href="insights/hotel-web-marketing.html">web marketing per hotel</a>, insieme a visibilità e prenotazioni dirette.</p>
<p>Le priorità cambiano con la struttura: un <a href="per-hotel.html">hotel di città</a> viene scelto spesso per posizione e servizi, un resort per l'esperienza.</p>
</div>
</div>
</section>
<section>
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Come procediamo</span><h2>Da dove si <em>parte</em>.</h2></div></div>
<div class="steps">{steps_block(steps)}</div>
</div>
</section>
{faq_block(FAQ_REPUTATION)}
{contact_section("", heading=False).replace('Raccontaci il tuo <em>progetto</em>.', 'Scopri cosa si dice online del tuo <em>hotel</em>.')}'''
    service = service_node("Web reputation per hotel", desc)
    service.update({
        "alternateName": "Gestione della brand reputation per hotel",
        "url": "{{URL}}", "mainEntityOfPage": {"@id": "{{URL}}#webpage"},
        "image": "{{BASE}}assets/img/hero-strutture-cameriere.jpg",
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servizi di web reputation per hotel", "itemListElement": [
            {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "description": re.sub(r"<[^>]+>", "", d)}}
            for t, d in servizi]}})
    return page(title=title, desc=desc, body=body, current="web-reputation-hotel",
                crumbs=[("Web reputation per hotel", "web-reputation-hotel.html")],
                extra_head='<meta property="og:image" content="{{BASE}}assets/img/hero-strutture-cameriere.jpg">\n',
                page_extra={"mainEntity": {"@id": "{{URL}}#service"},
                            "breadcrumb": {"@id": "{{URL}}#breadcrumb"},
                            "primaryImageOfPage": {"@type": "ImageObject", "url": "{{BASE}}assets/img/hero-strutture-cameriere.jpg", "width": 1920, "height": 1080}},
                jsonld=[service, faq_ld(FAQ_REPUTATION)])


def servizi_redirect():
    return '''<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>Servizi · Octoseo</title>
<meta http-equiv="refresh" content="0; url=consulenza-seo-geo.html">
<link rel="canonical" href="{{BASE}}consulenza-seo-geo.html"></head>
<body><p>Questa pagina è stata spostata: <a href="consulenza-seo-geo.html">vai ai servizi</a>.</p></body></html>
'''



# ---------------------------------------------------------------- pagine "Per chi lavoriamo"
AUDIENCE = [
    {
        "slug": "per-hotel", "name": "Hotel", "hero": "hero-hotel-campanello", "hero_alt": "Campanello dorato sul bancone della reception di un hotel",
        "meta_title": "SEO per hotel: più prenotazioni dirette | Octoseo",
        "meta_desc": "SEO e GEO per hotel di città, business e boutique: visibilità su Google, Maps e AI per aumentare le prenotazioni dirette e ridurre le commissioni OTA.",
        "title": "Visibilità e prenotazioni dirette per il tuo <em>hotel</em>.",
        "lead": "Hotel di città, business, boutique e family: strategie SEO e GEO per farti trovare dagli ospiti giusti, prima delle OTA.",
        "intro_h": "Ogni notte venduta dal sito è una <em>commissione</em> in meno.",
        "intro": """<p class="lead">Per un hotel la concorrenza non è solo la struttura accanto: sono soprattutto i grandi portali, che si posizionano sopra il sito ufficiale anche per il nome dell'hotel.</p>
<p>Chi viaggia per lavoro cerca vicinanza a centri congressi, stazioni e aziende; chi viaggia per piacere cerca posizione, servizi e atmosfera. Lavoriamo su entrambe le ricerche, su Google, su Google Maps e nelle risposte degli assistenti AI, perché il tuo sito sia la prima scelta e la prenotazione arrivi direttamente a te.</p>
<p>Essere trovati però non basta: prima di prenotare l'ospite legge le recensioni. Per questo conviene anche <a href="web-reputation-hotel.html">gestire la reputazione online</a> della struttura.</p>
<p>Il risultato è una quota maggiore di prenotazioni dirette, un rapporto più diretto con l'ospite e meno dipendenza dalle commissioni. Se vuoi farti un'idea delle cifre in gioco, abbiamo raccolto un esempio pratico su <a href="insights/hotel-web-marketing.html#quanto-puo-far-guadagnare-il-marketing-online">quanto può rendere il marketing online di un hotel</a>.</p>""",
        "check_q": "Cosa valutare per il tuo <em>hotel</em>",
        "check_intro": "I punti che più incidono sulla visibilità di un hotel. Spunta quelli già curati e scopri dove intervenire.",
        "items": [
            ("Il sito ufficiale è primo per il nome dell'hotel", "Cercando il nome della struttura, il tuo sito compare prima di Booking, Expedia e degli altri portali."),
            ("Compari per \"hotel + città o zona\"", "Sei visibile nelle ricerche generiche come \"hotel centro Milano\" o \"hotel vicino alla stazione\"."),
            ("La scheda Google Business è curata", "Categoria corretta, foto recenti, servizi, orari della reception e link diretto al booking."),
            ("Le recensioni ricevono una risposta", "Rispondi con costanza a Google, TripAdvisor e portali: incide su posizionamento e scelta."),
            ("Ogni tipologia di camera ha la sua pagina", "Singola, doppia, suite: pagine con foto, servizi e testi originali, non solo una galleria."),
            ("Hai pagine per il viaggio d'affari", "Sale meeting, Wi-Fi, parcheggio, distanza da fiere e aziende: contenuti per chi viaggia per lavoro."),
            ("Il booking engine è veloce e integrato", "La prenotazione avviene senza passaggi inutili e si traccia in Analytics."),
            ("Il sito è tradotto per i mercati esteri", "Versioni in lingua con hreflang corretto per gli ospiti internazionali."),
            ("Racconti la destinazione", "Eventi, attrazioni e consigli nei dintorni portano visite da chi sta ancora scegliendo dove andare."),
            ("L'hotel viene citato dagli assistenti AI", "Chiedendo a ChatGPT o Gemini \"dove dormire a…\", la tua struttura compare tra i consigli."),
        ],
        "services": ["consulenza-seo-geo", "analisi-tecnica-seo-geo", "sviluppo-siti-web"],
    },
    {
        "slug": "per-resort", "name": "Resort", "hero": "hero-resort-piscina", "hero_alt": "Piscina di un resort con palme e cielo azzurro",
        "meta_title": "SEO e GEO per resort e villaggi | Octoseo",
        "meta_desc": "SEO e GEO per resort, villaggi e strutture di lusso: visibilità in Italia e all'estero per valorizzare servizi ed esperienze e aumentare le prenotazioni dirette.",
        "title": "Racconta il tuo <em>resort</em> a chi sogna la prossima vacanza.",
        "lead": "Resort, villaggi e strutture di lusso: visibilità in Italia e all'estero per esperienze, servizi e soggiorni di più notti.",
        "intro_h": "Chi sceglie un resort cerca un'<em>esperienza</em>, non solo una camera.",
        "intro": """<p class="lead">Il cliente di un resort prenota con largo anticipo, spesso dall'estero, e confronta a lungo: spa, piscine, ristoranti, attività, spiagge e servizi per famiglie o coppie.</p>
<p>Per questo la visibilità di un resort si costruisce sulle ricerche di ispirazione ("resort con spa in Toscana", "villaggio per famiglie in Sardegna") oltre che su quelle di marca. Lavoriamo su contenuti, struttura del sito e presenza internazionale perché il tuo resort venga trovato e consigliato, anche dagli assistenti AI che sempre più viaggiatori usano per pianificare.</p>
<p>L'obiettivo è attirare ospiti di qualità, aumentare i soggiorni prenotati direttamente e valorizzare i servizi che rendono unica la struttura.</p>""",
        "check_q": "Cosa valutare per il tuo <em>resort</em>",
        "check_intro": "I punti chiave per la visibilità di un resort. Spunta quelli già curati e scopri dove intervenire.",
        "items": [
            ("Ogni servizio ha una pagina dedicata", "Spa, piscine, ristoranti, kids club, sport: pagine ricche che si posizionano anche da sole."),
            ("Compari nelle ricerche di ispirazione", "\"Resort con spa\", \"resort sul mare\", \"villaggio per famiglie\" nella tua destinazione."),
            ("Il sito è curato in più lingue", "Versioni per i mercati principali, scritte per quel pubblico e non solo tradotte."),
            ("Foto e video sono protagonisti e leggeri", "Immagini emozionali ma ottimizzate, per non rallentare il sito da smartphone."),
            ("Le offerte stagionali sono indicizzate in tempo", "Pacchetti ed early booking pubblicati con anticipo e presenti nella sitemap."),
            ("Esistono contenuti per target diversi", "Pagine pensate per coppie, famiglie, wellness, sport o eventi e matrimoni."),
            ("I dati strutturati descrivono il resort", "Markup Resort o Hotel con servizi, valutazioni, prezzi e domande frequenti."),
            ("La reputazione online è gestita", "Recensioni monitorate e risposte su Google e sui portali di riferimento."),
            ("Sei presente su media e portali di viaggio", "Articoli, guide e menzioni su siti autorevoli rafforzano il brand per Google e per l'AI."),
            ("Misuri le prenotazioni per mercato", "Sai da quali paesi e canali arrivano le prenotazioni dirette dal sito."),
        ],
        "services": ["consulenza-seo-geo", "analisi-tecnica-seo-geo", "sviluppo-siti-web"],
    },
    {
        "slug": "per-strutture-ricettive", "name": "Strutture ricettive", "hero": "hero-strutture-cameriere", "hero_alt": "Cameriere con guanti bianchi che serve la colazione in camera",
        "meta_title": "SEO per B&B, agriturismi e case vacanza | Octoseo",
        "meta_desc": "SEO per B&B, agriturismi, residence e case vacanza: farsi trovare su Google Maps e nelle ricerche della zona e ridurre la dipendenza dai portali.",
        "title": "Più ospiti per la tua <em>struttura ricettiva</em>.",
        "lead": "B&B, agriturismi, residence, case vacanza e affittacamere: farsi trovare sulla mappa e ridurre la dipendenza dai portali.",
        "intro_h": "Piccola struttura, <em>grande</em> visibilità.",
        "intro": """<p class="lead">Per una struttura ricettiva indipendente i portali sono spesso l'unico canale di vendita, con commissioni che pesano su ogni prenotazione.</p>
<p>La buona notizia è che le ricerche locali premiano chi è curato e coerente: una scheda Google completa, recensioni gestite bene e un sito semplice ma veloce possono fare molto. Lavoriamo su queste basi, con un budget proporzionato, per farti comparire su Google Maps, nelle ricerche della zona e nelle risposte degli assistenti AI.</p>
<p>Così aumentano le richieste e le prenotazioni dirette, e gli ospiti che ti hanno già scelto possono tornare senza passare da un intermediario.</p>""",
        "check_q": "Cosa valutare per la tua <em>struttura</em>",
        "check_intro": "I punti essenziali per B&B, agriturismi, residence e case vacanza. Spunta quelli già curati.",
        "items": [
            ("Hai un sito ufficiale, non solo i portali", "Un sito tuo, anche semplice, è la base per le prenotazioni dirette."),
            ("La scheda Google Business è completa", "Categoria giusta, foto reali, servizi, posizione precisa e link al sito."),
            ("Compari su Google Maps nella tua zona", "Sei visibile quando qualcuno cerca \"B&B a…\" o \"agriturismo vicino a…\"."),
            ("Le recensioni sono tante e recenti", "Chiedi una recensione a ogni ospite e rispondi sempre, anche alle critiche."),
            ("Nome, indirizzo e telefono sono identici ovunque", "Gli stessi dati su sito, Google, portali e social rafforzano la fiducia."),
            ("Il sito si usa bene da smartphone", "Pagine veloci, numero cliccabile, WhatsApp e mappa sempre a portata di mano."),
            ("Puoi ricevere prenotazioni dirette", "Un booking engine, un modulo o un contatto immediato per prenotare senza portali."),
            ("Racconti cosa rende unica la struttura", "Colazione, prodotti tipici, animali ammessi, esperienze in zona: i dettagli che fanno scegliere."),
            ("Sei presente nelle guide locali", "Pro loco, consorzi turistici e portali della zona portano link e visibilità."),
            ("Gli assistenti AI conoscono la tua struttura", "Informazioni chiare e coerenti online aiutano ChatGPT e Gemini a consigliarti."),
        ],
        "services": ["consulenza-seo-geo", "risoluzione-problemi-visibilita", "sviluppo-siti-web"],
    },
]
AUDIENCE_RESULTS = [
    [0, "C'è molto margine: oggi la tua struttura rischia di lasciare gran parte delle prenotazioni ai portali."],
    [4, "Buone basi, ma alcuni punti importanti mancano: con pochi interventi mirati puoi crescere."],
    [7, "Ottimo lavoro! Una strategia SEO e GEO può consolidare i risultati e superare i concorrenti."],
    [10, "Complimenti, sei già molto avanti. Possiamo aiutarti a misurare e far crescere ancora le prenotazioni dirette."],
]


def audience_page(a):
    names = dict(SERVIZI)
    links = "".join(f'<a class="btn btn-ghost" href="{s}.html">{escape(names[s])} <span class="arr">→</span></a>' for s in a["services"])
    body = f'''<section class="page-hero photo-hero">
<picture><source type="image/webp" srcset="assets/img/{a["hero"]}.webp"><img class="hero-bg" src="assets/img/{a["hero"]}.jpg" alt="{escape(a["hero_alt"])}" width="1920" height="1080" fetchpriority="high"></picture>
<div class="wrap">
<nav class="breadcrumb" aria-label="Percorso"><a href="index.html">Home</a> / Per chi lavoriamo</nav>
<span class="kicker">{a["name"]}</span>
<h1>{a["title"]}</h1>
<p class="lead">{a["lead"]}</p>
</div>
</section>
<section>
<div class="wrap split-text">
<div class="reveal"><span class="kicker">Per {a["name"].lower()}</span><h2>{a["intro_h"]}</h2></div>
<div class="reveal">{a["intro"]}</div>
</div>
</section>
{checklist("punti", a["check_q"], a["check_intro"], a["items"], AUDIENCE_RESULTS)}
<section>
<div class="wrap center">
<span class="kicker reveal">I servizi più adatti</span>
<h2 class="reveal" style="font-size:clamp(2rem,3.8vw,3rem)">Da dove <em>partire</em>.</h2>
<div class="btn-row reveal">{links}</div>
</div>
</section>
{contact_section("", heading=False)}'''
    return page(title=a["meta_title"], desc=a["meta_desc"], body=body, current=a["slug"],
                crumbs=[(a["name"], f"{a['slug']}.html")],
                jsonld=service_node(f"SEO e GEO per {a['name'].lower()}", a["meta_desc"], audience=a["name"]))



def clean_path(path):
    """consulenza-seo-geo.html -> consulenza-seo-geo, insights/index.html -> insights/ (URL senza .html)."""
    if path.endswith("index.html"):
        return path[: -len("index.html")]
    if path.endswith(".html"):
        return path[: -len(".html")]
    return path


def page_url(rel):
    return BASE_URL + clean_path(rel)


def clean_urls(html):
    """Toglie .html da tutti i link interni (relativi e assoluti verso BASE_URL)."""
    def fix_rel(m):
        url = m.group(1)
        if re.match(r"(https?:|mailto:|tel:|#|data:|//)", url):
            return m.group(0)
        m2 = re.match(r"([^#?]*)([#?].*)?$", url)
        path, sep, rest = m2.group(1), "", m2.group(2) or ""
        path = clean_path(path)
        if path == "":
            path = "./"
        return f'href="{path}{sep}{rest}"'
    html = re.sub(r'href="([^"]*)"', fix_rel, html)
    return re.sub(re.escape(BASE_URL) + r'([\w/.-]*?)(?:index)?\.html', lambda m: BASE_URL + clean_path(m.group(0)[len(BASE_URL):]), html)


def write(rel, content, sitemap=None):
    """sitemap: priorità (0-1) per includere la pagina in sitemap.xml."""
    if rel.endswith(".html"):
        content = clean_urls(content.replace("{{URL}}", page_url(rel)).replace("{{BASE}}", BASE_URL))
        content = re.sub(r"\.(</em>)?</h([12])>", r'\1<span class="sq" aria-hidden="true"></span></h\2>', content)
    if sitemap is not None:
        SITEMAP.append((page_url(rel), sitemap))
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


def main():
    ASSET["css"] = fingerprint("css/style.css")
    ASSET["js"] = fingerprint("js/main.js")
    for name, (c1, c2, label) in PLACEHOLDERS.items():
        write(f"assets/img/{name}.svg", placeholder_svg(name, c1, c2, label))
    write("index.html", home(), sitemap=1.0)
    write("consulenza-seo-geo.html", consulenza(), sitemap=0.9)
    write("analisi-tecnica-seo-geo.html", analisi_tecnica(), sitemap=0.9)
    write("risoluzione-problemi-visibilita.html", risoluzione(), sitemap=0.8)
    write("sviluppo-siti-web.html", sviluppo(), sitemap=0.8)
    write("web-reputation-hotel.html", web_reputation(), sitemap=0.9)
    for a in AUDIENCE:
        write(f"{a['slug']}.html", audience_page(a), sitemap=0.8)
    write("chi-siamo.html", chi_siamo(), sitemap=0.6)
    write("contatti.html", contatti(), sitemap=0.6)
    write("privacy.html", privacy(), sitemap=0.2)
    write("insights/index.html", insights_index(), sitemap=0.7)
    for a in ARTICLES:
        write(f"insights/{a['slug']}.html", article(a), sitemap=0.6)
    write("404.html", not_found())
    today = date.today().isoformat()
    urls = "".join(f"  <url>\n    <loc>{escape(u)}</loc>\n    <lastmod>{today}</lastmod>\n    <priority>{pr:.1f}</priority>\n  </url>\n"
                   for u, pr in SITEMAP)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    # robots.txt: vale solo nella root del dominio (al passaggio su octoseo.it). Niente Disallow:
    # durante l'anteprima l'esclusione da Google è gestita dal meta noindex.
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /contatti.php\n\nSitemap: {BASE_URL}sitemap.xml\n")
    print("Sito generato in", OUT)


if __name__ == "__main__":
    main()
