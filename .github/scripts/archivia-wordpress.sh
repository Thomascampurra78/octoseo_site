#!/bin/bash
# Eseguito sul server SiteGround dal workflow di deploy.
# Se nella root del sito c'e' ancora WordPress, sposta (NON cancella) tutto il contenuto
# in ~/backup-wordpress-<data>/ fuori dal sito pubblico e salva un dump del database.
# Il database resta comunque intatto sul server.
set -e
ROOT="$1"
cd "$ROOT"

if [ ! -f wp-config.php ] && [ ! -d wp-admin ]; then
  echo "Nessun WordPress nella root: archiviazione non necessaria"
  exit 0
fi

TS=$(date +%Y%m%d-%H%M%S)
B="$HOME/backup-wordpress-$TS"
mkdir -p "$B/public_html"
echo "::notice::Contenuto della root prima della migrazione: $(ls -A | tr '\n' ' ')"

# Dump del database (best effort)
cfg=wp-config.php
get() {
  # estrae il valore di define('NOME', 'valore') da wp-config.php
  grep -E "define\(\s*['\"]$1['\"]" "$cfg" | head -1 | sed -E "s/.*define\(\s*['\"]$1['\"]\s*,\s*['\"]([^'\"]*)['\"].*/\1/"
}
if [ -f "$cfg" ] && command -v mysqldump >/dev/null 2>&1; then
  DBN=$(get DB_NAME); DBU=$(get DB_USER); DBH=$(get DB_HOST)
  if MYSQL_PWD="$(get DB_PASSWORD)" mysqldump --no-tablespaces --single-transaction -h "${DBH:-localhost}" -u "$DBU" "$DBN" 2>/dev/null | gzip > "$B/database.sql.gz" \
     && [ "$(gzip -dc "$B/database.sql.gz" | head -c 100 | wc -c)" -gt 0 ]; then
    echo "::notice::Dump del database salvato in $B/database.sql.gz ($(du -h "$B/database.sql.gz" | cut -f1))"
  else
    echo "::warning::Dump del database non riuscito: il database resta comunque intatto sul server"
  fi
else
  echo "::warning::mysqldump non disponibile: il database resta comunque intatto sul server"
fi

# Sposta tutto tranne .well-known (certificati SSL)
find . -mindepth 1 -maxdepth 1 ! -name '.well-known' -exec mv -t "$B/public_html/" {} +

# Ripristina eventuali file di verifica (Google Search Console, Bing)
for f in "$B"/public_html/google*.html "$B"/public_html/BingSiteAuth.xml; do
  if [ -f "$f" ]; then cp "$f" .; fi
done

echo "::notice::Vecchio sito archiviato in $B ($(du -sh "$B/public_html" | cut -f1))"
