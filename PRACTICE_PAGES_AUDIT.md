# Audit delle 13 pagine verticali

Riferimento visivo e editoriale: le 6 practice principali (`tecnologia-ai.html`, `corporate-commercial.html`, `cybersecurity-data.html`, `spazio-deep-tech.html`, `energia-infrastrutture.html`, `contenzioso-regolatorio.html`).

Modello comune delle 6: `body.practice-page`, `assets/practice.css?v=20260824-4`, hero navy con H1 breve e lede, aside di inquadramento, fotografia WebP 1536×864, bande numerate Scope / Services / Framework / Method / Connections / FAQ / CTA, JSON-LD `@graph` (LegalService + Service + BreadcrumbList + FAQPage).

Stato iniziale delle 13: template legacy (CSS inline, mega-nav, H1 slogan, sezioni «Assistente AI», superlativi, «analisi gratuita», cifre da landing), 55–76 KB. Fotografie editoriali e URL SEO erano già corretti e vanno preservati.

| Pagina | Stato iniziale | Problemi | Contenuti da preservare | Interventi | Priorità |
|---|---|---|---|---|---|
| `pianificazione-successoria.html` | Forte sul diritto, debole sul tono | H1 slogan; trust/patto trattati bene ma con ritmo da brochure | Patti di famiglia, trust, donazioni con riserva, d.lgs. 139/2024, riduzione | Design system practice; H1 nominale; FAQ giuridiche condensate | Alta |
| `diritto-successorio.html` | Molto ricco, prolisso | Troppe H3; H1 da campagna; densità da manuale | Quote, beneficio di inventario, Reg. 650/2012, dichiarazione, divisione | Stessa struttura; servizi raggruppati; termini restano in FAQ | Alta |
| `separazioni-patrimoniali.html` | Utile su patrimoni complessi | Tono difensivo-aggressivo; «divorzio ad alto patrimonio» | Regime patrimoniale, azienda, casa, tutele urgenti | Tono riservato; niente esiti; collegamenti a piano e corporate | Alta |
| `responsabilita-medica.html` | Giuridicamente solido | H1 emotivo; cifre da landing; «prima analisi» implicita | Gelli-Bianco, ATP 696-bis, prescrizione 10/5, metodo perizia-prima | Conservare il metodo; togliere promesse; cluster sanitario proprio | Alta |
| `cittadinanza-iure-sanguinis.html` | Chiaro sul procedimento | H1 da claim; visto investitori mescolato senza gerarchia | Linea diretta, pre-1948, via consolare/giudiziale | Distinguere status e visti; niente discrezionalità inesistente | Media |
| `reputazione-digitale.html` | Strumenti legali ottimi | ReputaShield come hero; élite; consulenza gratuita; troppe card | DSA, GDPR/oblio, 595 c.p., 700 c.p.c., prove forensi | Prodotto fuori scena; 6 servizi; no deindicizzazione garantita | Alta |
| `truffe-online.html` | Onesto sul recupero, ma H1 da ads | «Hai perso soldi»; rischio recovery office poco in evidenza | Crypto, romance, MITM, ABF, querela; corsa contro il tempo | H1 nominale; no garanzia di recupero; link all'articolo crypto | Alta |
| `edilizia-e-proprieta.html` | Il più denso e utile | Pagina lunga; numeri-distanze da infografica | DPR 380/2001, SCIA/sanatoria, distanze, TAR, vincoli | Compressione; 6 servizi; FAQ su termini e commerciabilità | Media |
| `immobiliare-pregio.html` | Buona due diligence | Superlativi di pregio; EN/DE come vetrina | Preliminare, vizi, vincoli, Garda, lingue come fatto | Due diligence prima della caparra; lingue in FAQ, non in H1 | Media |
| `accertamenti-fiscali.html` | Forte sui termini | H1 interrogativo; «terreno di casa» | 60 giorni, PVC vs avviso, adesione, CGT, sospensione, 74/2000 | Calendario come fatto giuridico, non urgenza di marketing | Alta |
| `contenzioso-rd.html` | Il nucleo scientifico è il valore | «Nessun altro studio»; analisi gratuita; 360° | Atto di recupero, Frascati, riversamento, rischio penale | Togliere unicità; tenere prova tecnica + ricorso | Alta |
| `fondo-nuove-competenze.html` | Misura spiegata bene | H1 = promise 80%; AI in evidenza; «flusso di cassa» | 60–80% come tratto del bando, accordo sindacale, rendicontazione | H1 nominale; percentuali in FAQ col bando vigente; no garanzia ANPAL | Alta |
| `accise-gas-naturale.html` | Precedenti di alto valore | «Illegittima?»; eccellenza; consulenza gratuita | ARISGAN, Dir. 2008/118/CE, CGUE, Cass. 27425/2025, Campese | Collaborazione come fatto; no rimborso automatico; prescrizione in evidenza | Alta |

## Decisioni di audit (applicate senza sosta)

- Nessuna pagina EN nuova, nessun hreflang verso gemelli inesistenti.
- Fotografie e `?v=20260824-4` invariate (`verify_site.py` / `PHOTO_LANDINGS`).
- Cookie banner assente sulle practice, come sulle 6.
- Footer English delle 13 → `index-en.html`.
- LexRisk e Smart Legal Platform restano fuori dalle aree professionali.
