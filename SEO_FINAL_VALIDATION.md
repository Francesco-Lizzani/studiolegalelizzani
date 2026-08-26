# Validazione SEO finale

Data: 26 agosto 2026. Controlli: markup locale + `python verify_site.py` (PASS).

Stati: **PASS** = requisito soddisfatto; **WARNING** = accettabile e documentato; **FAIL** = da correggere. Nessun FAIL.

Hreflang: `it+en+x-default` sulle 6 coppie; `it+x-default` sulle 13 IT-only (corretto: non esiste EN).

Schema: LegalService+Service+BreadcrumbList+FAQPage sulle practice e sulle 13. Home: LegalService.

Sitemap: 35 URL classe A. Privacy/cookie/note-legali restano indicizzabili ma fuori sitemap.

| URL | Title | H1 | Canonical | Indexable | Hreflang | Schema | Sitemap | Internal links | Stato |
|---|---|---|---|---|---|---|---|---|---|
| `/` | Studio Legale per imprese innovative \| Lizzani, Verona | Diritto per imprese che innovano. | `https://studiolegalelizzani.com/` | sì | it, en, x-default | LegalService | sì | cluster 6+13+prodotti | PASS |
| `/index-en.html` | Italian law firm for innovative companies \| Lizzani | Law for companies shaping change. | `.../index-en.html` | sì | it, en, x-default | LegalService | sì | 6 EN + nota IT | PASS |
| `/tecnologia-ai.html` | Avvocato tecnologia e intelligenza artificiale \| Lizzani | Tecnologia e intelligenza artificiale | self | sì | it, en, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/corporate-commercial.html` | Corporate e contratti per imprese innovative \| Lizzani | Corporate e commerciale | self | sì | it, en, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/cybersecurity-data.html` | Cybersecurity, privacy e data governance \| Lizzani | Cybersecurity e data governance | self | sì | it, en, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/spazio-deep-tech.html` | Diritto dello spazio e deep tech \| Studio Lizzani | Spazio e deep tech | self | sì | it, en, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/energia-infrastrutture.html` | Diritto energia e infrastrutture \| Studio Lizzani | Energia e infrastrutture | self | sì | it, en, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/contenzioso-regolatorio.html` | Contenzioso e diritto regolatorio \| Studio Lizzani | Contenzioso e regolatorio | self | sì | it, en, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/pianificazione-successoria.html` | Pianificazione patrimoniale e successoria \| Studio Legale Lizzani | Pianificazione patrimoniale e successoria | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/diritto-successorio.html` | Successioni, eredità e legittimari \| Studio Legale Lizzani | Diritto successorio | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/separazioni-patrimoniali.html` | Separazioni con patrimoni complessi \| Studio Legale Lizzani | Separazioni e patrimoni familiari | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/responsabilita-medica.html` | Responsabilità medica e danno grave \| Studio Legale Lizzani | Responsabilità medica | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/cittadinanza-iure-sanguinis.html` | Cittadinanza italiana iure sanguinis \| Studio Legale Lizzani | Cittadinanza iure sanguinis | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/reputazione-digitale.html` | Tutela della reputazione online \| Studio Legale Lizzani | Reputazione digitale | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/truffe-online.html` | Recupero da truffe online e finanziarie \| Studio Legale Lizzani | Truffe online e finanziarie | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/edilizia-e-proprieta.html` | Edilizia, urbanistica e proprietà \| Studio Legale Lizzani | Edilizia e proprietà | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/immobiliare-pregio.html` | Immobiliare di pregio e vizi costruttivi \| Studio Legale Lizzani | Immobiliare di pregio | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/accertamenti-fiscali.html` | Accertamenti fiscali e ricorsi tributari \| Studio Legale Lizzani | Accertamenti fiscali | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/contenzioso-rd.html` | Contenzioso sul credito d'imposta R&S \| Studio Legale Lizzani | Contenzioso crediti R&S | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/fondo-nuove-competenze.html` | Fondo Nuove Competenze (FSE+/ANPAL) \| Studio Legale Lizzani | Fondo Nuove Competenze | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |
| `/accise-gas-naturale.html` | Rimborso accise sul gas (ARISGAN) \| Studio Legale Lizzani | Energia e accise gas | self | sì | it, x-default | LS/Svc/BC/FAQ | sì | sì | PASS |

## Note WARNING (nessuna riga in tabella)

- **IT-only**: le 13 non hanno `hreflang en`. Voluto.
- **Title vs H1**: su alcune pagine il title è più lungo dell'H1 (es. accise title «Rimborso accise…», H1 «Energia e accise gas»). Intent di query conservato; H1 allineato al cluster Energy.
- **Twitter Card**: assenti come sulle 6 practice. OG presente.

## Robots e sitemap

- `robots.txt`: `Allow: /`, sitemap assoluta, `Disallow` solo `send-mail.php`.
- Sitemap: 35 loc, senza 404, `/index.html`, `send-mail.php`, `/?lang=en`, privacy, cookie, note-legali.

## Test UI (locale)

Esercizio su `http://127.0.0.1:8765/`: home (cluster «Aree di pratica», click su una verticale), pagina accise (hero, FAQ, CTA mailto), `tecnologia-ai.html` (nessuna regressione visiva del sistema practice). Viewport desktop e stretta sulla home.
