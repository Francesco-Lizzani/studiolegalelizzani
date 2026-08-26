# Audit SEO — sitemap XML (fase di inventario)

**Sito:** https://studiolegalelizzani.com/  
**Repository:** `studiolegalelizzani-sito-COMPLETO`  
**Data audit:** 26 agosto 2026  
**Metodo:** scansione ricorsiva del repository, parsing deterministico di tutti i `.html` in radice, lettura di `robots.txt`, `sitemap.xml`, `.htaccess`, `send-mail.php`, `assets/site.js`. Nessuna modifica al sito. Nessuna sitemap nuova.

## Come sono stati determinati gli URL pubblici

Il progetto è un **sito statico Apache/Hostinger**: i file HTML e PHP in radice coincidono con gli URL sotto `https://studiolegalelizzani.com/`.

- `index.html` è servito come document root (`DirectoryIndex` Apache). L’URL canonico dichiarato è `https://studiolegalelizzani.com/`.
- Ogni altro `nome.html` in radice corrisponde a `https://studiolegalelizzani.com/nome.html`.
- `.htaccess` forza HTTPS e reindirizza `www.` → host canonico (301). **Non** esiste rewrite da `/index.html` verso `/`.
- Non esistono framework, SPA o route generate da JavaScript/PHP. `assets/site.js` effettua solo navigazione tra file HTML esistenti (`index.html` / `index-en.html`) e POST al form.
- `i18n-en.js` **non è referenziato** da alcun HTML: il vecchio switch `?lang=en` non è una route implementata.
- I file `.md`, `.py`, `.json`, `.csv` sono bloccati da `.htaccess` (`Require all denied`) e **non** sono URL pubblici.

URL **non** inventati da nomi di cartelle interne (`assets/brand/`, `CARICA-*`, script Python): non sono pagine.

---

## 1. Inventario completo

### 1.1 File HTML in radice (39)

Tutti i `.html` del repository pubblico stanno in root. Nessun HTML in sottocartelle.

| Gruppo | File |
| --- | --- |
| Home | `index.html`, `index-en.html` |
| Practice group IT/EN (6 coppie) | `tecnologia-ai.html` / `technology-ai-en.html`; `corporate-commercial.html` / `corporate-commercial-en.html`; `cybersecurity-data.html` / `cybersecurity-data-en.html`; `spazio-deep-tech.html` / `space-deep-tech-en.html`; `energia-infrastrutture.html` / `energy-infrastructure-en.html`; `contenzioso-regolatorio.html` / `disputes-regulatory-en.html` |
| Aree legacy (solo IT) | `pianificazione-successoria.html`, `diritto-successorio.html`, `separazioni-patrimoniali.html`, `responsabilita-medica.html`, `cittadinanza-iure-sanguinis.html`, `edilizia-e-proprieta.html`, `immobiliare-pregio.html`, `accertamenti-fiscali.html`, `contenzioso-rd.html`, `fondo-nuove-competenze.html`, `accise-gas-naturale.html`, `reputazione-digitale.html`, `truffe-online.html` |
| Articoli / pubblicazioni | `protezione-dati-2026-obblighi-sanzioni-plicum.html`; `truffe-finanziarie-online-crypto-asset-recovery.html`; `ai-governance-legal-tech.html` / `ai-governance-legal-tech-en.html`; `space-law.html` / `space-law-en.html` |
| Prodotti / piattaforme | `lex-risk-intelligence.html`, `smart-platform.html` |
| Legali | `privacy-policy.html`, `cookie-policy.html`, `note-legali.html` |
| Tecnica | `404.html` (`ErrorDocument 404 /404.html`) |

### 1.2 Route non HTML

| Route | Natura | URL pubblico |
| --- | --- | --- |
| `send-mail.php` | endpoint POST JSON del form; GET → 405; `X-Robots-Tag: noindex, nofollow`; `robots.txt` Disallow | `https://studiolegalelizzani.com/send-mail.php` |
| `robots.txt` | file robots | `https://studiolegalelizzani.com/robots.txt` |
| `sitemap.xml` | sitemap attuale (38 `<loc>`) | `https://studiolegalelizzani.com/sitemap.xml` |
| `llms.txt` | sintesi per assistenti, non pagina HTML | `https://studiolegalelizzani.com/llms.txt` |
| `site.webmanifest` | manifest PWA | `https://studiolegalelizzani.com/site.webmanifest` |

### 1.3 Redirect

Da `.htaccess`:

- HTTP → HTTPS (`R=301`)
- `www.studiolegalelizzani.com` → `studiolegalelizzani.com` (`R=301`)
- Nessun redirect 301 tra URL interni (niente `/index.html` → `/`, niente vecchi path WordPress)

### 1.4 Pagine demo/test/admin/staging

Nessuna pagina di staging, demo o area amministrativa HTML. Restano artefatti **non-pagina**: `verify_site.py`, `generate_logo_assets.py`, `assets/i18n-en.js` (orfano), `assets/brand/GUIDA-USO-LOGO.txt` (`.txt` **non** bloccato da `.htaccess`: se caricato su Hostinger sarebbe raggiungibile, ma non è una pagina da indicizzare).

### 1.5 Sitemap e robots attuali

- `robots.txt`: `Allow: /`; `Disallow: /send-mail.php`; `Sitemap: https://studiolegalelizzani.com/sitemap.xml`
- `sitemap.xml`: **38 URL**, tutti esistenti. **Assente** solo `404.html` (corretto). Nessun URL sitemap punta a file inesistenti.
- Pagine esistenti **fuori** sitemap: solo `404.html`.

### 1.6 Coppie hreflang IT/EN verificate (9)

| IT | EN | Reciprocità |
| --- | --- | --- |
| `/` | `/index-en.html` | Sì |
| `/tecnologia-ai.html` | `/technology-ai-en.html` | Sì |
| `/corporate-commercial.html` | `/corporate-commercial-en.html` | Sì |
| `/cybersecurity-data.html` | `/cybersecurity-data-en.html` | Sì |
| `/spazio-deep-tech.html` | `/space-deep-tech-en.html` | Sì |
| `/energia-infrastrutture.html` | `/energy-infrastructure-en.html` | Sì |
| `/contenzioso-regolatorio.html` | `/disputes-regulatory-en.html` | Sì |
| `/ai-governance-legal-tech.html` | `/ai-governance-legal-tech-en.html` | Sì |
| `/space-law.html` | `/space-law-en.html` | Sì |

Le altre pagine IT dichiarano solo `hreflang="it"` + `x-default` su se stesse (corretto: non esiste edizione EN). Privacy/cookie/note legali **non** hanno hreflang.

---

## 2–3. Tabella completa

Legenda classificazione:

- **A** — INDEX + SITEMAP
- **B** — INDEX, sitemap opzionale
- **C** — NOINDEX / escludere da sitemap
- **D** — da verificare (decisione richiesta)

Colonna **Inbound**: numero di file HTML distinti che puntano all’URL (link `a href`, senza hash-only/mailto/tel/esterni).  
Colonna **HTTP**: stato previsto da configurazione, non misurato in produzione in questo audit.

| URL | File/route | Tipo pagina | Title | H1 | Canonical | Robots | Lingua | Sitemap attuale | Classificazione | Problemi | Azione consigliata |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `https://studiolegalelizzani.com/` | `index.html` | Home IT | Studio Legale per imprese innovative \| Lizzani, Verona | Diritto per imprese che innovano. | `https://studiolegalelizzani.com/` | index, follow | it | Sì | **A** | I link interni usano `index.html`, quindi i crawler scoprono anche `/index.html`. JSON-LD solo `LegalService`. | Tenere in sitemap come URL principale (`priority` massima). Introdurre rewrite 301 `/index.html` → `/` nella fase successiva. |
| `https://studiolegalelizzani.com/index.html` | `index.html` (stesso file; alias Apache) | Alias home | (identico alla home) | (identico) | punta a `/` | index, follow | it | No | **C** | URL duplicato dello stesso documento. Non è una pagina distinta. Canonical già verso `/`. | Escludere dalla sitemap. Redirect 301 verso `/`. Non è un’invenzione: i link interni lo espongono. |
| `https://studiolegalelizzani.com/index-en.html` | `index-en.html` | Home EN | Italian law firm for innovative companies \| Lizzani | Law for companies shaping change. | self | index, follow | en | Sì | **A** | Hreflang reciproco corretto. Inbound 8 (inferiore alla home IT). | Tenere in sitemap. |
| `https://studiolegalelizzani.com/tecnologia-ai.html` | `tecnologia-ai.html` | Landing practice | Avvocato tecnologia e intelligenza artificiale \| Lizzani | Tecnologia e intelligenza artificiale | self | index, follow | it | Sì | **A** | JSON-LD `@graph` (LegalService, Service, BreadcrumbList, FAQPage). Inbound 8. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/technology-ai-en.html` | `technology-ai-en.html` | Landing practice EN | Technology and AI legal counsel in Italy \| Lizzani | Technology and artificial intelligence | self | index, follow | en | Sì | **A** | Coppia hreflang ok. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/corporate-commercial.html` | `corporate-commercial.html` | Landing practice | Corporate e contratti per imprese innovative \| Lizzani | Corporate e commerciale | self | index, follow | it | Sì | **A** | Nessun problema di indexability. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/corporate-commercial-en.html` | `corporate-commercial-en.html` | Landing practice EN | Corporate and commercial legal counsel in Italy \| Lizzani | Corporate and commercial | self | index, follow | en | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/cybersecurity-data.html` | `cybersecurity-data.html` | Landing practice | Cybersecurity, privacy e data governance \| Lizzani | Cybersecurity e data governance | self | index, follow | it | Sì | **A** | Inbound 9. Collega l’articolo privacy 2026. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/cybersecurity-data-en.html` | `cybersecurity-data-en.html` | Landing practice EN | Cybersecurity and data legal counsel in Italy \| Lizzani | Cybersecurity and data governance | self | index, follow | en | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/spazio-deep-tech.html` | `spazio-deep-tech.html` | Landing practice | Diritto dello spazio e deep tech \| Studio Lizzani | Spazio e deep tech | self | index, follow | it | Sì | **A** | Sovrapposizione tematica con `space-law.html` (articolo), non duplicato testuale. Title/H1 distinti. | Tenere in sitemap. Collegare esplicitamente l’articolo (già presente). Monitorare cannibalizzazione. |
| `https://studiolegalelizzani.com/space-deep-tech-en.html` | `space-deep-tech-en.html` | Landing practice EN | Space and deep tech legal counsel in Italy \| Lizzani | Space and deep technology | self | index, follow | en | Sì | **A** | Analogo overlap con `space-law-en.html`. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/energia-infrastrutture.html` | `energia-infrastrutture.html` | Landing practice | Diritto energia e infrastrutture \| Studio Lizzani | Energia e infrastrutture | self | index, follow | it | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/energy-infrastructure-en.html` | `energy-infrastructure-en.html` | Landing practice EN | Energy and infrastructure legal counsel in Italy \| Lizzani | Energy and infrastructure | self | index, follow | en | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/contenzioso-regolatorio.html` | `contenzioso-regolatorio.html` | Landing practice | Contenzioso e diritto regolatorio \| Studio Lizzani | Contenzioso e regolatorio | self | index, follow | it | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/disputes-regulatory-en.html` | `disputes-regulatory-en.html` | Landing practice EN | Disputes and regulatory counsel in Italy \| Lizzani | Disputes and regulatory | self | index, follow | en | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/pianificazione-successoria.html` | `pianificazione-successoria.html` | Landing area | Pianificazione patrimoniale e successoria \| Studio Legale Lizzani | Decidi tu, oggi, il futuro di ciò che hai costruito. | self | index, follow | it | Sì | **A** | Title 65 caratteri (limite SERP). Hreflang solo IT. Inbound 22 (nav legacy). | Tenere in sitemap. |
| `https://studiolegalelizzani.com/diritto-successorio.html` | `diritto-successorio.html` | Landing area | Successioni, eredità e legittimari \| Studio Legale Lizzani | I tuoi diritti ereditari. Verificali subito, con chiarezza. | self | index, follow | it | Sì | **A** | Affinità tematica con pianificazione successoria, contenuti distinti. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/separazioni-patrimoniali.html` | `separazioni-patrimoniali.html` | Landing area | Separazioni con patrimoni complessi \| Studio Legale Lizzani | In crisi coniugale, il patrimonio si difende prima. | self | index, follow | it | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/responsabilita-medica.html` | `responsabilita-medica.html` | Landing area | Responsabilità medica e danno grave \| Studio Legale Lizzani | Quando un errore cambia tutto. | self | index, follow | it | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/cittadinanza-iure-sanguinis.html` | `cittadinanza-iure-sanguinis.html` | Landing area | Cittadinanza italiana iure sanguinis \| Studio Legale Lizzani | Ricostruire le radici italiane. Ottenere la cittadinanza. | self | index, follow | it | Sì | **A** | Description lunga (~219). | Tenere in sitemap. |
| `https://studiolegalelizzani.com/edilizia-e-proprieta.html` | `edilizia-e-proprieta.html` | Landing area | Edilizia, urbanistica e proprietà \| Studio Legale Lizzani | Edilizia, urbanistica e tutela della proprietà. | self | index, follow | it | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/immobiliare-pregio.html` | `immobiliare-pregio.html` | Landing area | Immobiliare di pregio e vizi costruttivi \| Studio Legale Lizzani | Un immobile di valore richiede una tutela di pari livello. | self | index, follow | it | Sì | **A** | Description ~286 caratteri (eccessiva). | Tenere in sitemap; accorciare description in un ciclo successivo. |
| `https://studiolegalelizzani.com/accertamenti-fiscali.html` | `accertamenti-fiscali.html` | Landing area | Accertamenti fiscali e ricorsi tributari \| Studio Legale Lizzani | Hai ricevuto un avviso di accertamento? | self | index, follow | it | Sì | **A** | Description ~210. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/contenzioso-rd.html` | `contenzioso-rd.html` | Landing area | Contenzioso sul credito d'imposta R&S \| Studio Legale Lizzani | Il Fisco recupera il tuo credito R&S? | self | index, follow | it | Sì | **A** | Description ~260. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/fondo-nuove-competenze.html` | `fondo-nuove-competenze.html` | Landing area | Fondo Nuove Competenze (FSE+/ANPAL) \| Studio Legale Lizzani | Recupera fino all'80% del costo del lavoro destinato alla formazione dei tuoi dipendenti. | self | index, follow | it | Sì | **A** | H1 promozionale; description ~264. | Tenere in sitemap (area di pratica reale). Valutare tono in un ciclo copy, non in sitemap. |
| `https://studiolegalelizzani.com/accise-gas-naturale.html` | `accise-gas-naturale.html` | Landing area | Rimborso accise sul gas (ARISGAN) \| Studio Legale Lizzani | Stai pagando un'accisa sul gas che potrebbe essere illegittima? | self | index, follow | it | Sì | **A** | Description ~266. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/reputazione-digitale.html` | `reputazione-digitale.html` | Landing area | Tutela della reputazione online \| Studio Legale Lizzani | La tua reputazione è il tuo asset più prezioso. | self | index, follow | it | Sì | **A** | — | Tenere in sitemap. |
| `https://studiolegalelizzani.com/truffe-online.html` | `truffe-online.html` | Landing area | Recupero da truffe online e finanziarie \| Studio Legale Lizzani | Hai perso soldi in una truffa online? | self | index, follow | it | Sì | **A** | Inbound 23. Collega l’articolo crypto. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/protezione-dati-2026-obblighi-sanzioni-plicum.html` | `protezione-dati-2026-obblighi-sanzioni-plicum.html` | Articolo | Protezione dati 2026: obblighi e sanzioni \| Lizzani | Protezione dei dati nel 2026: obblighi, sanzioni e nuovi standard operativi | self | index, follow | it | Sì | **A** | Inbound solo 2 (home + cyber). Non orfana. Hreflang IT + x-default (nessuna EN). | Tenere in sitemap. Rafforzare i link interni in un ciclo successivo. |
| `https://studiolegalelizzani.com/truffe-finanziarie-online-crypto-asset-recovery.html` | `truffe-finanziarie-online-crypto-asset-recovery.html` | Articolo | Truffe crypto e falsi investimenti: tutela e recupero \| Lizzani | Truffe finanziarie online e falsi investimenti in criptovalute: strumenti di tutela e recupero dei capitali | self | index, follow | it | Sì | **A** | Inbound 2. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/ai-governance-legal-tech.html` | `ai-governance-legal-tech.html` | Articolo | EU AI Act e governance algoritmica \| Studio Legale Lizzani | EU AI Act e Governance Algoritmica: l'architettura normativa di un nuovo ordine tecnologico | self | index, follow | it | Sì | **A** | Description ~278. Coppia EN ok. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/ai-governance-legal-tech-en.html` | `ai-governance-legal-tech-en.html` | Articolo EN | EU AI Act and algorithmic governance \| Studio Legale Lizzani | EU AI Act and Algorithmic Governance: The Regulatory Architecture of a New Technological Order | self | index, follow | en | Sì | **A** | Inbound 4. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/space-law.html` | `space-law.html` | Articolo | Diritto dello spazio nell'era commerciale \| Studio Legale Lizzani | Diritto dello Spazio nell'Era Commerciale: meccanica orbitale, detriti e responsabilità internazionale | self | index, follow | it | Sì | **A** | Title 65; description 300 (eccessiva). Overlap tematico con landing spazio. | Tenere in sitemap. Accorciare description in un ciclo successivo. |
| `https://studiolegalelizzani.com/space-law-en.html` | `space-law-en.html` | Articolo EN | Space law in the commercial era \| Studio Legale Lizzani | Space Law in the Commercial Era: orbital mechanics, debris and international liability | self | index, follow | en | Sì | **A** | Description 300. Inbound 4. | Tenere in sitemap. |
| `https://studiolegalelizzani.com/lex-risk-intelligence.html` | `lex-risk-intelligence.html` | Prodotto | LexRisk AI · risk intelligence \| Studio Legale Lizzani | LexRisk AI Compliance Risk Intelligence | self | index, follow | it | Sì | **D** | Pagina indicizzabile e linkata dalla home, ma è un’offerta di prodotto con claim (“primo sistema italiano…”) e prezzo. Ambiguità: pagina commerciale vs. area legale. Description ~270. | Decidere se resta **A** (servizio dello Studio) o se va deindicizzata/riformulata. Fino alla decisione può restare in sitemap attuale. |
| `https://studiolegalelizzani.com/smart-platform.html` | `smart-platform.html` | Prodotto | Smart Legal Platform \| Studio Legale Lizzani | Consulenza Giuridica Personalizzata, Automatica e Sempre Performante | self | index, follow | it | Sì | **D** | Stesso dubbio di LexRisk. H1 fortemente promozionale. | Stessa decisione di LexRisk. Non creare ancora una sitemap definitiva senza questa scelta. |
| `https://studiolegalelizzani.com/privacy-policy.html` | `privacy-policy.html` | Privacy | Privacy Policy \| Studio Legale Lizzani | Privacy Policy | self | index, follow | it | Sì (priority 0.3) | **B** | Indicizzabile e utile per fiducia/E-E-A-T. Non è pagina di acquisizione. Nessun hreflang. Inbound 39. | Indicizzare. Includere in sitemap è opzionale ma coerente per uno studio legale. |
| `https://studiolegalelizzani.com/cookie-policy.html` | `cookie-policy.html` | Cookie | Cookie Policy \| Studio Legale Lizzani | Cookie Policy | self | index, follow | it | Sì (0.3) | **B** | Come privacy. | Come privacy. |
| `https://studiolegalelizzani.com/note-legali.html` | `note-legali.html` | Note legali | Note legali \| Studio Legale Lizzani | Note legali | self | index, follow | it | Sì (0.3) | **B** | Come privacy. | Come privacy. |
| `https://studiolegalelizzani.com/404.html` | `404.html` | Errore | Pagina non trovata \| Studio Legale Lizzani | La pagina non esiste o è stata spostata. | **errato:** `https://studiolegalelizzani.com/` | **noindex, follow** | it | No | **C** | `ErrorDocument` corretto. Accesso diretto a `/404.html` è previsto 200. Canonical verso la home (conflitto con noindex). Hreflang `en` verso URL inesistente `/?lang=en`. Inbound 0. JSON-LD assente. | Escludere da sitemap (già assente). Non usare canonical sulla home. Rimuovere hreflang verso `?lang=en`. |
| `https://studiolegalelizzani.com/send-mail.php` | `send-mail.php` | Endpoint form | n/a (JSON) | n/a | n/a | `X-Robots-Tag: noindex, nofollow` + Disallow robots | n/a | No | **C** | Non è una pagina. GET 405. | Restare fuori dalla sitemap. Mantenere Disallow. |
| `https://studiolegalelizzani.com/?lang=en` | **nessun file / nessuna route** | URL fantasma | n/a | n/a | n/a | n/a | citato come en | No | **C** | Referenziato solo da `404.html` hreflang. `i18n-en.js` non è collegato. Non esiste contenuto a quel query string. | Non inserire in sitemap. Eliminare il riferimento. Non è una pagina del repository. |

---

## URL DA INSERIRE NELLA SITEMAP

Elenco della futura sitemap **A** (33 URL), più eventuale inclusione **B** (3) e **D** (2) dopo decisione.

### Classe A — da inserire (33)

1. `https://studiolegalelizzani.com/`
2. `https://studiolegalelizzani.com/index-en.html`
3. `https://studiolegalelizzani.com/tecnologia-ai.html`
4. `https://studiolegalelizzani.com/technology-ai-en.html`
5. `https://studiolegalelizzani.com/corporate-commercial.html`
6. `https://studiolegalelizzani.com/corporate-commercial-en.html`
7. `https://studiolegalelizzani.com/cybersecurity-data.html`
8. `https://studiolegalelizzani.com/cybersecurity-data-en.html`
9. `https://studiolegalelizzani.com/spazio-deep-tech.html`
10. `https://studiolegalelizzani.com/space-deep-tech-en.html`
11. `https://studiolegalelizzani.com/energia-infrastrutture.html`
12. `https://studiolegalelizzani.com/energy-infrastructure-en.html`
13. `https://studiolegalelizzani.com/contenzioso-regolatorio.html`
14. `https://studiolegalelizzani.com/disputes-regulatory-en.html`
15. `https://studiolegalelizzani.com/pianificazione-successoria.html`
16. `https://studiolegalelizzani.com/diritto-successorio.html`
17. `https://studiolegalelizzani.com/separazioni-patrimoniali.html`
18. `https://studiolegalelizzani.com/responsabilita-medica.html`
19. `https://studiolegalelizzani.com/cittadinanza-iure-sanguinis.html`
20. `https://studiolegalelizzani.com/edilizia-e-proprieta.html`
21. `https://studiolegalelizzani.com/immobiliare-pregio.html`
22. `https://studiolegalelizzani.com/accertamenti-fiscali.html`
23. `https://studiolegalelizzani.com/contenzioso-rd.html`
24. `https://studiolegalelizzani.com/fondo-nuove-competenze.html`
25. `https://studiolegalelizzani.com/accise-gas-naturale.html`
26. `https://studiolegalelizzani.com/reputazione-digitale.html`
27. `https://studiolegalelizzani.com/truffe-online.html`
28. `https://studiolegalelizzani.com/protezione-dati-2026-obblighi-sanzioni-plicum.html`
29. `https://studiolegalelizzani.com/truffe-finanziarie-online-crypto-asset-recovery.html`
30. `https://studiolegalelizzani.com/ai-governance-legal-tech.html`
31. `https://studiolegalelizzani.com/ai-governance-legal-tech-en.html`
32. `https://studiolegalelizzani.com/space-law.html`
33. `https://studiolegalelizzani.com/space-law-en.html`

### Classe B — indicizzabili, sitemap opzionale (3)

34. `https://studiolegalelizzani.com/privacy-policy.html`
35. `https://studiolegalelizzani.com/cookie-policy.html`
36. `https://studiolegalelizzani.com/note-legali.html`

**Raccomandazione di default per uno studio legale:** includerle comunque, con `priority` bassa (come già oggi 0.3).

---

## URL DA ESCLUDERE

| URL | Motivazione |
| --- | --- |
| `https://studiolegalelizzani.com/404.html` | Pagina di errore; `noindex`; non deve competere in organico. Già assente dalla sitemap. |
| `https://studiolegalelizzani.com/index.html` | Alias dello stesso documento della home; canonical già `/`. |
| `https://studiolegalelizzani.com/send-mail.php` | Endpoint tecnico; Disallow + `X-Robots-Tag`. |
| `https://studiolegalelizzani.com/?lang=en` | Nessuna route, nessun file, nessun contenuto. Residuo i18n client-side. |
| `https://studiolegalelizzani.com/robots.txt` | File di protocollo, non pagina. |
| `https://studiolegalelizzani.com/sitemap.xml` | Non si autoinclude. |
| `https://studiolegalelizzani.com/llms.txt` | Destinato agli LLM, non alla sitemap HTML. |
| `https://studiolegalelizzani.com/site.webmanifest` | Manifest, non documento. |
| Asset (`/assets/*`, loghi, favicon, CSS/JS) | Risorse, non URL di contenuto. |
| File bloccati (`.md`, `.py`, `.json`, `.csv`) | Non pubblici per `.htaccess`. |

---

## URL DA VERIFICARE

1. **`lex-risk-intelligence.html` e `smart-platform.html` (classe D)**  
   Restano in sitemap attuale. Decidere se sono servizi da spingere in organico (allora **A**) o prodotti da tenere indicizzabili ma secondari / da riformulare (copy deontologico).

2. **Privacy, cookie, note legali (classe B)**  
   Decidere se restano nella sitemap (consigliato per uno studio) o se si escludono per tenere la sitemap solo su URL strategici.

3. **Cannibalizzazione spazio**  
   `spazio-deep-tech.html` (landing servizi) vs `space-law.html` (saggio). Non sono duplicati. Serve solo conferma che entrambe restino **A** con ruoli distinti.

4. **Accesso diretto a `/404.html`**  
   Confermare in produzione se risponde 200. In caso affermativo, valutare `noindex` (già presente) e canonical self o assenza di canonical, non canonical sulla home.

---

## ERRORI SEO TECNICI

### CRITICAL

Nessun critical di indexability sul corpus principale (canonical self corretti, niente noindex accidentale sulle landing, sitemap senza URL morti, robots non blocca le pagine).

### HIGH

1. **`404.html` dichiara `hreflang="en"` verso `https://studiolegalelizzani.com/?lang=en`**, URL **inesistente**. Segnale hreflang falso; residuo del vecchio i18n.
2. **Canonical di `404.html` sulla homepage** in presenza di `noindex`. Conflitto di segnali: la pagina errore non deve consolidare verso `/`.
3. **Duplicato crawlable `/` vs `/index.html`**. I template linkano `index.html`; `.htaccess` non unifica. La home ha canonical corretto, ma il budget di scansione vede due URL.

### MEDIUM

4. **Description troppo lunghe** (oltre ~160 caratteri) su almeno: `space-law.html` / `space-law-en.html` (300), `immobiliare-pregio.html` (~286), `ai-governance-legal-tech.html` (~278), `lex-risk-intelligence.html` (~270), `accise-gas-naturale.html` (~266), `fondo-nuove-competenze.html` (~264), `contenzioso-rd.html` (~260), `smart-platform.html` (~252), `responsabilita-medica.html` (~244).
5. **Inbound deboli** sugli articoli 2026: `protezione-dati-2026-…` e `truffe-finanziarie-online-…` (2 link HTML ciascuno). Non orfane, ma poco supportate rispetto alle landing legacy (20+).
6. **Ancore interne `index.html#aree`** su molte pagine legacy: l’id `aree` esiste come span sr-only, il blocco visibile è `#competenze`. Non è un URL distinto, ma è un segnale interno debole.
7. **Switch lingua residuo** (`data-lang` senza `data-href`) su template vecchi e su `404.html`: JS manda all’home EN, non a una traduzione della pagina. Non crea URL extra, ma disallinea UX e hreflang.
8. **`assets/i18n-en.js` orfano** e claim in esso (es. “The first law firm in Italy…”) non più usati nel markup; rischio se un giorno venisse ricollegato.
9. **Overlap tematico** space landing vs space article (IT e EN).
10. **JSON-LD homepage** assente `WebSite` / `WebPage`; solo `LegalService`. Non blocca l’indicizzazione.
11. **Pagine privacy/cookie/note** senza hreflang (accettabile in assenza di EN; x-default assente).

### LOW

12. Title al limite 65 caratteri: `pianificazione-successoria.html`, `space-law.html`, `immobiliare-pregio.html`.
13. `GUIDA-USO-LOGO.txt` in `assets/brand/` non è bloccato da `FilesMatch` (estensione `.txt`). Se pubblicato, è un URL testuale inutile in organico.
14. `lastmod` sitemap non uniforme (home 2026-08-25, molte landing 2026-08-24). Non è un errore di URL.
15. `404.html` e diverse landing legacy includono ancora `google-site-verification`; la home nuova no. Irrilevante per la sitemap se il token è già in Search Console.
16. Nessun title, description o H1 **duplicato esatto** tra le 39 pagine HTML.

---

## CONTROLLI PARTICOLARI — esito

| Controllo | Esito |
| --- | --- |
| Canonical mancanti sulle pagine HTML | Nessuno (tutte le 39 hanno canonical) |
| Canonical con query string | Nessuno |
| Canonical errato | 1: `404.html` → `/` |
| URL diversi con lo stesso contenuto | `/` e `/index.html` (stesso file). Nessun duplicato title/description/H1 tra documenti distinti |
| Pagine orfane (0 inbound, tra le indicizzabili) | Nessuna. `404.html` ha 0 inbound (voluto) |
| Pagine solo via query parameter | Nessuna route reale. Solo il riferimento fantasma `/?lang=en` |
| Title duplicati | 0 |
| Meta description duplicate | 0 |
| H1 duplicati | 0 |
| Pagine senza H1 | 0 |
| Pagine in sitemap ma inesistenti | 0 |
| Pagine esistenti assenti dalla sitemap | 1: `404.html` (corretto) |
| Incoerenza sitemap / robots / canonical / robots meta | `send-mail.php` coerente (Disallow + noindex). `404.html` incoerente (noindex + canonical home + hreflang fantasma). robots.txt non blocca le landing |
| Hreflang IT/EN | 9 coppie reciproche corrette. 1 hreflang rotto (`404` → `?lang=en`) |
| URL sviluppo/test/demo | Nessuna pagina HTML. Artefatti: `i18n-en.js`, script di verifica, guida logo |

---

## STATISTICHE FINALI

| Metrica | Valore |
| --- | --- |
| Documenti HTML in radice | 39 |
| Route/URL complessivi individuati (HTML + alias `/index.html` + endpoint PHP + URL fantasma `?lang=en`) | **42** |
| URL in sitemap attuale | 38 |
| Pagine **A** (index + sitemap) | **33** |
| Pagine **B** (index, sitemap opzionale) | **3** |
| URL **C** (noindex / escludere) | **4** (`404.html`, `/index.html`, `send-mail.php`, `/?lang=en`) |
| URL **D** (decisione) | **2** (LexRisk, Smart Platform) |
| Canonical errati | **1** (`404.html`) |
| Canonical mancanti (HTML) | **0** |
| Pagine orfane indicizzabili | **0** |
| Duplicati di contenuto/URL | **1 coppia** (`/` ↔ `/index.html`); 0 title/desc/H1 duplicati |
| Pagine HTML IT | **30** (inclusa 404) |
| Pagine HTML EN | **9** |
| Coppie hreflang reciproche valide | **9** |
| Coppie hreflang rotte | **1** (404) |

---

## Note di metodo (verificabilità)

- Parser HTML: `html.parser` su tutti i `*.html` della root.
- Sitemap: 38 `<loc>` estratti da `sitemap.xml`; confronto insiemistico con gli URL derivati dai file.
- Inbound: solo `a[href]` verso host proprio o path relativi `.html`/`.php`.
- JSON-LD delle 12 landing practice: presente come `@graph` (LegalService + Service + BreadcrumbList + FAQPage); il parser di primo livello non esponeva `@type` perché è dentro `@graph`. Verificato a campione su `tecnologia-ai.html` e `spazio-deep-tech.html`.
- `404.html` è l’unico HTML con `noindex`.
- Non è stato eseguito un crawl HTTP live in questo passaggio: gli status sono quelli **previsti** da `.htaccess` e PHP.

**Questa fase si ferma qui.** Nessuna correzione applicata, nessuna `sitemap.xml` nuova generata.
