# Studio Legale Lizzani — pacchetto di pubblicazione

Cartella pronta da caricare su Hostinger. Sono file statici: nessuna
installazione, nessun database, nessuna fase di compilazione sul server.

Composta il **24 agosto 2026** dal sistema di design «Doppio Registro».

---

## 0 · Da fare per prima cosa — un file con dati personali è esposto

Al 24 agosto 2026 l'indirizzo **`https://studiolegalelizzani.com/contact-leads.csv`**
risponde con codice **200** e restituisce il file: è il registro delle richieste
arrivate dal modulo contatti e contiene **nome, email, telefono, testo del
messaggio, indirizzo IP e browser** di chi ha scritto allo Studio. Chiunque ne
indovini il nome può scaricarlo. Il file era scritto dentro `public_html` da
`send-mail.php`.

Nel pacchetto il difetto è corretto — `send-mail.php` scrive ora fuori dalla
radice del sito e `.htaccess` nega comunque l'accesso ai file `.csv` — ma
**caricare il pacchetto non elimina il file già presente sul server**.

Ordine delle operazioni, prima di tutto il resto:

1. **Scarica** `contact-leads.csv` dal Gestore file: sono richieste di
   clienti, vanno conservate, non perse.
2. **Cancellalo** da `public_html`.
3. **Verifica** che l'indirizzo risponda `404` una volta caricato il pacchetto.
4. **Valuta la notifica.** Un'esposizione di questo tipo è una violazione di
   dati personali ai sensi dell'`art. 4 n. 12` del Regolamento. Vanno
   valutati l'art. 33 (notifica al Garante entro 72 ore dalla conoscenza) e
   l'art. 34 (comunicazione agli interessati). Elementi utili alla valutazione:
   da quanto tempo il file era raggiungibile, quante righe conteneva, se i
   messaggi contenevano categorie particolari di dati — verosimile, viste le
   materie trattate. **La valutazione spetta al titolare**: qui è segnalata,
   non decisa. In ogni caso va annotata nel registro delle violazioni, anche
   se si conclude per la non notificabilità.

---

## 1 · Come si pubblica

**hPanel di Hostinger → Gestore file → `public_html`**

1. Fai un backup di `public_html`: comprimi la cartella dal Gestore file e
   scarica l'archivio. Serve a poter tornare indietro in un minuto.
2. Carica il contenuto di questa cartella dentro `public_html`, **non la
   cartella stessa**: `index.html` deve trovarsi nella radice, non in una
   sottocartella.
3. Sovrascrivi quando il gestore lo chiede.
4. Verifica che `.htaccess` sia stato caricato: è un file nascosto e alcuni
   client FTP lo saltano. Nel Gestore file di Hostinger va attivata l'opzione
   «Mostra file nascosti».

Via FTP/SFTP la destinazione è la stessa: `/public_html/`.

### Subito dopo la pubblicazione

- Apri il sito in una finestra anonima e controlla che compaia il pannello del
  consenso ai cookie.
- Prova il modulo contatti della home: arriva ancora a `send-mail.php`.
- In Google Search Console, invia di nuovo `sitemap.xml`.
- Se usi Cloudflare o la cache di Hostinger, svuotala: i fogli di stile hanno
  lo stesso nome di prima.

---

## 2 · File da rimuovere dal server

Con la rimozione dei chatbot questi file non servono più e **restano
raggiungibili finché non vengono cancellati a mano** — non basta non
richiamarli dalle pagine:

| File | Perché va rimosso |
|---|---|
| `claude-proxy.php` | Inoltrava le richieste dei chatbot all'API. Espone una chiave. |
| `claude-key.php` | Contiene la chiave API. |
| `briefing-store.php` | Riceveva il questionario guidato di LexRisk. |
| `briefing-pdf.php` | Generava il PDF del questionario. |
| `contact-leads.csv` | **Scaricabile da chiunque.** Vedi § 0: prima scaricalo, poi cancellalo. |

**La chiave API va anche revocata** dalla console Anthropic: un file cancellato
dal server non revoca una credenziale che è già stata pubblicata.

Restano invece necessari: `send-mail.php` (modulo contatti, incluso nel
pacchetto) e i file di configurazione dell'hosting.

---

## 3 · Che cosa contiene

```
24 pagine HTML
├── index.html                       home
├── 13 aree di pratica               dalla pianificazione patrimoniale alle truffe online
├── 2 pagine di prodotto             LexRisk AI · Smart Legal Platform
├── 4 pubblicazioni                  2 saggi × 2 lingue, ciascuno con indirizzo proprio
├── 3 pagine legali                  privacy · cookie · note legali
└── 404.html                         pagina di errore con l'indice delle aree

assets/                              5 file, 110 KB in tutto
├── tokens.css                       colore, tipografia, spazio, geometria
├── base.css                         reset e primitive
├── components.css                   28 componenti
├── site.js                          6 KB, senza dipendenze
└── i18n-en.js                       dizionario inglese della home

file di servizio
├── .htaccess                        compressione, cache, intestazioni di sicurezza, HTTPS
├── sitemap.xml · robots.txt · llms.txt
├── favicon.svg · apple-touch-icon.png · site.webmanifest
├── og-image.png                     anteprima social, sul marchio dello Studio
├── marchio-lizzani.png              lettering su trasparenza, per il piè di pagina
├── logo-lizzani.png                 marchio integrale, per i dati strutturati
└── send-mail.php                    modulo contatti
```

Nessuna richiesta a servizi esterni tranne Google Fonts. Il pixel di Meta parte
soltanto dopo un consenso esplicito.

---

## 4 · Le informative legali: che cosa è stato compilato e su quale base

I segnaposto `[DA CONFERMARE]` non ci sono più. Ogni campo è stato risolto su
un dato verificato o su una determinazione motivata, che qui è esposta perché
possa essere controllata: le informative sono documenti del titolare, non del
progettista.

| Campo | Come è stato risolto | Fonte |
|---|---|---|
| **Fornitore di hosting** | Hostinger operations, UAB — Švitrigailos str. 34, LT-03230 Vilnius, Lituania | Intestazioni HTTP del sito (`platform: hostinger`) e privacy policy del fornitore |
| **Ubicazione dei server** | Germania, quindi nello Spazio economico europeo | Registrazione RIPE del blocco IP `92.113.16.0/21`, intestato a HOSTINGER-HOSTING, paese DE |
| **Durata dei log** | 30 giorni, salvo accertamento di illeciti | Il fornitore non pubblica una durata: è una **determinazione del titolare**, che come tale va impartita al responsabile (vedi sotto) |
| **DPO** | Non designato, con la motivazione per esteso | Art. 37 par. 1 del Regolamento e Linee guida WP243 rev. 01, che indicano espressamente come non di larga scala il trattamento di dati giudiziari da parte di un singolo avvocato |
| **Polizza RC** | Estremi comunicati al cliente al conferimento dell'incarico e su richiesta, non pubblicati | Art. 27 c. 4 CDF: pone un obbligo di **comunicazione al cliente**, non di pubblicazione |

**Una cosa da fare in hPanel.** La durata di 30 giorni dei log è una scelta del
titolare: va resa vera. In hPanel, sezione dei log di accesso, verifica la
rotazione impostata dal fornitore e allineala. Se il piano non consente di
configurarla, va corretto il numero nell'informativa, non lasciato lì.

### Cosa è cambiato oltre ai segnaposto

Le informative descrivevano un sito che non esiste più. Sono state riallineate
a ciò che il sito fa davvero:

- **Cookie policy.** Spariti dall'elenco `lex_lang`, `lex_briefing` e
  `fnc_session` — strumenti dei chatbot e del questionario, rimossi. Aggiunto
  `slz-consenso-v1`, che registra la scelta sul pannello ed è la prova del
  consenso richiesta dall'art. 7. Il § 3 non descrive più uno stato non
  conforme: descrive il blocco preventivo, che ora c'è. Tolto il riquadro
  «Nota per lo Studio, da rimuovere prima della pubblicazione».
- **Privacy policy.** Tolto il riferimento a cdnjs/Cloudflare, dipendenza che
  non esiste più. Il § 2.2 non dice più che i dati di navigazione servono a
  «ricavare informazioni statistiche»: non c'è alcuno strumento di analisi.
- **Il modulo contatti era descritto per metà.** Registra anche indirizzo IP,
  browser e orario per il contrasto agli invii automatici, e conserva una copia
  di riserva delle richieste su file. Ora è dichiarato, con base giuridica e
  durata di conservazione.

---

## 5 · Il marchio dello Studio nel sito

Il marchio fornito è un blocco: lastra navy piena, lettering bianco, quattro
righe di testo, rapporto 1,785:1. Vive su fondo scuro e solo lì. Non poteva
essere messo così com'è in una testata alta 64 px — le sue quattro righe
sarebbero state alte otto pixel l'una — né sulla carta del registro chiaro,
dove un rettangolo navy sarebbe un corpo estraneo.

È stato quindi scomposto, non ridisegnato. La palette è **campionata sul file**,
non reinterpretata: navy `#081C36`, grigio `#878881`, blu `#3B7AEB`.

| Dove | Che cosa compare |
|---|---|
| **Piè di pagina** | Il marchio per esteso, largo 240 px, su registro scuro: la resa per cui è stato disegnato. Il lettering è stato staccato dalla lastra e vive su trasparenza. |
| **Testata e cassetto** | Il monogramma: le parentesi quadre del sistema che racchiudono la «i» di LIZZANI — i tre quadrati sovrapposti bianco, grigio, blu. Cita il marchio invece di sostituirlo, e a 30 px resta leggibile. |
| **Scheda social** | `og-image.png` ricostruita sulla lastra navy del marchio, con il lettering vero. È l'immagine che compare quando qualcuno condivide una pagina. |
| **Icona del browser** | Derivata dallo stesso monogramma, su lastra navy. Verificata a 96, 32 e 16 px. |
| **Dati strutturati** | `logo-lizzani.png`, il marchio integrale, dichiarato come `logo` dell'organizzazione: è quello che Google può usare nel pannello di conoscenza. |

**Una nota sui colori.** Il blu del marchio (`#3B7AEB`) e l'accento
dell'interfaccia (`#0F5468`, il teal del sistema) sono due famiglie diverse. È
voluto: un marchio non segue la palette dell'interfaccia, la precede. Il blu
compare solo dentro il monogramma e nel marchio, mai come colore di comando.
Sulla carta misura 3,63:1 — abbastanza per un elemento grafico (WCAG 1.4.11
chiede 3:1), non abbastanza per portare testo, ed è marcato `[NON-TESTO]` fra
i token.

Se un giorno si volesse allineare l'interfaccia al blu del marchio, va rifatta
la verifica dei contrasti su tutta la scala: `#3B7AEB` non regge come colore di
testo su carta.

Gli asset si rigenerano dal file originale con `python marchio.py`, dentro
`restyling-2026/build/`. Sostituendo `logo-lizzani.png` e ricomponendo, tutto
il sito si aggiorna.

---

## 6 · Punti che richiedono una decisione dell'Avv. Lizzani

> **L'elenco completo è in `VERIFICA-24-AGOSTO.md`**, dentro questa cartella:
> ventiquattro pagine esaminate una per una, 117 rilievi confermati dopo un
> controllo incrociato, nessuno bloccante. I difetti di composizione sono già
> corretti; restano da decidere venticinque punti di deontologia forense e otto
> di contenuto giuridico, tutti ereditati dal sito precedente.

Il mandato era di forma. Questi punti riguardano il contenuto e sono stati
**segnalati, non modificati**.

1. **Claim di primato.** «Il primo studio legale in Italia che…» compare
   nell'apertura della home, nella descrizione `LegalService` dei dati
   strutturati, nell'Open Graph e nella Twitter Card. La stessa formula appare
   su LexRisk AI: «il primo sistema italiano di calcolo e monitoraggio del
   rischio legale». L'art. 35 del Codice Deontologico Forense esclude
   l'informazione elogiativa e comparativa. Una riformulazione alternativa è
   pronta nel § 04 di `restyling-2026/direzione-artistica.html`: se si adotta,
   va cambiata in **tutti** i punti elencati.

2. **«100% approvazione ultimo bando»** su Fondo Nuove Competenze e
   **«Quello che nessun altro studio può offrire»** su Contenzioso R&S. Sono
   una percentuale di risultato e un'affermazione comparativa. Contenuto già
   pubblicato: trasferito così com'è.

3. **Contraddizione interna su LexRisk.** L'elenco delle funzionalità dice che
   i modelli «stimano probabilità di esito»; l'avvertenza accanto dice che il
   punteggio non misura la probabilità di esito. Una delle due va cambiata.

4. **LexRisk AI a 1.650–5.000 €/mese sotto insegna professionale.** Separazione
   fra attività forense e attività d'impresa: è una valutazione societaria, non
   una scelta grafica.

5. **Data di revisione.** Ogni scheda tecnica e ogni prospetto porta
   «24 agosto 2026». È la data di composizione, **non di una revisione
   giuridica verificata**. Va confermata o corretta prima di pubblicare: una
   data sbagliata su un prospetto di termini processuali è peggio di nessuna
   data. Si cambia in `restyling-2026/build/sito.py` (`REVISIONE`).

---

## 7 · Come si rigenera

Il sito non si modifica a mano: si modifica il contenuto e si ricompone.

```bash
cd restyling-2026/build
python build.py
```

La composizione riscrive `dist-hostinger/` e in coda esegue i controlli:
collegamenti, ancore, dati strutturati, residui di chatbot, titoli e
descrizioni. Se stampa «Nessun problema rilevato», il pacchetto è pubblicabile.

Controlli aggiuntivi:

```bash
python verifica_html.py ../../dist-hostinger    # struttura del markup
python verifica_link.py ../../dist-hostinger    # collegamenti e ancore
```

Dove si mette mano:

| Cosa cambia | File |
|---|---|
| Recapiti, gruppi di navigazione, ordine delle aree | `build/sito.py` |
| Scheda tecnica di un'area (autorità, clienti, lingue) | `build/curatela.py` |
| Testata, piè di pagina, consenso, dati strutturati | `build/partials.py` |
| Impaginazione di un'area o di un prodotto | `build/area.py` |
| Impaginazione di un saggio | `build/saggio.py` |
| Colore, tipografia, spazio | `assets/tokens.css` |
| Marchio, icone, scheda social | `build/marchio.py` (rigenera da `logo-lizzani.png`) |
| Componenti | `assets/components.css` |
| Testo di una pagina | `build/modelli/<pagina>.json` |

I modelli in `build/modelli/` sono stati estratti dalle pagine in produzione e
possono essere corretti direttamente: sono JSON leggibili.

---

© 2026 Studio Legale Lizzani — sistema di design «Doppio Registro» v1.1
