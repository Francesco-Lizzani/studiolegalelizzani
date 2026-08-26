# Verifica del sito in produzione — 24 agosto 2026

Ventiquattro pagine esaminate una per una da revisori indipendenti su
contenuto, markup, SEO, accessibilità e deontologia forense. Ogni rilievo è
stato poi sottoposto a un secondo controllo, incaricato di **refutarlo**:
su 134 rilievi grezzi ne sono sopravvissuti 117.

Nessun rilievo bloccante: il sito è pubblicabile e utilizzabile.

| Gravità | Numero |
|---|---|
| Bloccante | 0 |
| Seria | 47 |
| Minore | 57 |
| Cosmetica | 13 |

---

## 1 · Difetti di composizione — **corretti**

Erano difetti del generatore, non del contenuto. Sono stati corretti alla
radice: la stessa causa non può ripresentarsi su un'altra pagina.

| Difetto | Causa | Correzione |
|---|---|---|
| `reputazione-digitale`: dieci fasi invece di cinque, numerate 01·02·02·04·03… | Il selettore pescava sia `.process-item` sia `.process-content`, che è dentro il primo: ogni fase contata due volte | Scarto degli elementi annidati in `extract.py` |
| Sommari di sezione stampati due volte, in cinque pagine | Il paragrafo `.section-sub` era raccolto sia come sommario sia come prosa | Il sommario è escluso dalla prosa |
| `diritto-successorio`: due sezioni consecutive con lo stesso `<h2>` | La sezione con la tabella lasciava la propria prosa a una seconda sezione omonima | La prosa sta sopra la tabella, nella stessa sezione |
| `lex-risk-intelligence`: colonna «Corrispettivo» senza importi | L'importo è in `.pricing-amount`, che non contiene la stringa «price» cercata | Selettori corretti: ora € 1.650 e € 5.000 compaiono |
| `smart-platform`: § 01 e § 07 identici | La stessa prosa faceva da approccio e da sommario della metodologia | Assegnazione esclusiva |
| `space-law`: ancore dell'indice tagliate a metà parola | Troncamento a 48 caratteri secco | Taglio al confine di parola |
| Etichette di navigazione tronche («Le quote dei legittimari a») | Stesso troncamento secco | Taglio al confine di parola, con ellissi |
| Pagine inglesi con interfaccia italiana | La cornice era scritta in italiano una volta sola | Tabella di stringhe per lingua: link di salto, navigazione, piè di pagina e pannello dei cookie ora in inglese |
| Commenti di lavorazione pubblicati nel sorgente | Passavano dal modello alla cartella pubblicata | Spogliati in composizione: restano nel modello |
| Dieci titoli oltre i 65 caratteri | Ereditati dal sito precedente | Diciannove titoli riscritti a mano in `curatela.py` |

## 2 · Rimandi a strumenti rimossi — **corretti**

Frasi che rinviavano a chatbot, questionari o sezioni non più pubblicati:
il sito si contraddiceva da solo.

| Pagina | Correzione | Perché |
|---|---|---|
| `diritto-successorio` | frase rimossa: «Per una prima verifica orientativa, l'assistente AI è dispon…» | Rinviava al chatbot rimosso, e la pagina stessa dichiara poco sopra che l'assistente non è pubblicato: il sito si smentiva da solo. |
| `reputazione-digitale` | frase riscritta: «Non aspettare: contattaci o interroga LexShield AI ora.…» | Invitava a interrogare un assistente che il sito dichiara attivabile solo su richiesta. |
| `fondo-nuove-competenze` | frase rimossa: «(Light/Pro/Enterprise)…» | Citava tre livelli di servizio che nella pagina non sono descritti da nessuna parte: un rinvio a un listino inesistente. |
| `smart-platform` | frase riscritta: «Radicalmente diversa dal mercato. Testa subito l'MVP.…» | La descrizione per i motori di ricerca prometteva una prova immediata della piattaforma che nella pagina non c'è, e conteneva una comparazione con il mercato. |
| `pianificazione-successoria` | frase riscritta: «Pianificazione Successoria e Passaggio Generazionale | Studi…» | 85 caratteri: Google ne mostra circa 60 e troncava il nome dello Studio. |
| `smart-platform` | sezione `#mvp` non pubblicata | Il § «Testa la piattaforma adesso» annunciava una prova interattiva che non è stata trasferita insieme agli altri strumenti automatici. Una sezione che promette e non mantiene è peggio di una sezione assente. |

---

## 3 · Deontologia forense — **da decidere**

L'art. 35 del Codice Deontologico Forense esclude l'informazione comparativa
con altri professionisti e quella suggestiva o ingannevole. Il contenuto qui
sotto era **già pubblicato** e non è stato modificato: il mandato è di forma,
e la scelta spetta all'Avv. Lizzani. La verifica lo elenca per intero perché
possa essere deciso in una passata sola.

### `accise-gas-naturale.html` — 2

- **Comparazione esplicita con gli altri studi nel cappello della sezione § 06**
  > «offre una combinazione di competenze che nessun altro studio generalista può eguagliare»
- **Sezione § 05 interamente costruita su qualificazioni elogiative**
  > «L'Avv. Campese ha sviluppato una expertise di assoluta eccellenza nel diritto del gas naturale e dell'energia in generale»

### `contenzioso-rd.html` — 4

- **Titolo di sezione comparativo: «Quello che nessun altro studio può offrire»**
  > «<h2 class="d3 band-head__title">Quello che nessun altro studio può offrire</h2>»
- **«Nessun altro studio la svolge con questa profondità» nella fase 02**
  > «Questa è la fase più innovativa del nostro approccio: nessun altro studio la svolge con questa profondità.»
- **Rivendicazione di primato «per la prima volta» nell'occhiello di apertura**
  > «È una partita che richiede una difesa che unisca — per la prima volta — vera competenza giuridica tributaria e solida conoscenza scientifica.»
- **Giudizio denigratorio sull'operato degli altri studi tributari**
  > «Quasi tutti gli studi tributari affrontano questi contenziosi solo con argomenti giuridici»

### `fondo-nuove-competenze.html` — 3

- **Percentuale di successo dichiarata in grassetto nella metodologia**
  > «100% di approvazione sull'ultimo bando.»
- **La stessa percentuale di successo ripetuta nella FAQ 07 e nei dati strutturati**
  > «Sull'ultimo bando, il 100% delle domande presentate è stato approvato.»
- **Nomi di aziende usati come referenze commerciali**
  > «Il gruppo di lavoro con cui collaboriamo ha ottenuto dal Ministero del Lavoro l'approvazione di centinaia di progetti per realtà come Autogrill, Leroy»

### `index.html` — 6

- **Affermazione di primato nella prima frase della home**
  > «Il primo studio legale in Italia che unisce competenza giuridica e formazione scientifica autentica in intelligenza artificiale, diritto dello spazio,»
- **La stessa affermazione di primato è cablata nei dati strutturati e nelle anteprime social**
  > «Il primo studio in Italia che unisce competenza giuridica e formazione scientifica.»
- **Rivendicazione di unicità rispetto agli altri studi nella sezione «Lo Studio»**
  > «Lo Studio Legale Lizzani si distingue per un approccio unico nel panorama legale italiano»
- **Comparazione con la generalità degli studi italiani nella fascia delle cifre di apertura**
  > «Fra i pochi studi italiani con formazione scientifica interna»
- **Comparazione economica con gli altri operatori del mercato legale**
  > «a costi inferiori al mercato tradizionale»
- **Qualificazione elogiativa assoluta nel titolo di una pubblicazione**
  > «Smart Legal Platform: consulenza giuridica personalizzata, automatica e sempre performante»

### `lex-risk-intelligence.html` — 3

- **Affermazione di primato: «Il primo sistema italiano»**
  > «Il primo sistema italiano di <strong>calcolo e monitoraggio del rischio legale</strong> basato sui più potenti strumenti di AI generativa»
- **Comparazione con le tariffe orarie di mercato**
  > «A tariffe orarie di mercato (€ 250–400/h), il livello di assistenza erogato corrisponderebbe a 20+ ore/mese di consulenza fatturate a parte.»
- **Superlativo elogiativo: «i più potenti strumenti di AI generativa»**
  > «basato sui più potenti strumenti di AI generativa»

### `reputazione-digitale.html` — 1

- **Registro elogiativo: «difesa d'élite», «servizi legali premium»**
  > «<h2 class="d3 band-head__title">Tre pilastri di una difesa d'élite</h2>»

### `responsabilita-medica.html` — 1

- **Invito a diffidare di altri professionisti nella risposta sulla quantificazione del danno**
  > «Diffida da chi promette cifre prima della perizia.»

### `smart-platform.html` — 5

- **Tabella comparativa con i servizi di altri professionisti**
  > «<th scope="col">Consulenza tradizionale</th><th scope="col">Piattaforme legal tech generiche</th><th scope="col">Smart Platform Lizzani</th>»
- **Affermazione di unicità: «Un'offerta senza equivalenti»**
  > «Un'offerta senza equivalenti»
- **Comparazione denigratoria con la consulenza legale tradizionale**
  > «La consulenza legale tradizionale è costosa, generica e reattiva. Le piattaforme legal tech generaliste sono economiche ma prive di specializzazione r»
- **Comparazione sui costi con il mercato tradizionale**
  > «a costi radicalmente inferiori al mercato tradizionale»
- **Titolo di pagina con qualificazione elogiativa: «Sempre Performante»**
  > «Consulenza Giuridica <em>Personalizzata, Automatica e Sempre Performante</em>»

---

## 4 · Contenuto giuridico — **da verificare**

Rilievi di merito sul testo, tutti ereditati dal sito precedente. **Non sono
stati corretti**: cambiano ciò che lo Studio afferma sul diritto vigente e
richiedono la firma dell'Avvocato. Le date di riferimento vanno controllate
sulla fonte prima di intervenire.

### `accertamenti-fiscali.html` — Il reclamo-mediazione è presentato come obbligatorio, ma è stato abrogato dal 2024

> «Obbligatorio per controversie sotto €50.000 (art. 17-bis D.Lgs. 546/1992)»

**Rimedio proposto.** Eliminare la scheda «90 gg Reclamo-mediazione» dalle figure e la voce dai «Termini critici», e riscrivere la card 03 senza il riferimento all'art. 17-bis. Se si vuole conservare una nota storica, formularla al passato indicando espressamente l'abrogazione a opera del D.Lgs. 220/2023 per i ricorsi notificati dal 1° gennaio 2024.

### `accertamenti-fiscali.html` — La FAQ 04 spiega il reclamo-mediazione come vigente e ne attribuisce la modifica alla riforma sbagliata

> «Se non si raggiunge un accordo entro 90 giorni, il reclamo si converte in ricorso. È stato modificato dalla riforma 2022.»

**Rimedio proposto.** Riscrivere la FAQ 04 (per esempio «Il reclamo-mediazione è ancora obbligatorio?») spiegando che l'istituto è stato abrogato dal D.Lgs. 220/2023 per i ricorsi notificati dal 1° gennaio 2024 e che oggi il ricorso si propone direttamente. Aggiornare in modo identico la voce corrispondente nello script application/ld+json, altrimenti il dato superato resta indicizzato.

### `accertamenti-fiscali.html` — Termini di accertamento: il «raddoppio» per violazione penale è stato soppresso

> «Art. 43 D.P.R. 600/1973: 5 anni dichiarazione (7 in caso di omessa, 8 in caso di violazione penale)»

**Rimedio proposto.** Rimuovere l'inciso «8 in caso di violazione penale» lasciando i due termini vigenti, oppure sostituirlo con una nota che chiarisca che il raddoppio dei termini per violazione penale è stato abolito per i periodi d'imposta dal 2016 e sopravvive solo per le annualità anteriori ancora accertabili.

### `cittadinanza-iure-sanguinis.html` — Il principio di eguaglianza è attribuito all'art. 1 della Costituzione anziché all'art. 3

> «L'articolo 1 della Costituzione (1948) ha introdotto l'eguaglianza tra uomo e donna.»

**Rimedio proposto.** Correggere in «L'articolo 3 della Costituzione (1948) ha introdotto l'eguaglianza tra uomo e donna», e riportare la stessa correzione nella voce corrispondente dello script application/ld+json.

### `edilizia-e-proprieta.html` — Tolleranze costruttive: la scala percentuale è invertita e manca la riforma Salva Casa

> «Per superfici minori la percentuale scende progressivamente.»

**Rimedio proposto.** Aggiornare la FAQ 04 e la card 02 all'art. 34-bis nella versione vigente, indicando che la tolleranza cresce al ridursi della superficie dell'unità immobiliare e citando il D.L. 69/2024 accanto al d.l. 76/2020. Riportare la correzione anche nel blocco application/ld+json.

### `cittadinanza-iure-sanguinis.html` — Riduzioni del termine di residenza per la naturalizzazione indicate in modo inesatto

> «ridotti a 4 per UE, 5 per stranieri minorenni adottati o nati in Italia»

**Rimedio proposto.** Riformulare l'inciso distinguendo le ipotesi: 4 anni per i cittadini UE, 5 anni per apolidi, rifugiati e stranieri adottati da maggiorenni, con rinvio separato all'art. 3 per i minori adottati e all'art. 4 co. 2 per i nati in Italia.

### `space-law.html` — Il link alla Gazzetta Ufficiale della L. 7/2023 non risolve ad alcun atto

> «<a href="https://www.gazzettaufficiale.it/eli/id/2023/01/23/23G00006/SG">Legge 2 gennaio 2023, n. 7</a>»

**Rimedio proposto.** Verificare su Normattiva gli estremi effettivi della legge italiana in materia di attività spaziali e sostituire l'URL con un permalink che risolva; controllare tutti i rinvii normativi delle pubblicazioni con un test automatico di risoluzione prima della pubblicazione.

### `ai-governance-legal-tech.html` — L'Executive Order 14110 è presentato come quadro statunitense vigente su una pagina datata 24 agosto 2026

> «Il 30 ottobre 2023, il Presidente Biden ha firmato l'Executive Order on Safe, Secure, and Trustworthy AI (EO 14110), che ha imposto ai fornitori di sistemi AI "dual use foundation model" l'o»

**Rimedio proposto.** Aggiornare il § 2.1 dando conto della revoca dell'EO 14110 e del quadro statunitense successivo, oppure riformulare il passaggio in chiave dichiaratamente storica; allineare la data di ultima revisione a una revisione sostanziale effettiva, su entrambe le lingue.

---

## 5 · Rilievi minori e cosmetici

Restano 70 rilievi di rifinitura
(lunghezza delle descrizioni, sfumature di microcopy, dettagli di marcatura)
che non incidono sull'uso del sito né sulla sua correttezza. L'elenco completo
con le prove testuali è nel resoconto della verifica.

© 2026 Studio Legale Lizzani
