# Articoli della sezione Insights (testi riscritti, in HTML semplice).
# Per aggiungere un articolo: copia un blocco, cambia slug/titolo/data/testo e rilancia build.py.

ARTICLES = [
{
"slug": "aggiornamento-algoritmo-core-google",
"title": "Google aggiorna l'algoritmo core: come proteggere il tuo sito",
"date": "2025-05-28",
"img": "insight-core",
"excerpt": "Gli aggiornamenti core cambiano il modo in cui Google valuta le pagine. Ecco cosa succede davvero e come rendere il sito più solido a ogni rilascio.",
"body": """
<p>Più volte l'anno Google rilascia un <strong>aggiornamento core</strong>: una revisione profonda dei sistemi che decidono quali pagine mostrare per prime. Non si tratta di penalizzazioni mirate, ma di una nuova taratura di ciò che Google considera "il risultato più utile". Per alcuni siti significa crescita, per altri un calo improvviso di traffico.</p>
<h2>Cosa cambia con un core update</h2>
<p>Un core update non colpisce un singolo errore tecnico. Rivaluta il sito nel suo insieme: qualità dei contenuti, coerenza con l'intento di ricerca, esperienza utente e affidabilità del brand. Se il traffico scende, di solito non c'è nulla di "rotto": semplicemente altri contenuti sono stati giudicati più utili dei tuoi.</p>
<h2>Come capire se sei stato colpito</h2>
<ul>
<li>Confronta in Search Console le due settimane prima e dopo la data del rilascio.</li>
<li>Isola le pagine e le query che hanno perso più clic e posizioni.</li>
<li>Osserva chi ti ha superato: che tipo di contenuto offre, con quale profondità e formato?</li>
</ul>
<h2>Le azioni che funzionano davvero</h2>
<h3>1. Rivedi i contenuti con occhio critico</h3>
<p>Chiediti se ogni pagina risponde in modo completo e originale alla domanda dell'utente. Accorpa articoli sovrapposti, aggiorna quelli datati, elimina le pagine sottili che non portano valore.</p>
<h3>2. Rafforza i segnali di esperienza e autorevolezza</h3>
<p>Autori riconoscibili, esempi concreti, dati proprietari, recensioni reali: sono tutti elementi che aiutano Google (e le persone) a fidarsi di te.</p>
<h3>3. Cura l'esperienza sulla pagina</h3>
<p>Velocità, pulizia grafica, assenza di pop-up invasivi e una struttura facile da leggere fanno parte della qualità percepita.</p>
<blockquote>Non esiste una "correzione rapida" dopo un core update: esiste un sito che diventa, nel tempo, la risposta migliore.</blockquote>
<h2>Quanto tempo serve per recuperare</h2>
<p>I miglioramenti vengono spesso riconosciuti con l'aggiornamento successivo, quindi parliamo di mesi. Per questo conviene lavorare in modo continuativo, non solo quando il traffico cala.</p>
"""},
{
"slug": "geo-generative-engine-optimization-guida",
"title": "GEO: come apparire nelle risposte AI di Google, ChatGPT e Perplexity",
"date": "2025-05-20",
"img": "insight-geo",
"excerpt": "La Generative Engine Optimization è la nuova frontiera della visibilità: farsi citare dagli assistenti AI quando i clienti cercano risposte.",
"body": """
<p>Sempre più persone non cercano più solo su Google: chiedono direttamente a <strong>ChatGPT, Gemini, Claude, Perplexity</strong> o leggono le AI Overview in cima ai risultati. Queste risposte sintetizzano informazioni da varie fonti e, spesso, citano solo pochi brand. Essere tra quelli è l'obiettivo della <strong>GEO</strong>, la Generative Engine Optimization.</p>
<h2>SEO e GEO: differenze e punti in comune</h2>
<p>La SEO lavora per posizionare una pagina in una lista di risultati. La GEO lavora perché il tuo brand e i tuoi contenuti vengano <em>scelti e citati</em> da un modello linguistico. Le basi sono comuni: contenuti chiari, autorevoli e tecnicamente accessibili. Cambia il modo in cui l'informazione viene "consumata".</p>
<h2>Cosa guardano i motori generativi</h2>
<ul>
<li><strong>Chiarezza:</strong> risposte dirette, definizioni precise, dati verificabili.</li>
<li><strong>Struttura:</strong> titoli descrittivi, elenchi, tabelle e FAQ facili da estrarre.</li>
<li><strong>Autorevolezza:</strong> menzioni del brand su fonti terze affidabili, recensioni, citazioni.</li>
<li><strong>Accessibilità tecnica:</strong> pagine leggibili dai crawler AI, senza contenuti nascosti dietro JavaScript pesante.</li>
</ul>
<h2>Da dove iniziare</h2>
<h3>Mappa le domande dei tuoi clienti</h3>
<p>Raccogli le domande reali che arrivano a commerciali e assistenza: sono esattamente quelle che le persone pongono agli assistenti AI.</p>
<h3>Scrivi per essere citato</h3>
<p>Apri ogni sezione con una risposta sintetica, poi approfondisci. Inserisci numeri, esempi e il nome del brand in modo naturale.</p>
<h3>Lavora sulla reputazione fuori dal sito</h3>
<p>I modelli imparano anche da ciò che il web dice di te. Articoli, interviste, directory di settore e recensioni costruiscono la tua presenza nelle risposte.</p>
<blockquote>Nella ricerca generativa non vince chi ha più pagine, ma chi è la fonte più chiara e affidabile.</blockquote>
<h2>Come misurare i risultati</h2>
<p>Monitora periodicamente le risposte degli assistenti alle domande chiave del tuo settore, il traffico di referral da strumenti AI e le ricerche di brand. Sono indicatori ancora giovani, ma già molto utili per orientare la strategia.</p>
"""},
{
"slug": "core-web-vitals-guida",
"title": "Core Web Vitals: la guida pratica all'ottimizzazione",
"date": "2025-05-12",
"img": "insight-speed",
"excerpt": "LCP, INP e CLS misurano velocità, reattività e stabilità di una pagina. Cosa significano e come migliorarli senza rifare il sito.",
"body": """
<p>I <strong>Core Web Vitals</strong> sono le metriche con cui Google misura l'esperienza reale degli utenti sulle tue pagine. Non sono l'unico fattore di posizionamento, ma a parità di contenuti fanno la differenza, e soprattutto incidono su conversioni e abbandoni.</p>
<h2>Le tre metriche</h2>
<ul>
<li><strong>LCP (Largest Contentful Paint):</strong> quanto tempo serve a mostrare l'elemento principale della pagina. Obiettivo: sotto i 2,5 secondi.</li>
<li><strong>INP (Interaction to Next Paint):</strong> quanto la pagina risponde rapidamente a clic e tocchi. Obiettivo: sotto i 200 millisecondi.</li>
<li><strong>CLS (Cumulative Layout Shift):</strong> quanto gli elementi "saltano" durante il caricamento. Obiettivo: sotto 0,1.</li>
</ul>
<h2>Migliorare l'LCP</h2>
<p>Comprimi e ridimensiona le immagini, usa formati moderni come WebP o AVIF, precarica l'immagine principale e riduci i tempi di risposta del server con cache e hosting adeguato.</p>
<h2>Migliorare l'INP</h2>
<p>Il nemico è il JavaScript in eccesso: plugin inutili, script di terze parti, librerie caricate su tutte le pagine. Rimuovi ciò che non serve e rimanda il caricamento di ciò che non è essenziale.</p>
<h2>Migliorare il CLS</h2>
<p>Indica sempre larghezza e altezza di immagini e video, riserva lo spazio per banner e pubblicità, carica i font in modo da evitare spostamenti del testo.</p>
<blockquote>Un sito veloce non è un dettaglio tecnico: è il primo segnale di qualità che un utente percepisce.</blockquote>
<h2>Dati di laboratorio e dati reali</h2>
<p>Strumenti come PageSpeed Insights mostrano sia test simulati sia dati raccolti dagli utenti reali. Sono questi ultimi a contare per Google: per questo conviene monitorarli nel tempo in Search Console, nel report dedicato.</p>
"""},
{
"slug": "eeat-autorevolezza-google",
"title": "E-E-A-T: come costruire autorevolezza agli occhi di Google",
"date": "2025-05-05",
"img": "insight-trust",
"excerpt": "Esperienza, competenza, autorevolezza e affidabilità: i quattro criteri di qualità di Google spiegati in modo pratico.",
"body": """
<p>E-E-A-T sta per <strong>Experience, Expertise, Authoritativeness, Trustworthiness</strong>: esperienza, competenza, autorevolezza e affidabilità. Non è un punteggio tecnico, ma il quadro con cui Google descrive i contenuti di qualità. Ed è particolarmente importante per i temi che incidono su salute, soldi e sicurezza delle persone.</p>
<h2>I quattro pilastri</h2>
<h3>Esperienza</h3>
<p>Chi scrive ha provato davvero ciò di cui parla? Foto originali, casi reali e dettagli che solo chi ha esperienza diretta conosce fanno la differenza.</p>
<h3>Competenza</h3>
<p>Le informazioni sono corrette, aggiornate e approfondite? Indica chi è l'autore e quali sono le sue qualifiche.</p>
<h3>Autorevolezza</h3>
<p>Il sito e il brand sono riconosciuti come punto di riferimento? Menzioni, link da siti di settore e presenza in pubblicazioni contano.</p>
<h3>Affidabilità</h3>
<p>È il pilastro centrale: dati aziendali chiari, contatti visibili, policy trasparenti, sito sicuro e recensioni autentiche.</p>
<h2>Azioni concrete per il tuo sito</h2>
<ul>
<li>Crea pagine autore con biografia e competenze.</li>
<li>Completa la pagina "Chi siamo" con storia, persone e dati aziendali.</li>
<li>Cita fonti e aggiorna regolarmente i contenuti, indicando la data.</li>
<li>Raccogli e mostra recensioni verificabili.</li>
<li>Usa i dati strutturati per Organizzazione, Autore e Articolo.</li>
</ul>
<blockquote>La fiducia non si dichiara: si dimostra, pagina dopo pagina.</blockquote>
"""},
{
"slug": "seo-tecnica-errori-comuni",
"title": "SEO tecnica: i 10 errori più comuni che frenano il posizionamento",
"date": "2025-04-28",
"img": "insight-tech",
"excerpt": "Catene di redirect, contenuti duplicati, sitemap sbagliate: gli errori tecnici più frequenti e come correggerli.",
"body": """
<p>Puoi avere i contenuti migliori del tuo settore, ma se Google fatica a scansionarli e interpretarli, non arriveranno mai in prima pagina. Ecco gli errori tecnici che incontriamo più spesso nelle nostre analisi.</p>
<ol>
<li><strong>Catene e loop di redirect:</strong> ogni passaggio in più spreca tempo di scansione e disperde valore. Punta sempre alla destinazione finale.</li>
<li><strong>Contenuti duplicati:</strong> versioni con e senza www, parametri URL, pagine filtro. Usa redirect e tag canonical coerenti.</li>
<li><strong>Pagine importanti bloccate:</strong> un robots.txt o un noindex dimenticato dopo un rilascio può far sparire intere sezioni.</li>
<li><strong>Sitemap non aggiornata:</strong> deve contenere solo URL validi e indicizzabili.</li>
<li><strong>Core Web Vitals scarsi:</strong> lentezza e instabilità peggiorano esperienza e visibilità.</li>
<li><strong>Link interni deboli:</strong> pagine orfane o raggiungibili solo dopo molti clic vengono considerate poco importanti.</li>
<li><strong>Errori 404 e soft 404:</strong> link rotti interni e pagine vuote che rispondono 200.</li>
<li><strong>Title e meta description duplicati:</strong> ogni pagina deve avere un titolo unico e descrittivo.</li>
<li><strong>Dati strutturati errati:</strong> markup incompleto o non coerente con il contenuto visibile.</li>
<li><strong>Migrazioni senza piano:</strong> cambiare dominio o struttura senza una mappa di redirect è una delle cause più frequenti di crolli di traffico.</li>
</ol>
<h2>Come scoprire se il tuo sito ha questi problemi</h2>
<p>Un audit tecnico combina i dati di Search Console, una scansione completa del sito e l'analisi dei log del server. Il risultato è un elenco di interventi ordinati per impatto e difficoltà, così da partire da ciò che rende di più.</p>
<blockquote>La SEO tecnica è il fondamento: invisibile quando funziona, devastante quando manca.</blockquote>
"""},
{
"slug": "link-building-strategie",
"title": "Link building: le strategie che funzionano ancora",
"date": "2025-04-20",
"img": "insight-links",
"excerpt": "I link restano un segnale importante, ma il modo di ottenerli è cambiato. Digital PR, contenuti citabili e collaborazioni di qualità.",
"body": """
<p>I link da altri siti restano uno dei segnali con cui Google valuta l'autorevolezza di una pagina. Ma le tecniche di qualche anno fa (scambi, directory a pioggia, articoli comprati in blocco) oggi sono inutili o dannose. Cosa funziona davvero?</p>
<h2>1. Digital PR</h2>
<p>Notizie, dati e storie interessanti per giornalisti e blogger di settore. Una ricerca originale o un'indagine sul tuo mercato può generare decine di citazioni spontanee.</p>
<h2>2. Contenuti che meritano un link</h2>
<p>Guide definitive, strumenti gratuiti, calcolatori, infografiche e glossari: risorse che altri siti citano perché utili ai loro lettori.</p>
<h2>3. Guest post selezionati</h2>
<p>Pochi articoli su siti realmente seguiti dal tuo pubblico valgono più di cento pubblicazioni su blog sconosciuti. Conta la pertinenza, non il volume.</p>
<h2>4. Piattaforme di richiesta esperti</h2>
<p>Servizi che mettono in contatto giornalisti e professionisti: rispondere con contributi competenti porta menzioni su testate autorevoli.</p>
<h2>5. Link dalle relazioni reali</h2>
<p>Fornitori, partner, associazioni di categoria, eventi e sponsorizzazioni: spesso i link più facili da ottenere sono quelli che già ti spettano.</p>
<blockquote>Un buon link è quello che porterebbe visite anche se Google non esistesse.</blockquote>
<h2>Cosa evitare</h2>
<ul>
<li>Pacchetti di link a basso costo.</li>
<li>Reti di siti creati solo per vendere link.</li>
<li>Anchor text sempre identici e ottimizzati.</li>
</ul>
"""},
{
"slug": "schema-markup-rich-snippet",
"title": "Schema markup: come ottenere i rich snippet su Google",
"date": "2025-04-12",
"img": "insight-schema",
"excerpt": "I dati strutturati aiutano Google a capire le tue pagine e possono arricchire i risultati con stelle, FAQ, prezzi e altro.",
"body": """
<p>I <strong>dati strutturati</strong> (schema markup) sono un vocabolario standard che descrive in modo esplicito cosa c'è in una pagina: un prodotto con il suo prezzo, un articolo con autore e data, un'attività con indirizzo e orari. Google li usa per capire meglio i contenuti e, quando lo ritiene utile, per mostrare <strong>rich snippet</strong> nei risultati.</p>
<h2>Perché conviene usarli</h2>
<ul>
<li>Risultati più visibili e informativi, che attirano più clic.</li>
<li>Informazioni più chiare anche per i motori di ricerca basati su AI.</li>
<li>Maggiore coerenza tra il sito e le schede di Google.</li>
</ul>
<h2>I tipi più utili</h2>
<h3>Organization e LocalBusiness</h3>
<p>Nome, logo, contatti, indirizzo e profili social del brand.</p>
<h3>Product e Offer</h3>
<p>Prezzo, disponibilità e recensioni per gli e-commerce.</p>
<h3>Article</h3>
<p>Titolo, autore, data di pubblicazione e aggiornamento per blog e news.</p>
<h3>FAQ e HowTo</h3>
<p>Domande e risposte o procedure passo-passo, utili anche per la ricerca generativa.</p>
<h2>Come implementarli</h2>
<p>Il formato consigliato è <strong>JSON-LD</strong>, un blocco di codice inserito nella pagina che non modifica la grafica. Dopo l'implementazione verifica il markup con lo strumento di test dei risultati multimediali e controlla i report dedicati in Search Console.</p>
<blockquote>Il markup deve sempre descrivere ciò che l'utente vede: niente dati inventati o nascosti.</blockquote>
"""},
{
"slug": "seo-locale-guida",
"title": "SEO locale: come farsi trovare nelle ricerche vicino a te",
"date": "2025-04-05",
"img": "insight-local",
"excerpt": "Gran parte delle ricerche ha un intento locale. Scheda Google, recensioni e pagine dedicate per conquistare la mappa.",
"body": """
<p>"Vicino a me", "aperto ora", il nome di una città: una parte enorme delle ricerche ha un <strong>intento locale</strong>. Per negozi, studi professionali, ristoranti e strutture ricettive, comparire nella mappa di Google e nei primi risultati della zona significa ricevere telefonate e visite.</p>
<h2>I tre fattori principali</h2>
<ul>
<li><strong>Pertinenza:</strong> quanto la tua attività corrisponde a ciò che l'utente cerca.</li>
<li><strong>Distanza:</strong> quanto sei vicino al luogo della ricerca.</li>
<li><strong>Notorietà:</strong> quanto sei conosciuto, online e offline.</li>
</ul>
<h2>Il profilo dell'attività su Google</h2>
<p>È il punto di partenza. Scegli la categoria principale corretta, completa orari, servizi, attributi e descrizione, carica foto reali e aggiornale spesso. Usa i post per comunicare novità e offerte.</p>
<h2>Recensioni</h2>
<p>Numero, qualità e frequenza delle recensioni incidono sia sul posizionamento sia sulla scelta del cliente. Chiedile con costanza e rispondi sempre, anche a quelle negative.</p>
<h2>Il sito</h2>
<p>Crea pagine dedicate per ogni sede o area servita, con contenuti specifici e non duplicati. Mantieni nome, indirizzo e telefono identici ovunque e aggiungi i dati strutturati LocalBusiness.</p>
<h2>Citazioni locali</h2>
<p>Directory di settore, portali cittadini, associazioni e giornali locali rafforzano la presenza nella zona.</p>
<blockquote>Nella SEO locale vince chi è più completo, più coerente e più recensito.</blockquote>
"""},
{
"slug": "scegliere-cms-seo",
"title": "Come scegliere il CMS giusto per la SEO",
"date": "2025-03-28",
"img": "insight-cms",
"excerpt": "WordPress, Shopify, Webflow o un sito statico? Pro e contro delle piattaforme più diffuse dal punto di vista della visibilità.",
"body": """
<p>La piattaforma su cui costruisci il sito influenza velocità, flessibilità e facilità di gestione della SEO. Non esiste il CMS perfetto in assoluto: esiste quello giusto per il tuo progetto, il tuo budget e il tuo team.</p>
<h2>WordPress</h2>
<p>Il più diffuso. Flessibile, ricco di plugin e con un ecosistema enorme. Il rovescio della medaglia: senza manutenzione tende ad appesantirsi e richiede attenzione a sicurezza e aggiornamenti.</p>
<h2>Shopify</h2>
<p>Ottimo per l'e-commerce, con hosting e sicurezza gestiti. Alcuni vincoli su struttura degli URL e personalizzazioni avanzate, ma per la maggior parte dei negozi è una scelta solida.</p>
<h2>Webflow</h2>
<p>Pensato per designer, produce codice pulito e siti veloci. Meno adatto a cataloghi molto grandi o logiche complesse.</p>
<h2>Siti statici e framework moderni</h2>
<p>HTML, CSS e JavaScript puri, oppure framework come Next.js: massima velocità, sicurezza e controllo totale sul codice. Richiedono competenze tecniche per le modifiche, ma garantiscono prestazioni difficili da ottenere altrimenti.</p>
<h2>Cosa valutare prima di scegliere</h2>
<ul>
<li>Controllo su URL, title, meta tag, canonical e redirect.</li>
<li>Prestazioni e Core Web Vitals di partenza.</li>
<li>Gestione dei dati strutturati e delle sitemap.</li>
<li>Facilità di aggiornamento dei contenuti per il tuo team.</li>
<li>Costi di manutenzione nel tempo.</li>
</ul>
<blockquote>Il CMS migliore per la SEO è quello che ti permette di pubblicare contenuti eccellenti su un sito veloce, senza ostacoli.</blockquote>
"""},
]
