#!/usr/bin/env python3
"""Genera il sito statico Octoseo in site/newsite/.

Uso:  python3 tools/newsite/build.py
Header, footer e menu sono definiti una sola volta qui e applicati a tutte le pagine.
Gli articoli Insights stanno in articles.py.
"""
import glob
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
EMAIL = "info@octoseo.it"
WHATSAPP = "+39 366 3216046"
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
LOGO_MARK = (
    '<svg viewBox="0 0 48 48" aria-hidden="true" focusable="false">'
    '<circle cx="19.5" cy="19.5" r="13" fill="none" stroke="#e2603f" stroke-width="5"/>'
    '<path d="M29.5 29.5 42 42" stroke="#e2603f" stroke-width="5.5" stroke-linecap="round"/>'
    '</svg>'
)


def logo(root):
    return (f'<a class="logo" href="{root}index.html" aria-label="Octoseo, torna alla home">{LOGO_MARK}'
            '<span class="logo-text">octoseo<small>Visibilità per l’ospitalità</small></span></a>')


# ---------------------------------------------------------------- immagini provvisorie
PLACEHOLDERS = {
    # nome: (colore1, colore2, etichetta)
    "chi-siamo": ("#2b4a55", "#e7c9a8", "Chi siamo"),
    "insight-core": ("#1e3442", "#7fb2c4", "Insight"),
    "insight-geo": ("#352a49", "#e48a6c", "Insight"),
    "insight-speed": ("#17323a", "#e2603f", "Insight"),
    "insight-trust": ("#2c3d2f", "#c7b27e", "Insight"),
    "insight-tech": ("#22313d", "#8aa9c0", "Insight"),
    "insight-links": ("#3a2a26", "#d9926f", "Insight"),
    "insight-schema": ("#203a3a", "#9cc9b8", "Insight"),
    "insight-local": ("#2f4a3a", "#e0b878", "Insight"),
    "insight-cms": ("#2a2f45", "#a7b6e0", "Insight"),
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

SERVICES_SEO = [
    ("seo", "seo", "Consulenza SEO", "Una strategia su misura per posizionare il tuo sito sulle ricerche che contano davvero per il tuo business.",
     ["Analisi delle parole chiave e dell'intento di ricerca", "Piano editoriale e ottimizzazione dei contenuti", "Monitoraggio e report periodici"]),
    ("geo", "geo", "Consulenza GEO", "Rendiamo il tuo brand visibile nelle risposte di ChatGPT, Gemini, Claude, Perplexity e nelle AI Overview di Google.",
     ["Analisi della presenza del brand nelle risposte AI", "Contenuti strutturati per essere citati", "Strategia di reputazione e menzioni"]),
    ("analisi", "audit", "Analisi tecnica SEO e GEO", "Un audit completo di scansione, indicizzazione, Core Web Vitals, dati strutturati e leggibilità per i crawler AI.",
     ["Report con priorità di intervento", "Verifica di sitemap, robots e canonical", "Analisi delle prestazioni reali"]),
    ("visibilita", "fix", "Risoluzione problemi di visibilità", "Individuiamo e correggiamo le cause di cali di traffico, penalizzazioni o pagine che non si posizionano.",
     ["Diagnosi dopo un aggiornamento di Google", "Recupero di pagine e sezioni perse", "Piano di rilancio"]),
    ("tecnica", "tech", "Risoluzione problemi tecnici", "Redirect, errori di scansione, canonical, sitemap e migrazioni gestite senza perdere posizioni.",
     ["Mappe di redirect per migrazioni", "Correzione di errori 404 e catene di redirect", "Supporto agli sviluppatori"]),
]
SERVICES_WEB = [
    ("siti", "web", "Creazione siti web", "Siti vetrina e aziendali veloci, curati nel design e costruiti fin dall'inizio per essere trovati.",
     ["Design su misura e responsive", "Prestazioni ottimizzate", "SEO tecnica integrata"]),
    ("ecommerce", "shop", "Creazione e-commerce", "Negozi online con catalogo, pagamenti e schede prodotto ottimizzate per la ricerca.",
     ["Struttura di categorie pensata per la SEO", "Dati strutturati per i prodotti", "Integrazione pagamenti e spedizioni"]),
    ("app", "app", "Creazione app", "Web app e applicazioni mobile per digitalizzare servizi e processi.",
     ["Analisi dei requisiti", "Interfacce semplici e veloci", "Sviluppo e pubblicazione"]),
    ("assistenza", "help", "Risoluzione problemi web", "Interveniamo su siti lenti, errori e malfunzionamenti, anche su piattaforme esistenti.",
     ["Ottimizzazione della velocità", "Correzione di errori e bug", "Manutenzione e aggiornamenti"]),
]


# ---------------------------------------------------------------- layout
def nav(root, current):
    def cur(name):
        return ' aria-current="page"' if current == name else ""
    sub = "".join(f'<li><a href="{root}servizi.html#{a}">{escape(t)}</a></li>' for a, _, t, _, _ in SERVICES_SEO + SERVICES_WEB)
    return f'''<nav class="nav" id="menu" aria-label="Menu principale">
<ul>
<li class="has-sub"><button type="button" aria-expanded="false">Servizi</button><ul class="sub">{sub}</ul></li>
<li class="has-sub"><button type="button" aria-expanded="false">Per chi lavoriamo</button><ul class="sub">
<li><a href="{root}index.html#per-chi">Hotel</a></li><li><a href="{root}index.html#per-chi">Resort</a></li><li><a href="{root}index.html#per-chi">Strutture ricettive</a></li></ul></li>
<li><a href="{root}insights/index.html"{cur("insights")}>Insights</a></li>
<li><a href="{root}chi-siamo.html"{cur("chi")}>Chi siamo</a></li>
</ul>
<a class="btn" href="{root}contatti.html">Contattaci <span class="arr">→</span></a>
</nav>'''


def page(*, title, desc, body, root="", current="", light=True, jsonld=None):
    header_cls = "site-header light" if light else "site-header"
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n' if jsonld else ""
    year = date.today().year
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<!-- Sito in anteprima: togliere noindex al passaggio sul dominio principale -->
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#0f1d27">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<link rel="icon" href="{root}assets/img/favicon-lente.svg" type="image/svg+xml">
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
{logo(root)}
<p>SEO, GEO e siti web veloci per hotel e strutture ricettive: portiamo la tua struttura dove gli ospiti la cercano, su Google e nelle risposte dell'intelligenza artificiale.</p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p><a href="https://wa.me/{WHATSAPP.replace("+", "").replace(" ", "")}" target="_blank" rel="noopener">WhatsApp {WHATSAPP}</a></p>
</div>
<div><h4>Servizi</h4><ul>
<li><a href="{root}servizi.html#seo">Consulenza SEO</a></li>
<li><a href="{root}servizi.html#geo">Consulenza GEO</a></li>
<li><a href="{root}servizi.html#analisi">Analisi tecnica</a></li>
<li><a href="{root}servizi.html#siti">Siti web</a></li>
<li><a href="{root}servizi.html#ecommerce">E-commerce</a></li>
</ul></div>
<div><h4>Octoseo</h4><ul>
<li><a href="{root}chi-siamo.html">Chi siamo</a></li>
<li><a href="{root}insights/index.html">Insights</a></li>
<li><a href="{root}contatti.html">Contatti</a></li>
</ul></div>
<div><h4>Inizia ora</h4><ul>
<li><a href="{root}contatti.html">Analisi gratuita del sito</a></li>
<li><a href="mailto:{EMAIL}">Scrivici</a></li>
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
<a class="card-img" href="{href}" tabindex="-1" aria-hidden="true">{img(root, a["img"])}</a>
<div class="card-body">
<div class="meta">{it_date(a["date"])} · {read_time(a["body"])} min</div>
<h3><a href="{href}">{escape(a["title"])}</a></h3>
<p>{escape(a["excerpt"])}</p>
<a class="link-arrow" href="{href}">Leggi l'articolo <span>→</span></a>
</div>
</article>'''


def contact_section(root, heading=True):
    opts = "".join(f"<option>{escape(t)}</option>" for _, _, t, _, _ in SERVICES_SEO + SERVICES_WEB)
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
def home():
    r = ""
    svc_cards = [
        (("servizio-seo-lente", "Mano che regge una lente davanti alle montagne"), "SEO per hotel", "Posizioniamo la tua struttura sulle ricerche dei viaggiatori, su Google e su Google Maps, per aumentare le prenotazioni dirette.", "seo"),
        (("servizio-geo-mano", "Mano robotica blu"), "GEO per il turismo", "Facciamo consigliare il tuo hotel da ChatGPT, Gemini, Perplexity e dalle AI Overview quando gli ospiti pianificano un viaggio.", "geo"),
        (("servizio-web-codice", "Codice di un sito web"), "Siti web per hotel", "Siti veloci ed eleganti, collegati al booking engine e pensati per trasformare le visite in prenotazioni.", "siti"),
    ]
    svc_html = "".join(f'''<article class="card reveal">
<div class="card-img">{photo(r, *im, w=1200, h=900)}</div>
<div class="card-body"><h3>{t}</h3><p>{d}</p><a class="link-arrow" href="servizi.html#{a}">Scopri di più <span>→</span></a></div>
</article>''' for im, t, d, a in svc_cards)
    aud = [
        (("per-chi-hotel-campanello", "Campanello della reception di un hotel", "50% 100%"), "Hotel", "Hotel di città, business e boutique: più visibilità sulle ricerche della destinazione e più prenotazioni dirette."),
        (("per-chi-resort-piscina", "Piscina di un resort con palme", "50% 50%"), "Resort", "Resort e strutture di lusso: raccontiamo esperienze e servizi agli ospiti giusti, in Italia e all'estero."),
        (("per-chi-strutture-cameriere", "Cameriere con guanti bianchi che serve la colazione", "50% 100%"), "Strutture ricettive", "B&amp;B, agriturismi, residence e case vacanza: farsi trovare sulla mappa e ridurre la dipendenza dalle OTA."),
    ]
    aud_html = "".join(f'''<article class="card reveal">
<div class="card-img">{photo(r, *im)}</div>
<div class="card-body"><h3>{t}</h3><p>{d}</p><a class="link-arrow" href="contatti.html">Parliamone <span>→</span></a></div>
</article>''' for im, t, d in aud)
    steps = [
        ("Analisi", "Studiamo la tua struttura, la destinazione, i competitor e come ti vedono oggi Google e gli assistenti AI."),
        ("Strategia", "Definiamo obiettivi di visibilità e di prenotazioni dirette, con priorità e tempi chiari."),
        ("Ottimizzazione", "Interveniamo su sito, contenuti, scheda Google e recensioni, partendo da ciò che rende di più."),
        ("Misurazione", "Monitoriamo traffico e prenotazioni, condividiamo report chiari e miglioriamo stagione dopo stagione."),
    ]
    steps_html = "".join(f'<div class="step reveal"><div class="num">0{i}</div><h3>{t}</h3><p>{d}</p></div>'
                         for i, (t, d) in enumerate(steps, 1))
    body = f'''<section class="hero hero-photo">
<picture>
<source type="image/webp" srcset="assets/img/hero-tramonto-1200.webp 1200w, assets/img/hero-tramonto-2400.webp 2400w" sizes="100vw">
<img class="hero-bg" src="assets/img/hero-tramonto-2400.jpg" alt="" width="2400" height="1694" fetchpriority="high">
</picture>
<div class="wrap">
<span class="kicker" style="color:#9fd6d1">SEO · GEO · Siti web per hotel</span>
<h1>Porta il tuo hotel <em>dove gli ospiti</em> lo cercano: su Google e nelle risposte dell'AI.</h1>
<a class="btn" href="servizi.html">Aumenta le prenotazioni dirette <span class="arr">→</span></a>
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

<section>
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">Servizi</span><h2>Tutto ciò che serve per riempire le <em>camere</em>.</h2></div>
<a class="btn btn-ghost" href="servizi.html">Tutti i servizi <span class="arr">→</span></a></div>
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
<a class="btn" href="servizi.html#siti">Scopri come lavoriamo <span class="arr">→</span></a>
</div>
<div class="speed" aria-hidden="true"></div>
</section>

{contact_section(r)}'''
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "Octoseo",
          "url": "https://octoseo.it/", "email": EMAIL,
          "description": "Agenzia specializzata in SEO, GEO e siti web per hotel e strutture ricettive."}
    return page(title="Octoseo · SEO, GEO e siti web per hotel e strutture ricettive",
                desc="Octoseo aiuta hotel, resort e strutture ricettive a farsi trovare su Google e nelle risposte dell'AI, con più prenotazioni dirette.",
                body=body, light=False, jsonld=ld)


def svc_block(items):
    out = []
    for a, ico, t, d, bullets in items:
        li = "".join(f"<li>{escape(b)}</li>" for b in bullets)
        out.append(f'<article class="svc reveal" id="{a}"><div class="ico">{ICONS[ico]}</div><div><h3>{escape(t)}</h3><p>{escape(d)}</p><ul>{li}</ul></div></article>')
    return "".join(out)


def servizi():
    body = f'''<section class="page-hero">
<div class="wrap">
<span class="kicker">Servizi</span>
<h1>Visibilità su Google, nell'AI e su <em>siti costruiti bene</em>.</h1>
<p class="lead">Consulenza, analisi e sviluppo: un unico partner per farti trovare dai clienti giusti.</p>
</div>
</section>
<section>
<div class="wrap">
<div class="svc-group"><h2 class="reveal">SEO <em>&amp;</em> GEO</h2><div class="svc-list">{svc_block(SERVICES_SEO)}</div></div>
<div class="svc-group"><h2 class="reveal">Web <em>&amp;</em> sviluppo</h2><div class="svc-list">{svc_block(SERVICES_WEB)}</div></div>
<div class="free reveal">
<div><h2>Analisi preliminare gratuita</h2><p>Ti diciamo come ti vedono oggi Google e gli assistenti AI, e da dove partire.</p></div>
<a class="btn" href="contatti.html">Richiedila ora <span class="arr">→</span></a>
</div>
</div>
</section>'''
    return page(title="Servizi · Octoseo", desc="Consulenza SEO e GEO, analisi tecnica, creazione di siti web, e-commerce e app.",
                body=body, current="servizi")


def chi_siamo():
    values = [
        ("Trasparenza", "Obiettivi chiari, report comprensibili e nessuna promessa impossibile. Sai sempre cosa facciamo e perché."),
        ("Dati prima delle opinioni", "Ogni scelta parte dall'analisi: Search Console, comportamento degli utenti, concorrenza e risposte dei motori AI."),
        ("Velocità", "Crediamo che un sito veloce sia la base di tutto: per gli utenti, per Google e per le conversioni."),
        ("Aggiornamento continuo", "La ricerca cambia ogni mese. Studiamo, testiamo e condividiamo ciò che impariamo negli Insights."),
    ]
    vals = "".join(f'<div class="value reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in values)
    body = f'''<section class="page-hero">
<div class="wrap">
<span class="kicker">Chi siamo</span>
<h1>Portiamo il tuo brand <em>dove conta</em>.</h1>
<p class="lead">Un team specializzato in visibilità digitale: SEO, GEO e sviluppo web.</p>
</div>
</section>
<section>
<div class="wrap split">
<div class="reveal">
<span class="kicker">La nostra storia</span>
<h2>Nati per rendere le aziende <em>visibili</em>.</h2>
<p class="lead">Octoseo nasce con un'idea semplice: un'azienda vale quanto la sua capacità di farsi trovare.</p>
<p>Oggi i clienti cercano su Google, chiedono consiglio agli assistenti di intelligenza artificiale e scelgono in pochi secondi. Per questo uniamo competenze SEO, la nuova disciplina della GEO e lo sviluppo di siti veloci in un unico percorso, seguito dall'inizio alla fine.</p>
<p>Lavoriamo con aziende, e-commerce e attività locali che vogliono crescere online in modo misurabile e duraturo.</p>
</div>
<div class="img reveal">{img("", "chi-siamo", "", w=800, h=1000)}</div>
</div>
</section>
<section style="padding-top:0">
<div class="wrap">
<div class="section-head reveal"><div><span class="kicker">I nostri valori</span><h2>Come <em>lavoriamo</em>.</h2></div></div>
<div class="values">{vals}</div>
</div>
</section>
<section class="band">
<div class="wrap reveal">
<h2>Pronto a farti <em>trovare</em>?</h2>
<p>Inizia con un'analisi preliminare gratuita del tuo sito.</p>
<a class="btn" href="contatti.html">Contattaci <span class="arr">→</span></a>
</div>
<div class="speed" aria-hidden="true"></div>
</section>'''
    return page(title="Chi siamo · Octoseo", desc="Octoseo: agenzia specializzata in SEO, GEO e siti web veloci.", body=body, current="chi")


def contatti():
    body = f'''<div style="height:var(--header-h);background:var(--ink)"></div>
{contact_section("", heading=False)}'''
    return page(title="Contatti · Octoseo", desc="Contatta Octoseo per una consulenza SEO, GEO o per un nuovo sito web. Analisi preliminare gratuita.",
                body=body, current="contatti")


def privacy():
    body = f'''<section class="article-hero"><div class="narrow"><h1>Privacy policy</h1>
<p class="meta">Testo provvisorio</p></div></section>
<section style="padding-top:0"><div class="narrow prose">
<p>Questa pagina conterrà l'informativa sul trattamento dei dati personali ai sensi del Regolamento UE 2016/679 (GDPR).</p>
<p>Il sito non utilizza cookie di profilazione né strumenti di tracciamento. I font sono ospitati direttamente sul server, senza collegamenti a servizi esterni.</p>
<p>I dati inviati tramite il modulo di contatto vengono usati solo per rispondere alla richiesta. Per informazioni: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
</div></section>'''
    return page(title="Privacy policy · Octoseo", desc="Informativa privacy di Octoseo.", body=body)


def insights_index():
    r = "../"
    arts = sorted(ARTICLES, key=lambda a: a["date"], reverse=True)
    f = arts[0]
    href = f"{f['slug']}.html"
    featured = f'''<article class="featured reveal">
<a class="card-img" href="{href}" tabindex="-1" aria-hidden="true">{img(r, f["img"], eager=True)}</a>
<div class="card-body post-card"><div class="meta">In evidenza · {it_date(f["date"])}</div>
<h3><a href="{href}">{escape(f["title"])}</a></h3><p>{escape(f["excerpt"])}</p>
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
    return page(title="Insights · Octoseo", desc="Articoli e guide su SEO, GEO, Core Web Vitals, link building e siti web.",
                body=body, root=r, current="insights")


def article(a):
    r = "../"
    others = [o for o in sorted(ARTICLES, key=lambda x: x["date"], reverse=True) if o["slug"] != a["slug"]][:3]
    rel = "".join(post_card(o, r).replace(f'href="{r}insights/', 'href="') for o in others)
    body = f'''<section class="article-hero">
<div class="narrow">
<nav class="breadcrumb" aria-label="Percorso"><a href="../index.html">Home</a> / <a href="index.html">Insights</a></nav>
<h1>{escape(a["title"])}</h1>
<p class="meta">{it_date(a["date"])} · {read_time(a["body"])} min di lettura · Octoseo</p>
</div>
</section>
<div class="wrap"><div class="article-cover">{img(r, a["img"], "", eager=True)}</div></div>
<article class="narrow prose">
{a["body"].strip()}
<div class="article-cta">
<h3>Vuoi capire come sta andando il tuo sito?</h3>
<p>Richiedi un'analisi preliminare gratuita: ti diciamo da dove partire.</p>
<a class="btn" href="../contatti.html">Richiedi l'analisi <span class="arr">→</span></a>
</div>
</article>
<section>
<div class="wrap">
<div class="section-head"><div><span class="kicker">Continua a leggere</span><h2>Altri <em>insights</em></h2></div></div>
<div class="cards insights-grid">{rel}</div>
</div>
</section>'''
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": a["title"],
          "datePublished": a["date"], "author": {"@type": "Organization", "name": "Octoseo"},
          "publisher": {"@type": "Organization", "name": "Octoseo"}, "description": a["excerpt"]}
    return page(title=f"{a['title']} · Octoseo", desc=a["excerpt"], body=body, root=r, current="insights", jsonld=ld)


def write(rel, content):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


def main():
    ASSET["css"] = fingerprint("css/style.css")
    ASSET["js"] = fingerprint("js/main.js")
    for name, (c1, c2, label) in PLACEHOLDERS.items():
        write(f"assets/img/{name}.svg", placeholder_svg(name, c1, c2, label))
    write("assets/img/favicon-lente.svg",
          LOGO_MARK.replace('aria-hidden="true" focusable="false"', 'xmlns="http://www.w3.org/2000/svg"'))
    write("index.html", home())
    write("servizi.html", servizi())
    write("chi-siamo.html", chi_siamo())
    write("contatti.html", contatti())
    write("privacy.html", privacy())
    write("insights/index.html", insights_index())
    for a in ARTICLES:
        write(f"insights/{a['slug']}.html", article(a))
    print("Sito generato in", OUT)


if __name__ == "__main__":
    main()
