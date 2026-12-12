# Octoseo – sito statico

I file del sito sono in `site/`. Ad ogni push su `main` il workflow
`.github/workflows/deploy.yml` li carica via SSH/rsync su SiteGround
(cartella `www/octoseo.it/public_html/new`, porta 18765).

Secrets richiesti (Settings > Secrets and variables > Actions):
`SFTP_HOST`, `SFTP_USER`, `SFTP_KEY` (chiave privata), `SFTP_PASSPHRASE` (opzionale).

Variabili opzionali: `REMOTE_PATH`, `SITE_URL`, `SFTP_PORT`.
