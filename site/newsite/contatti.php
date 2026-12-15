<?php
// Octoseo: invio del modulo contatti a info@octoseo.it
// Usa la funzione mail() di PHP del server SiteGround: nessuna password nel codice.

declare(strict_types=1);

const DESTINATARIO = 'info@octoseo.it';
const MITTENTE     = 'info@octoseo.it';   // deve essere un indirizzo del dominio
const MAX_INVII_ORA = 5;                  // per indirizzo IP

$ajax = isset($_SERVER['HTTP_X_REQUESTED_WITH']) && $_SERVER['HTTP_X_REQUESTED_WITH'] === 'fetch';

function rispondi(bool $ok, string $msg, bool $ajax): void {
    if ($ajax) {
        header('Content-Type: application/json; charset=utf-8');
        http_response_code($ok ? 200 : 400);
        echo json_encode(['ok' => $ok, 'message' => $msg], JSON_UNESCAPED_UNICODE);
    } else {
        header('Location: contatti.html?' . ($ok ? 'inviato=1' : 'errore=1'), true, 303);
    }
    exit;
}

function campo(string $k, int $max = 200): string {
    $v = isset($_POST[$k]) ? (string)$_POST[$k] : '';
    $v = trim(str_replace(["\r", "\0"], '', $v));
    return mb_substr($v, 0, $max);
}

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') {
    header('Location: contatti.html', true, 303);
    exit;
}

// Antispam 1: campo nascosto che solo i bot compilano
if (campo('website2') !== '') {
    rispondi(true, 'Grazie, ti risponderemo al più presto.', $ajax); // finto successo
}

// Antispam 2: il modulo deve restare aperto almeno 3 secondi
$t = (int)campo('t', 20);
$ora = (int)round(microtime(true) * 1000);
if ($t <= 0 || ($ora - $t) < 3000 || ($ora - $t) > 86400000) {
    rispondi(false, 'Invio non riuscito. Ricarica la pagina e riprova, oppure scrivi a ' . DESTINATARIO . '.', $ajax);
}

// Antispam 3: limite di invii per IP
$ip = $_SERVER['REMOTE_ADDR'] ?? 'x';
$file = sys_get_temp_dir() . '/octoseo_form_' . md5($ip);
$storico = [];
if (is_file($file)) {
    $storico = array_filter(array_map('intval', explode(',', (string)@file_get_contents($file))), fn($x) => $x > time() - 3600);
}
if (count($storico) >= MAX_INVII_ORA) {
    rispondi(false, 'Hai già inviato diverse richieste. Riprova più tardi o scrivi a ' . DESTINATARIO . '.', $ajax);
}

$nome      = campo('nome', 80);
$cognome   = campo('cognome', 80);
$email     = campo('email', 150);
$telefono  = campo('telefono', 40);
$azienda   = campo('azienda', 150);
$sito      = campo('sito', 200);
$servizio  = campo('servizio', 100);
$messaggio = campo('messaggio', 5000);
$privacy   = campo('privacy', 10);

if ($nome === '' || $cognome === '' || $messaggio === '' || $privacy === '') {
    rispondi(false, 'Compila tutti i campi obbligatori e accetta la privacy policy.', $ajax);
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    rispondi(false, 'L\'indirizzo email non sembra valido.', $ajax);
}

// Niente a capo nei campi usati nelle intestazioni (evita header injection)
$pulisci = fn(string $s) => preg_replace('/[\r\n]+/', ' ', $s);
$nomeCompleto = $pulisci("$nome $cognome");

$righe = [
    'Nuova richiesta dal sito octoseo.it',
    '',
    "Nome: $nome $cognome",
    "Email: $email",
    $telefono !== '' ? "Telefono: $telefono" : null,
    $azienda  !== '' ? "Struttura/azienda: $azienda" : null,
    $sito     !== '' ? "Sito web: $sito" : null,
    $servizio !== '' ? "Servizio di interesse: $servizio" : null,
    '',
    'Messaggio:',
    $messaggio,
    '',
    '---',
    'Inviato il ' . date('d/m/Y H:i') . ' da IP ' . $ip,
];
$corpo = implode("\n", array_filter($righe, fn($r) => $r !== null));

$oggetto = 'Richiesta dal sito' . ($servizio !== '' ? ' - ' . $pulisci($servizio) : '') . ' - ' . $nomeCompleto;
$oggetto = '=?UTF-8?B?' . base64_encode($oggetto) . '?=';

$headers = [
    'From: =?UTF-8?B?' . base64_encode('Sito Octoseo') . '?= <' . MITTENTE . '>',
    'Reply-To: =?UTF-8?B?' . base64_encode($nomeCompleto) . '?= <' . $pulisci($email) . '>',
    'MIME-Version: 1.0',
    'Content-Type: text/plain; charset=UTF-8',
    'Content-Transfer-Encoding: 8bit',
    'X-Mailer: Octoseo',
];

$inviato = @mail(DESTINATARIO, $oggetto, $corpo, implode("\r\n", $headers), '-f' . MITTENTE);

if (!$inviato) {
    rispondi(false, 'Al momento non riusciamo a inviare il messaggio. Scrivici direttamente a ' . DESTINATARIO . '.', $ajax);
}

$storico[] = time();
@file_put_contents($file, implode(',', $storico));

rispondi(true, 'Grazie! Abbiamo ricevuto la tua richiesta e ti risponderemo entro un giorno lavorativo.', $ajax);
