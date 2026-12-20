# Articoli della sezione Insights (HTML semplice).
# Per aggiungere un articolo: copia un blocco, cambia i campi e rilancia build.py.
#
# Campi:
#   slug        indirizzo (insights/<slug>)
#   title       H1 (sotto i 50 caratteri)
#   dek         sottotitolo sotto l'H1
#   seo_title   <title> (senza " | Octoseo", aggiunto in automatico)
#   desc        meta description (~150 caratteri)
#   date        data di pubblicazione (AAAA-MM-GG)
#   category    etichetta mostrata sopra il titolo
#   photo       foto in assets/img/ (nome senza estensione, esistono .webp e .jpg), w/h = dimensioni
#   excerpt     testo breve per le card
#   body        corpo dell'articolo: h2/h3, link interni con "../pagina.html"
#   faq         lista di (domanda, risposta): diventa il box FAQ + dato strutturato FAQPage
# Autore di tutti gli articoli: AUTHOR in build.py (Thomas Campurra).

ARTICLES = [
{
"slug": "sito-hotel-brand-reputation",
"title": "Sito per hotel ben fatto: la forza del brand",
"dek": "Non solo per la ricerca online, ma soprattutto per il brand: perché la reputazione della struttura, oggi anche agli occhi dell'intelligenza artificiale, parte dal sito ufficiale.",
"seo_title": "Sito per hotel ben fatto: ricerca online e brand",
"desc": "Un sito per hotel ben fatto non serve solo a farsi trovare: costruisce la brand reputation, anche per l'AI, e rafforza le ricerche sui servizi dell'hotel.",
"date": "2026-12-17",
"category": "Brand e reputazione",
"photo": "hero-hotel-campanello", "w": 1920, "h": 1080,
"photo_alt": "Campanello sul bancone della reception di un hotel",
"excerpt": "Il sito ufficiale non è solo uno strumento per posizionarsi su Google: è la base della reputazione del brand, che oggi conta anche per le risposte dell'AI.",
"body": """
<p>Quando si parla del sito di un hotel, la conversazione finisce quasi sempre sulle stesse domande: "Siamo primi su Google?", "Quante prenotazioni porta?". Sono domande giuste, ma guardano solo metà del quadro. Un <strong>sito per hotel ben fatto</strong> non è soltanto uno strumento per la ricerca online: è il punto da cui nasce, e su cui si regge, la reputazione del brand. E oggi la reputazione non la valutano più solo le persone, ma anche gli algoritmi e gli assistenti di intelligenza artificiale che consigliano dove dormire.</p>

<h2>Brand reputation: perché conta anche per una struttura ricettiva</h2>
<p>Per molto tempo si è pensato che il "brand" fosse una faccenda da grandi catene. In realtà anche un boutique hotel di venti camere, un resort familiare o un agriturismo hanno un brand: è l'insieme di ciò che gli ospiti si aspettano quando sentono il loro nome. La posizione, lo stile dell'accoglienza, la colazione, la vista dalla camera, il modo in cui lo staff risolve un problema.</p>
<p>Questa percezione si forma ovunque: nelle recensioni, sui portali di prenotazione, sui social, negli articoli dei blog di viaggio, nel passaparola. Il rischio è che, senza un punto di riferimento ufficiale, siano gli altri a raccontare la tua struttura al posto tuo. Il sito ufficiale serve proprio a questo: essere la <strong>fonte autorevole</strong> che dice chi sei, cosa offri e per chi.</p>
<h3>La reputazione vista dall'intelligenza artificiale</h3>
<p>Sempre più viaggiatori chiedono a ChatGPT, Gemini, Perplexity o alle AI Overview di Google "un hotel tranquillo con spa sul lago" o "un resort per famiglie con piscina vicino al mare". Questi sistemi non mostrano dieci link: sintetizzano una risposta e citano pochi nomi. Per sceglierli si basano su ciò che il web dice di una struttura: contenuti del sito ufficiale, recensioni, menzioni su fonti terze, coerenza delle informazioni.</p>
<p>Se il tuo brand è descritto in modo chiaro e coerente ovunque, l'AI ha elementi solidi per considerarti una risposta affidabile. Se invece le informazioni sono frammentate, contraddittorie o assenti dal sito, il modello tende a preferire chi è più facile da "capire". È il terreno della <a href="../consulenza-seo-geo.html">GEO, la Generative Engine Optimization</a>, che affianca la SEO tradizionale.</p>
<p>Anche le recensioni giocano un ruolo decisivo. Non conta solo il voto medio, ma ciò che gli ospiti raccontano: "colazione eccellente", "staff gentilissimo", "a due passi dal centro". Queste frasi ricorrenti diventano, per l'AI, la descrizione sintetica della struttura. Rispondere con cura, valorizzare sul sito i punti di forza che emergono dalle recensioni e correggere ciò che non funziona significa lavorare direttamente sulla reputazione che gli algoritmi leggeranno.</p>

<h2>Il brand rafforza la ricerca sulle caratteristiche dell'hotel</h2>
<p>C'è un effetto meno evidente, ma molto concreto: un brand forte aiuta il sito anche nelle ricerche che non contengono il nome dell'hotel. Pensiamo a query come "hotel con parcheggio in centro a Verona", "hotel pet friendly Dolomiti" o "resort con spa in Toscana". Google e i motori AI ragionano per <strong>entità</strong> e associazioni: se il nome della tua struttura compare spesso, sul sito e fuori, insieme a certe caratteristiche, quel legame si consolida.</p>
<p>In pratica, più il tuo brand viene associato in modo esplicito a "spa", "vista lago", "family", "centro storico" o "cicloturismo", più diventa naturale per gli algoritmi proporlo quando qualcuno cerca proprio quelle caratteristiche. Per questo il sito deve:</p>
<ul>
<li>dedicare pagine vere ai punti di forza (camere, servizi, esperienze, territorio), non semplici elenchi di icone;</li>
<li>usare le stesse parole che usano gli ospiti quando cercano e quando scrivono recensioni;</li>
<li>descrivere la struttura con <a href="dati-strutturati-json-ld.html">dati strutturati</a> che dichiarano tipologia, servizi, posizione e contatti;</li>
<li>mantenere coerenti nome, indirizzo e telefono su sito, Google Business Profile e portali.</li>
</ul>
<p>Le ricerche di brand ("nome hotel + città") sono anche un segnale: indicano che le persone ti conoscono e ti cercano. Quando crescono, di solito crescono anche le prenotazioni dirette, perché chi cerca il tuo nome è già a metà strada dalla scelta.</p>

<h2>Una strategia vincente parte dal sito ufficiale</h2>
<p>Molti hotel investono budget importanti in campagne, OTA e social, ma lasciano il sito com'è: lento, poco curato, con testi generici uguali a quelli di mille altre strutture. È come arredare la hall con cura e lasciare la porta d'ingresso rotta. Tutto il traffico generato altrove, prima o poi, passa dal sito: l'ospite che ti ha visto su Instagram o su un portale va a controllare chi sei davvero.</p>
<h3>Cosa significa "ben fatto"</h3>
<p>Un sito per hotel ben fatto mette insieme quattro aspetti, che lavorano tutti a favore del brand:</p>
<ol>
<li><strong>Identità chiara:</strong> testi originali che raccontano cosa rende unica la struttura, foto vere, un tono di voce riconoscibile.</li>
<li><strong>Basi tecniche solide:</strong> title, canonical, sitemap, struttura dei titoli e indicizzazione corretta, le <a href="seo-basics-fondamenta.html">fondamenta della SEO</a> che permettono ai motori di leggere il sito senza ostacoli.</li>
<li><strong>Velocità ed esperienza:</strong> pagine rapide e stabili anche da smartphone, misurate dai <a href="core-web-vitals-importanza.html">Core Web Vitals</a>. Un sito lento comunica trascuratezza, anche se la struttura è impeccabile.</li>
<li><strong>Percorso verso la prenotazione:</strong> booking engine ben integrato, contatti visibili, informazioni pratiche facili da trovare.</li>
</ol>
<p>Se la piattaforma attuale non permette di lavorare su questi punti, conviene valutare un <a href="../sviluppo-siti-web.html">nuovo sito sviluppato pensando a SEO e GEO</a> fin dall'inizio, invece di rincorrere i limiti di un tema preconfezionato.</p>
<h3>Dal sito al resto del web</h3>
<p>Una volta che il sito ufficiale è solido, diventa il riferimento per tutto il resto: le schede su Google, i profili sui portali, le collaborazioni con blog e testate locali, le risposte alle recensioni. Ogni menzione esterna coerente rafforza il brand, e ogni volta che qualcuno cerca il tuo nome trova una "casa" ufficiale all'altezza delle aspettative.</p>
<blockquote>Il sito ufficiale è l'unico canale in cui il brand dell'hotel parla in prima persona: tutto il resto è un'eco.</blockquote>

<h2>Da dove iniziare</h2>
<p>Il primo passo è capire com'è percepita oggi la tua struttura, da Google e dall'AI. Un'<a href="../analisi-tecnica-seo-geo.html">analisi tecnica SEO/GEO</a> verifica se il sito è leggibile e indicizzato correttamente, quali caratteristiche vengono associate al brand e dove le informazioni sono incoerenti. Da lì si costruisce un piano: prima le basi, poi i contenuti sui punti di forza, infine la presenza del brand fuori dal sito.</p>
<p>Ogni tipologia di struttura ha le sue priorità: un <a href="../per-hotel.html">hotel</a> in città punterà su posizione e servizi business, un <a href="../per-resort.html">resort</a> su esperienze e benessere, le altre <a href="../per-strutture-ricettive.html">strutture ricettive</a> su autenticità e territorio. In tutti i casi, però, il punto di partenza è lo stesso: un sito ufficiale che rappresenti il brand meglio di chiunque altro.</p>
""",
"faq": [
    ("Perché il sito ufficiale è importante per la brand reputation di un hotel?",
     "Perché è l'unica fonte che la struttura controlla direttamente. Google, gli assistenti AI e gli ospiti lo usano come riferimento per verificare chi sei, cosa offri e se le informazioni trovate altrove sono affidabili."),
    ("Come influisce il brand sulle risposte di ChatGPT e delle AI Overview?",
     "Gli assistenti AI citano le strutture che il web descrive in modo chiaro e coerente: contenuti del sito, recensioni e menzioni su fonti terze. Un brand riconoscibile e ben documentato ha più probabilità di essere consigliato."),
    ("Il brand aiuta anche le ricerche senza il nome dell'hotel?",
     "Sì. Quando il nome della struttura è associato con costanza a caratteristiche come spa, vista lago o pet friendly, Google e i motori AI tendono a proporla anche per ricerche generiche su quelle caratteristiche."),
    ("Serve rifare il sito per lavorare sul brand?",
     "Non sempre. Spesso si parte da un'analisi e da interventi su contenuti e aspetti tecnici. Un nuovo sito conviene quando la piattaforma attuale è lenta o non permette di curare testi, struttura e dati strutturati."),
],
},
{
"slug": "core-web-vitals-importanza",
"title": "Core Web Vitals e la loro importanza",
"dek": "Una breve panoramica su LCP, INP e CLS, perché stanno diventando sempre più importanti e perché un audit tecnico specifico è il modo più rapido per risolvere le criticità.",
"seo_title": "Core Web Vitals: cosa sono e perché contano",
"desc": "Cosa sono i Core Web Vitals (LCP, INP, CLS), perché contano sempre di più per SEO e conversioni e come un audit tecnico aiuta a risolvere le criticità.",
"date": "2026-12-03",
"category": "Performance",
"photo": "servizio-web-codice", "w": 1200, "h": 900,
"photo_alt": "Schermo con codice di un sito web",
"excerpt": "LCP, INP e CLS misurano l'esperienza reale degli utenti. Ecco perché pesano sempre di più e come un audit tecnico individua le cause dei problemi.",
"body": """
<p>Un sito può avere testi curati e foto splendide, ma se si carica lentamente, se i pulsanti rispondono in ritardo o se gli elementi "saltano" mentre lo si sfoglia, l'utente se ne accorge subito. E se ne accorge anche Google. I <strong>Core Web Vitals</strong> sono le metriche con cui Google misura proprio questo: la qualità dell'esperienza reale di chi visita le tue pagine.</p>

<h2>Cosa sono i Core Web Vitals</h2>
<p>Sono tre indicatori, scelti da Google per rappresentare tre aspetti dell'esperienza: caricamento, reattività e stabilità visiva. Ognuno ha una soglia di riferimento, valutata sul 75° percentile delle visite reali: significa che almeno tre visite su quattro devono rispettarla.</p>
<h3>LCP: la velocità percepita</h3>
<p>Il <strong>Largest Contentful Paint</strong> misura il tempo necessario per mostrare l'elemento più grande visibile all'apertura della pagina, spesso l'immagine principale o il titolo. È buono se resta sotto i <strong>2,5 secondi</strong>. Per un hotel, dove la prima schermata è quasi sempre una grande foto, è la metrica più critica.</p>
<h3>INP: la reattività</h3>
<p>L'<strong>Interaction to Next Paint</strong> ha sostituito nel 2024 il vecchio FID e misura quanto la pagina risponde rapidamente a clic, tocchi e digitazione durante tutta la visita. L'obiettivo è stare sotto i <strong>200 millisecondi</strong>. Calendari di prenotazione, slider e script di terze parti sono i sospettati più frequenti quando l'INP peggiora.</p>
<h3>CLS: la stabilità visiva</h3>
<p>Il <strong>Cumulative Layout Shift</strong> misura quanto gli elementi si spostano in modo inatteso durante il caricamento. Il valore deve restare sotto <strong>0,1</strong>. Chi ha provato a toccare "Prenota" e si è ritrovato su un altro link perché è comparso un banner sa bene di cosa parliamo.</p>

<h2>Perché stanno diventando sempre più importanti</h2>
<p>I Core Web Vitals fanno parte dei segnali di esperienza sulla pagina che Google considera nei suoi sistemi di posizionamento. Non sono il fattore più importante, la pertinenza dei contenuti resta centrale, ma a parità di qualità fanno la differenza. E i motivi per cui il loro peso cresce sono diversi.</p>
<ul>
<li><strong>Navigazione sempre più mobile:</strong> la maggior parte delle ricerche di viaggio avviene da smartphone, spesso con connessioni instabili. Un sito pesante su mobile perde visitatori prima ancora di mostrarsi.</li>
<li><strong>Concorrenza sui contenuti:</strong> quando molti siti offrono informazioni simili, l'esperienza tecnica diventa un elemento distintivo.</li>
<li><strong>Conversioni:</strong> ogni secondo in più di attesa aumenta gli abbandoni. Per una struttura ricettiva significa meno richieste e meno <a href="../consulenza-seo-geo.html">prenotazioni dirette</a>, a favore dei portali.</li>
<li><strong>Crawler e motori AI:</strong> pagine leggere e ben costruite sono più facili da scansionare e interpretare, anche per i sistemi che generano risposte con l'intelligenza artificiale.</li>
</ul>
<p>C'è poi un aspetto di percezione: un sito veloce trasmette cura e affidabilità. È un segnale che rafforza il <a href="sito-hotel-brand-reputation.html">brand della struttura</a>, prima ancora che l'ospite legga una riga.</p>
<blockquote>Un sito veloce non è un dettaglio tecnico: è la prima impressione che l'ospite riceve dalla tua struttura.</blockquote>

<h2>Dati di laboratorio e dati reali</h2>
<p>Quando si analizzano i Core Web Vitals bisogna distinguere due tipi di dati. Gli strumenti come Lighthouse simulano il caricamento in condizioni controllate: sono utili per fare diagnosi, ma non rappresentano gli utenti veri. I <strong>dati sul campo</strong>, raccolti dal Chrome User Experience Report e mostrati in PageSpeed Insights e nel report dedicato di Google Search Console, misurano invece le visite reali degli ultimi 28 giorni. Sono questi a contare per Google.</p>
<p>Capita spesso che un sito ottenga un punteggio alto in laboratorio e risulti comunque "da migliorare" sul campo, o il contrario. Per questo un numero preso da solo non basta: serve leggere i dati nel loro insieme.</p>

<h2>L'importanza di un audit tecnico specifico</h2>
<p>Il punteggio di PageSpeed dice <em>che</em> c'è un problema, ma raramente dice <em>perché</em> e soprattutto <em>da dove</em> partire. Le cause di un LCP lento o di un INP alto possono essere molte: hosting e tempi di risposta del server, immagini non ottimizzate, font caricati male, plugin superflui, script di chat, mappe e tracciamenti che si accumulano negli anni.</p>
<p>Un <a href="../analisi-tecnica-seo-geo.html">audit tecnico specifico</a> serve a passare dal sintomo alla causa. In concreto:</p>
<ol>
<li>analizza i dati reali per tipologia di pagina (home, camere, offerte, blog) e per dispositivo;</li>
<li>individua le risorse che bloccano il caricamento e gli script che rallentano le interazioni;</li>
<li>verifica il server, la cache e la configurazione di immagini e font;</li>
<li>ordina gli interventi per impatto e difficoltà, così da ottenere i miglioramenti più grandi con il minimo sforzo.</li>
</ol>
<h3>Un esempio tipico: la home di un hotel</h3>
<p>Prendiamo una situazione che incontriamo spesso. La home si apre con uno slider di cinque foto ad alta risoluzione, ciascuna da diversi megabyte. Sopra compare il banner dei cookie, sotto il modulo di ricerca disponibilità del booking engine, in un angolo la chat. Ogni elemento, preso da solo, sembra innocuo. Insieme producono un LCP oltre i quattro secondi da smartphone, un CLS alto perché il modulo di prenotazione si carica in ritardo e spinge giù il contenuto, e un INP peggiorato dagli script della chat.</p>
<p>L'audit permette di capire quanto pesa ciascun elemento e di intervenire con precisione: una sola foto principale ottimizzata e precaricata, spazio riservato per il modulo, chat caricata solo dopo la prima interazione. Spesso bastano pochi interventi ben scelti per portare le metriche in zona verde.</p>
<p>Molti problemi si risolvono con interventi mirati: comprimere e ridimensionare le immagini, servirle in WebP o AVIF, riservare lo spazio per gli elementi dinamici, rimandare gli script non essenziali. Altre volte il limite è strutturale, per esempio un tema pesante o un page builder che genera codice in eccesso. In quel caso conviene valutare con lucidità se <a href="../risoluzione-problemi-visibilita.html">intervenire sul sito esistente</a> o <a href="../sviluppo-siti-web.html">svilupparne uno nuovo</a>, leggero e costruito per la velocità.</p>

<h2>Misurare nel tempo</h2>
<p>I Core Web Vitals non si sistemano una volta per tutte. Un nuovo plugin, una galleria fotografica, un widget di recensioni possono peggiorare le metriche senza che nessuno se ne accorga. Il consiglio è monitorare il report di Search Console con regolarità e ricontrollare dopo ogni modifica importante. Insieme alle <a href="seo-basics-fondamenta.html">basi della SEO on site</a>, la velocità è una delle fondamenta su cui costruire tutta la visibilità del sito.</p>
""",
"faq": [
    ("Quali sono i valori ideali dei Core Web Vitals?",
     "LCP sotto 2,5 secondi, INP sotto 200 millisecondi e CLS sotto 0,1, misurati sul 75° percentile delle visite reali, sia da mobile sia da desktop."),
    ("I Core Web Vitals influenzano davvero il posizionamento su Google?",
     "Sì, fanno parte dei segnali di esperienza sulla pagina usati da Google. Non sostituiscono la qualità dei contenuti, ma a parità di pertinenza possono fare la differenza, e incidono molto su abbandoni e conversioni."),
    ("Dove posso controllare i Core Web Vitals del mio sito?",
     "In Google Search Console, nel report Core Web Vitals, e in PageSpeed Insights, che mostra sia i dati reali degli utenti sia un test di laboratorio con i suggerimenti tecnici."),
    ("Perché il punteggio di PageSpeed è alto ma Search Console segnala problemi?",
     "Perché PageSpeed mostra anche un test simulato, mentre Search Console usa i dati delle visite reali degli ultimi 28 giorni. Dispositivi lenti, connessioni mobili e pagine diverse dalla home possono peggiorare i dati reali."),
],
},
{
"slug": "seo-basics-fondamenta",
"title": "SEO Basics: le fondamenta",
"dek": "Title, canonical, robots.txt, sitemap e struttura dei titoli: gli aspetti di base della SEO on site sono le fondamenta su cui si costruisce tutta la visibilità.",
"seo_title": "SEO Basics: le fondamenta della SEO on site",
"desc": "Title, meta description, canonical, robots.txt, sitemap XML e titoli H1-H2: perché gli aspetti basic della SEO on site sono le fondamenta della visibilità.",
"date": "2026-11-19",
"category": "SEO on site",
"photo": "servizio-seo-lente", "w": 1200, "h": 900,
"photo_alt": "Lente d'ingrandimento appoggiata su un documento",
"excerpt": "Title, canonical, robots.txt e sitemap: gli elementi di base della SEO on site sono le fondamenta senza cui nessuna strategia regge.",
"body": """
<p>Nella SEO si parla spesso di strategie avanzate, intelligenza artificiale, contenuti evoluti. Tutto giusto, ma c'è un dettaglio che viene dimenticato con sorprendente frequenza: senza <strong>basi on site</strong> solide, nessuna di queste strategie regge. Title, canonical, robots.txt e sitemap sono come le fondamenta di un edificio: non si vedono, ma decidono quanto in alto si può costruire.</p>
<p>Nelle analisi che svolgiamo sui siti di hotel e strutture ricettive, una buona parte dei problemi di visibilità nasce proprio da qui: pagine escluse dall'indice per errore, title duplicati, versioni del sito in concorrenza tra loro. Vediamo gli elementi principali e perché contano.</p>

<h2>Il title e la meta description</h2>
<p>Il <strong>tag title</strong> è il titolo della pagina che compare nei risultati di ricerca ed è uno dei segnali più importanti per far capire a Google di cosa parla una pagina. Deve essere unico per ogni pagina, descrittivo e contenere le parole con cui le persone cercano, restando intorno ai 50-60 caratteri per non essere troncato.</p>
<p>La <strong>meta description</strong> non influisce direttamente sul posizionamento, ma è il testo che convince a cliccare. Una descrizione chiara, che riassume il valore della pagina in circa 150 caratteri, migliora il tasso di clic. Se manca, Google la costruisce da solo prendendo frammenti dalla pagina, non sempre i migliori.</p>

<h2>La struttura dei titoli: H1 e H2</h2>
<p>Ogni pagina dovrebbe avere un solo <strong>H1</strong>, che dichiara l'argomento principale, e una serie di <strong>H2</strong> (ed eventualmente H3) che lo suddividono in sezioni logiche. Questa gerarchia aiuta i lettori a orientarsi e aiuta i motori di ricerca, e i sistemi di intelligenza artificiale, a estrarre le informazioni giuste. Un errore comune è usare i tag di titolo solo per ragioni grafiche, ritrovandosi con pagine senza H1 o con dieci H1 diversi.</p>
<p>Pensiamo alla pagina delle camere di un hotel. Un H1 come "Camere e suite con vista lago" chiarisce subito l'argomento; gli H2 possono descrivere le singole tipologie, "Camera doppia superior", "Junior suite con terrazza", "Servizi inclusi". Chi legge trova subito ciò che cerca, e un motore di ricerca capisce che la pagina risponde a ricerche su camere, suite e vista lago. Lo stesso principio vale per la home, le offerte e le pagine dei servizi: un titolo principale chiaro, sezioni ordinate, nessun salto di livello senza motivo.</p>

<h2>Il canonical: una sola versione per ogni contenuto</h2>
<p>Lo stesso contenuto può essere raggiungibile da indirizzi diversi: con e senza "www", con e senza barra finale, con parametri di tracciamento o di prenotazione nell'URL. Per Google sono pagine distinte, che si fanno concorrenza tra loro e disperdono i segnali di qualità.</p>
<p>Il tag <strong>canonical</strong> indica quale versione è quella ufficiale da indicizzare. Insieme a redirect 301 coerenti (per esempio da http a https e dalla versione con www a quella senza), garantisce che tutto il valore si concentri su un unico indirizzo. Per i siti di hotel con più lingue, il canonical va gestito insieme ai tag <strong>hreflang</strong>, che collegano tra loro le versioni tradotte della stessa pagina.</p>

<h2>Robots.txt: le regole per i crawler</h2>
<p>Il file <strong>robots.txt</strong>, nella radice del dominio, dice ai crawler quali aree del sito possono scansionare. È uno strumento potente e proprio per questo pericoloso: una sola riga sbagliata può bloccare l'intero sito. Succede più spesso di quanto si pensi, per esempio quando un sito in sviluppo va online con le regole di blocco ancora attive.</p>
<p>Va ricordato anche che il robots.txt regola la scansione, non l'indicizzazione: per escludere una pagina dai risultati si usa il meta tag robots con "noindex". Oggi il file serve anche a gestire i crawler dei sistemi di intelligenza artificiale, decidendo in modo consapevole chi può leggere i contenuti del sito. Bloccarli senza saperlo significa rinunciare a comparire nelle risposte generate dall'AI, un tema centrale per la <a href="../consulenza-seo-geo.html">strategia SEO e GEO</a>.</p>

<h2>La sitemap XML: la mappa per i motori</h2>
<p>La <strong>sitemap XML</strong> è l'elenco delle pagine che vuoi far conoscere ai motori di ricerca. Non garantisce l'indicizzazione, ma aiuta Google a scoprire le pagine e a capire quali sono aggiornate. Deve contenere solo URL canonici, raggiungibili e indicizzabili: niente redirect, niente pagine in errore, niente pagine con "noindex". Va indicata nel robots.txt e inviata in Google Search Console, dove è possibile verificare quante pagine vengono effettivamente indicizzate.</p>
<blockquote>Prima di chiedere a Google di posizionare un sito, bisogna assicurarsi che possa leggerlo senza ostacoli.</blockquote>

<h2>Gli altri elementi di base</h2>
<p>Oltre ai quattro pilastri, ci sono altri aspetti che fanno parte delle fondamenta:</p>
<ul>
<li><strong>URL puliti e parlanti</strong>, brevi e descrittivi, senza codici incomprensibili;</li>
<li><strong>HTTPS</strong> attivo su tutto il sito, senza contenuti misti;</li>
<li><strong>testi alternativi (alt)</strong> per le immagini, utili per l'accessibilità e per la ricerca per immagini;</li>
<li><strong>link interni</strong> che collegano le pagine tra loro e guidano utenti e crawler verso i contenuti importanti;</li>
<li><strong>codici di stato corretti</strong>: pagine eliminate con un 404 o un 301 verso una pagina pertinente, mai lasciate a metà;</li>
<li><strong><a href="dati-strutturati-json-ld.html">dati strutturati</a></strong> che descrivono in modo esplicito l'attività, la struttura e i contenuti.</li>
</ul>
<p>A questi si aggiunge la velocità: le <a href="core-web-vitals-importanza.html">metriche dei Core Web Vitals</a> completano il quadro delle basi tecniche.</p>

<h2>Perché le basi vengono prima di tutto</h2>
<p>Si potrebbe pensare che si tratti di dettagli, risolvibili in un pomeriggio. In parte è vero: molti interventi sono semplici. Il problema è accorgersene. Gli errori di base non danno segnali evidenti: il sito funziona, le pagine si vedono, ma la visibilità resta bassa senza un motivo apparente. Per questo il punto di partenza di ogni progetto è un'<a href="../analisi-tecnica-seo-geo.html">analisi tecnica completa</a>, che controlla questi elementi pagina per pagina.</p>
<p>Quando le fondamenta sono a posto, ogni investimento successivo rende di più: i contenuti vengono indicizzati prima, le pagine si posizionano meglio, il <a href="sito-hotel-brand-reputation.html">brand della struttura</a> si rafforza. Se invece il sito ha problemi strutturali difficili da correggere, è il momento di considerare la <a href="../risoluzione-problemi-visibilita.html">risoluzione mirata dei problemi di visibilità</a> o un <a href="../sviluppo-siti-web.html">nuovo sito</a> costruito correttamente fin dall'inizio.</p>
""",
"faq": [
    ("Quali sono gli elementi base della SEO on site?",
     "Title e meta description, struttura dei titoli H1-H2, tag canonical, file robots.txt, sitemap XML, URL puliti, HTTPS, testi alternativi delle immagini, link interni e dati strutturati."),
    ("Quanto deve essere lungo il title di una pagina?",
     "Indicativamente tra 50 e 60 caratteri, in modo che non venga troncato nei risultati di ricerca. Deve essere unico per ogni pagina e descrivere chiaramente il contenuto."),
    ("Il robots.txt serve a togliere una pagina da Google?",
     "No. Il robots.txt regola la scansione, non l'indicizzazione. Per escludere una pagina dai risultati di ricerca si usa il meta tag robots con il valore noindex, lasciando la pagina scansionabile."),
    ("Ogni quanto va aggiornata la sitemap XML?",
     "Ogni volta che si aggiungono, eliminano o spostano pagine. La soluzione migliore è una sitemap generata in automatico, che contenga solo URL canonici e indicizzabili."),
],
},
{
"slug": "dati-strutturati-json-ld",
"title": "Dati strutturati JSON-LD: perché contano",
"dek": "I dati strutturati in formato JSON-LD descrivono il sito in un linguaggio che motori di ricerca, bot e intelligenza artificiale leggono senza ambiguità.",
"seo_title": "Dati strutturati JSON-LD: perché sono importanti",
"desc": "Cosa sono i dati strutturati in formato JSON-LD, perché bot e motori AI li leggono facilmente e come usarli per hotel e strutture ricettive.",
"date": "2026-11-05",
"category": "Dati strutturati",
"photo": "servizio-geo-mano", "w": 1200, "h": 900,
"photo_alt": "Mano che interagisce con uno schermo digitale",
"excerpt": "Il JSON-LD descrive il sito in un linguaggio che Google, i bot e l'intelligenza artificiale leggono senza ambiguità. Ecco perché è importante e come usarlo.",
"body": """
<p>Quando una persona visita la pagina di un hotel, capisce in pochi secondi che si tratta di una struttura ricettiva, dove si trova, quante stelle ha e come contattarla. Per un software non è così scontato: deve dedurre tutte queste informazioni da testo, immagini e codice. I <strong>dati strutturati</strong> eliminano questa incertezza, perché descrivono il contenuto della pagina in un formato pensato apposta per le macchine.</p>

<h2>Cosa sono i dati strutturati</h2>
<p>I dati strutturati sono informazioni organizzate secondo un vocabolario condiviso, <strong>Schema.org</strong>, creato e sostenuto dai principali motori di ricerca. Il vocabolario definisce tipi di entità (organizzazione, hotel, articolo, evento, prodotto, domanda frequente) e le loro proprietà (nome, indirizzo, telefono, servizi, autore, data di pubblicazione).</p>
<p>In questo modo, invece di sperare che un motore di ricerca capisca da solo che "Via Roma 12" è l'indirizzo della struttura, lo dichiari in modo esplicito: questo è un hotel, questo è il suo indirizzo, questi sono i suoi servizi.</p>

<h2>Perché il formato JSON-LD</h2>
<p>Esistono tre formati per inserire i dati strutturati: Microdata, RDFa e <strong>JSON-LD</strong>. I primi due "annotano" l'HTML della pagina, mescolando le informazioni per le macchine con il codice grafico. Il JSON-LD, invece, è un blocco separato, inserito in un tag <code>script</code>, che contiene tutte le informazioni in modo ordinato.</p>
<p>È il formato consigliato da Google, e i vantaggi sono concreti:</p>
<ul>
<li><strong>è indipendente dal design:</strong> si può cambiare la grafica del sito senza rompere i dati strutturati;</li>
<li><strong>è facile da mantenere:</strong> tutte le informazioni stanno in un solo punto e si possono generare in automatico;</li>
<li><strong>è leggibile senza ambiguità:</strong> chiavi e valori sono espliciti, senza bisogno di interpretare il layout;</li>
<li><strong>collega le entità tra loro:</strong> con gli identificativi si può dire che un articolo è pubblicato da un'organizzazione, scritto da una persona e appartiene a un certo sito.</li>
</ul>

<h2>Bot e intelligenza artificiale li leggono facilmente</h2>
<p>Il web è letto ogni giorno da migliaia di bot: i crawler dei motori di ricerca, gli strumenti che generano anteprime per social e app di messaggistica, i sistemi che alimentano le risposte degli assistenti di intelligenza artificiale. Tutti devono estrarre informazioni affidabili da pagine costruite in modi molto diversi.</p>
<p>Un blocco JSON-LD offre a questi sistemi una "scheda riassuntiva" già pronta: dati puliti, strutturati e coerenti con il contenuto visibile. Per i motori generativi, che sintetizzano risposte a partire da molte fonti, avere fatti chiari su chi sei, dove ti trovi e cosa offri riduce il rischio di errori e aumenta la probabilità di essere citati correttamente. È uno dei tasselli della <a href="../consulenza-seo-geo.html">GEO, l'ottimizzazione per i motori generativi</a>.</p>
<blockquote>I dati strutturati non sostituiscono i contenuti: li rendono comprensibili alle macchine senza margine di interpretazione.</blockquote>

<h2>Un esempio pratico</h2>
<p>Ecco come potrebbe apparire, in forma semplificata, il blocco JSON-LD nella home di un hotel:</p>
<pre class="code-sample"><code>&lt;script type="application/ld+json"&gt;
{
  "@context": "https://schema.org",
  "@type": "Hotel",
  "name": "Hotel Belvedere",
  "url": "https://www.hotelbelvedere.it/",
  "telephone": "+39 0123 456789",
  "starRating": { "@type": "Rating", "ratingValue": "4" },
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Via Roma 12",
    "addressLocality": "Riva del Garda",
    "addressCountry": "IT"
  },
  "checkinTime": "14:00",
  "checkoutTime": "11:00",
  "amenityFeature": [
    { "@type": "LocationFeatureSpecification", "name": "Spa", "value": true },
    { "@type": "LocationFeatureSpecification", "name": "Parcheggio", "value": true }
  ]
}
&lt;/script&gt;</code></pre>
<p>Anche senza conoscere il codice, si legge con facilità: tipo di struttura, nome, contatti, stelle, indirizzo, orari e servizi. È esattamente questa chiarezza a renderlo prezioso. Un crawler non deve cercare l'indirizzo nel footer o indovinare se "spa" è un servizio o il nome di una sala: trova tutto dichiarato, con proprietà definite da un vocabolario standard. Su un sito reale il blocco si completa con coordinate geografiche, immagini, fascia di prezzo, lingue parlate e collegamenti ai profili ufficiali.</p>

<h2>Rich results e comprensione delle entità</h2>
<p>Su Google, i dati strutturati possono generare i <strong>risultati arricchiti</strong>: stelle delle recensioni, breadcrumb, informazioni sugli eventi, dettagli degli articoli. Sono risultati più visibili, che attirano più clic. Va detto con onestà che Google decide quando mostrarli e che negli ultimi anni ha ridotto alcune tipologie, per esempio le FAQ, ormai mostrate solo per pochi siti istituzionali.</p>
<p>Ma i rich results sono solo la parte visibile. Il valore più grande è nella <strong>comprensione delle entità</strong>: i dati strutturati aiutano Google a collegare il sito al <a href="sito-hotel-brand-reputation.html">brand della struttura</a>, alla sua scheda Business, ai profili social e alle menzioni esterne. È così che si costruisce un'identità digitale solida, riconoscibile sia dai motori di ricerca sia dall'AI.</p>

<h2>Quali dati strutturati servono a un hotel</h2>
<p>Per una struttura ricettiva i tipi più utili sono:</p>
<ol>
<li><strong>Hotel o LodgingBusiness</strong> (o i tipi più specifici come Resort e BedAndBreakfast), con nome, indirizzo, coordinate, contatti, stelle, orari di check-in e check-out e servizi offerti;</li>
<li><strong>Organization</strong> e <strong>WebSite</strong>, per dichiarare il brand, il logo e i profili ufficiali;</li>
<li><strong>BreadcrumbList</strong>, per descrivere la struttura delle pagine;</li>
<li><strong>Offer</strong> ed <strong>Event</strong> per offerte speciali ed eventi organizzati in struttura;</li>
<li><strong>BlogPosting</strong> e <strong>FAQPage</strong> per articoli e domande frequenti, come in questa stessa pagina.</li>
</ol>
<p>Ogni tipologia, che si tratti di un <a href="../per-hotel.html">hotel</a>, di un <a href="../per-resort.html">resort</a> o di altre strutture ricettive, ha le sue proprietà specifiche, e conviene usare il tipo più preciso disponibile.</p>

<h2>Gli errori da evitare</h2>
<p>I dati strutturati devono rispecchiare ciò che l'utente vede nella pagina: dichiarare recensioni, prezzi o servizi che non compaiono nel contenuto è contrario alle linee guida di Google e può portare a un'azione manuale. Altri errori frequenti sono i dati duplicati generati da più plugin, le proprietà obbligatorie mancanti e le informazioni non aggiornate, come un numero di telefono cambiato.</p>
<p>Per verificare il lavoro si usano il <strong>Test dei risultati avanzati</strong> di Google e lo <strong>Schema Markup Validator</strong>, oltre ai report di Search Console. I dati strutturati sono una delle <a href="seo-basics-fondamenta.html">fondamenta della SEO on site</a> e vengono controllati in ogni <a href="../analisi-tecnica-seo-geo.html">analisi tecnica SEO/GEO</a>: un intervento relativamente semplice, ma con un impatto duraturo sulla visibilità.</p>
""",
"faq": [
    ("Cosa sono i dati strutturati JSON-LD?",
     "Sono informazioni sulla pagina scritte secondo il vocabolario Schema.org e inserite in un blocco di codice JSON-LD. Descrivono in modo esplicito entità come hotel, organizzazioni, articoli e FAQ, così che motori di ricerca e AI le comprendano senza ambiguità."),
    ("Perché Google consiglia il formato JSON-LD?",
     "Perché è separato dall'HTML della pagina, è facile da implementare e mantenere e non si rompe quando cambia la grafica del sito. Inoltre permette di collegare tra loro le entità tramite identificativi."),
    ("I dati strutturati migliorano il posizionamento?",
     "Non sono un fattore di posizionamento diretto, ma aiutano Google e i motori AI a capire meglio i contenuti e possono generare risultati arricchiti, più visibili e cliccati."),
    ("Come si verificano i dati strutturati di un sito?",
     "Con il Test dei risultati avanzati di Google, lo Schema Markup Validator di Schema.org e i report sui miglioramenti in Google Search Console, che segnalano errori e avvisi."),
],
},
]

# Vecchi articoli sostituiti il 20/12/2026: slug -> destinazione del redirect 301 (vedi .htaccess)
OLD_SLUGS = {
    "aggiornamento-algoritmo-core-google": "insights/",
    "geo-generative-engine-optimization-guida": "insights/sito-hotel-brand-reputation",
    "core-web-vitals-guida": "insights/core-web-vitals-importanza",
    "eeat-autorevolezza-google": "insights/sito-hotel-brand-reputation",
    "seo-tecnica-errori-comuni": "insights/seo-basics-fondamenta",
    "link-building-strategie": "insights/",
    "schema-markup-rich-snippet": "insights/dati-strutturati-json-ld",
    "seo-locale-guida": "insights/",
    "scegliere-cms-seo": "insights/",
}
