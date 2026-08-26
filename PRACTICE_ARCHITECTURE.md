# Architettura delle aree di pratica

Tassonomia adottata: quella del brief, con due aggiustamenti di etichetta (non di perimetro) per chiarezza SEO e home.

## Macro-practice e pagine

| Macro-practice | Pagine | Rationale |
|---|---|---|
| Persona, famiglia e patrimonio | `pianificazione-successoria.html`, `diritto-successorio.html`, `separazioni-patrimoniali.html`, `cittadinanza-iure-sanguinis.html` | Stesso cliente privato: atti in vita, successione, crisi familiare, status. La cittadinanza resta qui perché è procedimento di status, non un practice group «immigration» autonomo. |
| Responsabilità sanitaria | `responsabilita-medica.html` | Tolta dal cluster famiglia: Gelli-Bianco, ATP e danno grave hanno intent e linking distinti. |
| Reputazione e frodi digitali | `reputazione-digitale.html`, `truffe-online.html` | Due verticali complementari (contenuto lesivo vs trasferimento di denaro), entrambe collegate a Cyber & Data. |
| Immobili e proprietà | `edilizia-e-proprieta.html`, `immobiliare-pregio.html` | Titolo urbanistico vs acquisto di pregio. Collegate a Energy quando il vincolo o l'opera è infrastrutturale. |
| Contenzioso tributario e incentivi | `accertamenti-fiscali.html`, `contenzioso-rd.html`, `fondo-nuove-competenze.html` | Stesso mondo di atti pubblici e misure: ricorso, recupero R&S, bando FNC. FNC non è un contenzioso, ma vive sullo stesso cluster fiscale/incentivi. |
| Energia e industrie strategiche | `accise-gas-naturale.html` | Già collegata da `energia-infrastrutture.html`. ARISGAN è una verticale su accise, non un duplicato del practice group Energy. |

LexRisk e Smart Legal Platform restano **prodotti**, in fascia distinta sulla home, non una settima area professionale.

Nessuna modifica di perimetro rispetto al brief. Unica variazione: «Healthcare liability» e «Energy» hanno un cluster home proprio invece di essere sepolti in «persona» o «immobili, fisco e impresa». Vantaggio: discoverability e coerenza semantica. Rischio: cluster con una sola voce; accettato perché l'alternativa era di nuovo un raggruppamento eterogeneo.

## Internal linking

Ogni verticale punta a 2–3 sorelle del cluster e a 1 practice principale.

| Da | Verso |
|---|---|
| Pianificazione | Successorio, separazioni, immobiliare, Corporate |
| Successorio | Pianificazione, separazioni, cittadinanza, accertamenti |
| Separazioni | Pianificazione, successorio, immobiliare, Corporate |
| Medica | Disputes, accertamenti, successorio, home competenze |
| Cittadinanza | Successorio, pianificazione, immobiliare, Corporate |
| Reputazione | Truffe, Cyber, articolo dati 2026, Disputes |
| Truffe | Articolo crypto, reputazione, Cyber, accertamenti |
| Edilizia | Immobiliare, Energy, Disputes, pianificazione |
| Immobiliare | Edilizia, pianificazione, separazioni, Corporate |
| Accertamenti | R&S, Disputes, FNC, accise |
| R&S | Accertamenti, Disputes, FNC, Technology & AI |
| FNC | Accertamenti, R&S, Corporate, Disputes |
| Accise | Energy, accertamenti, Disputes, edilizia |

Le 6 practice principali avevano già i ponti utili (`energia` → accise/edilizia; `cyber` → reputazione/truffe; `disputes` → R&S/accertamenti; `corporate` → pianificazione). Non sono stati aggiunti link ridondanti.

## Home

- Titolo sezione: **Aree di pratica** (id `legacy-title` invariato per non rompere `index-en.html#legacy-title`).
- Sei cluster professionali + fascia navy **Legal innovation e prodotti**.
- Griglia 3 colonne da 1100px, 2 sotto, 1 su mobile.
- Home EN: nota aggiornata, senza linguaggio da «aree secondarie».

## Hreflang

- 6 practice: coppie IT/EN reciproche, invariate.
- 13 verticali: solo `it` + `x-default` sull'URL proprio. Nessun gemello EN inventato.
