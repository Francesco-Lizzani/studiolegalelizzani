<?php
/**
 * Form Contatti — Studio Legale Lizzani
 * Riceve POST JSON dal form di contatto sulla landing page,
 * valida i dati, salva un backup CSV locale, invia email allo studio.
 *
 * REQUISITI HOSTING:
 *   - PHP 7.4+ (il rate limiting usa una funzione freccia)
 *   - funzione mail() abilitata (default su Aruba, IONOS, Hostinger, Register)
 *   - una cartella scrivibile SOPRA la radice del sito per il backup CSV
 *     (vedi slz_cartella_privata più sotto): il file contiene dati personali
 *     e non deve mai stare dentro public_html
 *
 * MIGRAZIONE A SMTP AUTENTICATO (futuro, per migliore deliverability):
 *   1. composer require phpmailer/phpmailer
 *   2. sostituire mail() con PHPMailer in modalità isSMTP() con credenziali
 *      del provider email dello studio (server, porta 587, STARTTLS, user, pass)
 *   3. usare un From autenticato (es. no-reply@studiolegalelizzani.com)
 */

// ── CORS & header ────────────────────────────────────────────────────────────
header('Content-Type: application/json; charset=utf-8');
header('X-Robots-Tag: noindex, nofollow');

// Accetta solo POST
if ($_SERVER['REQUEST_METHOD'] !== 'POST') {
    http_response_code(405);
    echo json_encode(['ok' => false, 'error' => 'Method not allowed']);
    exit;
}

// ── CONFIGURAZIONE ───────────────────────────────────────────────────────────
$TO_EMAIL    = 'avvfrancescolizzani@studiolegalelizzani.com';
$FROM_EMAIL  = 'no-reply@studiolegalelizzani.com';  // deve essere del dominio del sito per non finire spam
$FROM_NAME   = 'Sito Studio Lizzani';
/* ── DOVE FINISCE IL BACKUP DELLE RICHIESTE ──────────────────────────────────
   Il file conteneva nome, email, telefono, testo del messaggio, indirizzo IP e
   user agent, e stava in `public_html`: era scaricabile da chiunque ne
   indovinasse il nome. Ora viene scritto FUORI dalla radice del sito, che su
   Hostinger è la cartella che contiene `public_html`.

   L'ordine di tentativo è: cartella privata sopra la radice → cartella
   temporanea di sistema → nessun backup. In nessun caso si ricade nella radice
   del sito: perdere il backup è un disservizio, esporlo è una violazione. */
function slz_cartella_privata(): ?string
{
    $candidate = [dirname(__DIR__) . '/privato', sys_get_temp_dir() . '/lizzani-privato'];
    foreach ($candidate as $dir) {
        if (!is_dir($dir)) {
            @mkdir($dir, 0700, true);
        }
        if (is_dir($dir) && is_writable($dir)) {
            // Rete di sicurezza se un giorno la cartella finisse sotto la radice.
            $ht = $dir . '/.htaccess';
            if (!file_exists($ht)) {
                @file_put_contents($ht, "Require all denied\nDeny from all\n");
            }
            return $dir;
        }
    }
    return null;
}

$PRIVATE_DIR = slz_cartella_privata();
$CSV_FILE    = $PRIVATE_DIR ? $PRIVATE_DIR . '/contact-leads.csv' : null;
$RATE_LIMIT  = 5;                                    // max 5 invii dallo stesso IP in 10 minuti
$RATE_WINDOW = 600;                                  // secondi

// ── LETTURA INPUT (JSON o form-data) ─────────────────────────────────────────
$raw = file_get_contents('php://input');
$input = json_decode($raw, true);
if (!is_array($input)) {
    $input = $_POST;
}

// ── ANTI-BOT: HONEYPOT ───────────────────────────────────────────────────────
// Se il campo nascosto _hp è popolato, è un bot. Fingi successo e scarta.
if (!empty($input['_hp'])) {
    echo json_encode(['ok' => true, 'message' => 'OK']);
    exit;
}

// ── ANTI-BOT: RATE LIMITING per IP ───────────────────────────────────────────
// REMOTE_ADDR è il solo dato fornito dalla connessione TCP. X-Forwarded-For è
// controllabile dal mittente se il server non è dietro un proxy configurato e
// non viene quindi usato come identità del visitatore.
$ipCandidate = $_SERVER['REMOTE_ADDR'] ?? '';
$ip = filter_var($ipCandidate, FILTER_VALIDATE_IP) ? $ipCandidate : 'unknown';
$rateFile = sys_get_temp_dir() . '/lizzani-rl-' . md5($ip);
if (file_exists($rateFile)) {
    $rl = @json_decode(file_get_contents($rateFile), true) ?: [];
    $rl = array_filter($rl, fn($t) => $t > time() - $RATE_WINDOW);
    if (count($rl) >= $RATE_LIMIT) {
        http_response_code(429);
        echo json_encode(['ok' => false, 'error' => 'Troppe richieste. Riprova fra qualche minuto.']);
        exit;
    }
    $rl[] = time();
    @file_put_contents($rateFile, json_encode($rl));
} else {
    @file_put_contents($rateFile, json_encode([time()]));
}

// ── SANITIZE & VALIDATE ──────────────────────────────────────────────────────
function clean($s, $maxLen = 2000) {
    $s = is_string($s) ? $s : '';
    $s = trim($s);
    $s = str_replace(["\r\n", "\r"], "\n", $s);
    $s = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/', '', $s);  // strip control chars
    return mb_substr($s, 0, $maxLen, 'UTF-8');
}

$name    = clean($input['name']    ?? $input['nome'] ?? '', 120);
$email   = clean($input['email']   ?? '', 200);
$phone   = clean($input['phone']   ?? $input['telefono'] ?? '', 40);
$area    = clean($input['area']    ?? '', 120);
$message = clean($input['message'] ?? $input['messaggio'] ?? '', 4000);
$source  = clean($input['source']  ?? 'index', 50);
$privacy = !empty($input['privacy']);

// Valori controllati: impediscono che testo arbitrario finisca nell'oggetto
// dell'email o nei campi di classificazione del backup.
$allowedAreas = [
    'technology-ai',
    'corporate-commercial',
    'cyber-data',
    'space-deep-tech',
    'energy-infrastructure',
    'disputes-regulatory',
    'ai',
    'cybersecurity',
    'spazio',
    'energia',
    'edilizia',
    'reputazione',
    'successorio',
    'tributario',
    'altro',
];
if ($area !== '' && !in_array($area, $allowedAreas, true)) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Area di interesse non valida.']);
    exit;
}

$allowedSources = ['index', 'home-it', 'home-en'];
if (!in_array($source, $allowedSources, true)) {
    $source = 'index';
}

// Required fields
if ($name === '' || $email === '' || $message === '') {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Compila tutti i campi obbligatori (nome, email, messaggio).']);
    exit;
}

// Email format
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'Indirizzo email non valido.']);
    exit;
}

// Anti-injection nei header (CR/LF non possono finire nei campi che andranno negli header)
foreach ([$email, $name] as $v) {
    if (preg_match('/[\r\n]/', $v)) {
        http_response_code(400);
        echo json_encode(['ok' => false, 'error' => 'Caratteri non validi nei dati inviati.']);
        exit;
    }
}

// Privacy check
if (!$privacy) {
    http_response_code(400);
    echo json_encode(['ok' => false, 'error' => 'È necessario accettare l\'informativa privacy per inviare la richiesta.']);
    exit;
}

// ── SALVATAGGIO CSV (backup garantito anche se mail() fallisce) ──────────────
$row = [
    date('Y-m-d H:i:s'),
    $ip,
    $source,
    $name,
    $email,
    $phone,
    $area,
    str_replace("\n", ' | ', $message),
    $_SERVER['HTTP_USER_AGENT'] ?? '',
];

$csvOk = false;
$exists = $CSV_FILE !== null && file_exists($CSV_FILE);
$fp = $CSV_FILE !== null ? @fopen($CSV_FILE, 'a') : false;
if ($fp !== false) {
    if (flock($fp, LOCK_EX)) {
        if (!$exists) {
            // BOM UTF-8 per apertura corretta in Excel
            fwrite($fp, "\xEF\xBB\xBF");
            fputcsv($fp, ['datetime', 'ip', 'source', 'name', 'email', 'phone', 'area', 'message', 'user_agent']);
        }
        fputcsv($fp, $row);
        flock($fp, LOCK_UN);
        $csvOk = true;
    }
    fclose($fp);
}

// ── COMPOSIZIONE EMAIL ───────────────────────────────────────────────────────
$subjectArea = $area ? " · {$area}" : '';
$subject = "[Sito] Richiesta consulenza{$subjectArea} — " . mb_substr($name, 0, 40, 'UTF-8');

// Encode subject per UTF-8 (RFC 2047)
$subjectHeader = '=?UTF-8?B?' . base64_encode($subject) . '?=';

$body  = "Nuova richiesta di consulenza dal sito studiolegalelizzani.com\n";
$body .= "================================================================\n\n";
$body .= "Data:     " . date('d/m/Y H:i:s') . "\n";
$body .= "Origine:  " . ($source === 'index' ? 'Homepage' : $source) . "\n";
$body .= "IP:       {$ip}\n\n";
$body .= "── DATI DEL RICHIEDENTE ─────────────────────────\n\n";
$body .= "Nome:      {$name}\n";
$body .= "Email:     {$email}\n";
$body .= "Telefono:  " . ($phone !== '' ? $phone : '—') . "\n";
$body .= "Area:      " . ($area !== '' ? $area : '—') . "\n\n";
$body .= "── MESSAGGIO ────────────────────────────────────\n\n";
$body .= "{$message}\n\n";
$body .= "─────────────────────────────────────────────────\n";
$body .= "Per rispondere usa direttamente \"Rispondi\": il messaggio andrà a {$email}\n";
$body .= "Backup salvato: " . ($csvOk ? 'si' : 'no (verificare permessi cartella)') . "\n";

// Headers email
$headers = [];
$headers[] = "From: {$FROM_NAME} <{$FROM_EMAIL}>";
$headers[] = "Reply-To: " . (preg_match('/^[\x20-\x7E]+$/', $name) ? $name : 'Cliente') . " <{$email}>";
$headers[] = "Return-Path: {$FROM_EMAIL}";
$headers[] = "X-Mailer: PHP/" . phpversion();
$headers[] = "MIME-Version: 1.0";
$headers[] = "Content-Type: text/plain; charset=UTF-8";
$headers[] = "Content-Transfer-Encoding: 8bit";

$headersStr = implode("\r\n", $headers);

// ── INVIO EMAIL ──────────────────────────────────────────────────────────────
$mailSent = @mail($TO_EMAIL, $subjectHeader, $body, $headersStr, "-f{$FROM_EMAIL}");

// ── RISPOSTA JSON ────────────────────────────────────────────────────────────
if ($mailSent) {
    echo json_encode([
        'ok' => true,
        'message' => 'Richiesta inviata. Ti ricontatteremo entro 24 ore lavorative.',
    ]);
} elseif ($csvOk) {
    // mail() fallita, ma il backup CSV è salvato → l'utente sarà comunque ricontattato
    echo json_encode([
        'ok' => true,
        'backup_only' => true,
        'message' => 'Richiesta registrata. Ti ricontatteremo entro 24 ore. (Se preferisci, scrivi direttamente a avvfrancescolizzani@studiolegalelizzani.com).',
    ]);
} else {
    // Entrambi i canali falliti
    http_response_code(500);
    echo json_encode([
        'ok' => false,
        'error' => 'Impossibile registrare la richiesta. Scrivi direttamente a avvfrancescolizzani@studiolegalelizzani.com oppure chiama +39 347 645 7593.',
    ]);
}
