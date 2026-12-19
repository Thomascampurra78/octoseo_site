# Nuovo sito Octoseo

Il sito statico sta in `site/newsite/` e viene pubblicato nella root di https://octoseo.it/ a ogni push su `main` (URL senza .html, gestiti da `.htaccess`).

- Header, footer, menu e pagine: `build.py`. Articoli Insights: `articles.py`.
- Dopo una modifica: `python3 tools/newsite/build.py`, poi commit e push.
- CSS e JS si modificano direttamente in `site/newsite/assets/`.
- Immagini provvisorie: `site/newsite/assets/img/*.svg` (generate da `build.py`). Per usare foto vere, mettere ad esempio `hero.jpg` nella stessa cartella e cambiare l'estensione nella funzione `img()` o nel nome usato.
- Le pagine hanno `noindex`: va tolto quando il sito passa sul dominio principale.
- CSS e JS vengono copiati con un hash nel nome (es. style.c937752c.css) a ogni build: dopo aver modificato style.css o main.js bisogna rilanciare build.py. Per le immagini nuove usare sempre un nome file nuovo (cache SiteGround).
- SEO: `BASE_URL` e `INDEXABLE` in testa a build.py. Al passaggio su octoseo.it: BASE_URL = "https://octoseo.it/", INDEXABLE = True, ErrorDocument in .htaccess = /404.html, e robots.txt/sitemap.xml finiscono nella root del dominio. Ogni pagina ha canonical autoreferenziale e JSON-LD (@graph) generati automaticamente.
