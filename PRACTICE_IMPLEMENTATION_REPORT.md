# Report di implementazione — aree di pratica

Lavoro eseguito in locale sul pacchetto statico. Nessun deploy, nessun upload Hostinger, nessun commit (il progetto non è un repository git).

## File modificati

- 13 HTML verticali riscritti sul design system `practice-page`.
- `index.html` — heading e cluster della sezione competenze.
- `index-en.html` — nota di rinvio alla versione italiana; cache `home.css`.
- `assets/home.css` — griglia a 3 colonne e fascia prodotti a tutta larghezza.
- Report: `PRACTICE_PAGES_AUDIT.md`, `PRACTICE_ARCHITECTURE.md`, questo file, `SEO_FINAL_VALIDATION.md`.

Le 6 practice principali **non** sono state alterate nel markup (i link verso le 13 c'erano già).

## Modifiche per pagina

Tutte le 13 condividono: header/footer del sistema attuale, hero + foto esistente, 7 bande, 4 FAQ visibili = FAQPage, canonical assoluto, OG 1536×864, CSS versionati come le 6.

Specificità editoriali:

- **Pianificazione / successorio / separazioni**: strumenti civili e termini, senza slogan.
- **Medica**: perizia prima della strategia; ATP e prescrizione 10/5.
- **Cittadinanza**: procedura, non discrezionalità; visti distinti dallo status.
- **Reputazione**: DSA/GDPR/querela; ReputaShield fuori scena.
- **Truffe**: niente garanzia di recupero; warning sui recovery office.
- **Edilizia / immobiliare**: titolo vs due diligence di acquisto.
- **Accertamenti / R&S / FNC**: 60 giorni, Frascati, 60–80% come tratto del bando.
- **Accise**: direttiva, CGUE, Cass. 27425/2025; collaborazione Campese come fatto.

## Design system

Riutilizzo integrale di `practice.css`, `tokens.css`, `base.css`, `components.css`, `site.js`. Nessun CSS inline nuovo sulle 13. Nessun framework aggiunto.

Componenti: `practice-hero`, `practice-band`, `challenge-list`, `service-columns`, `rules`, `method-steps`, `related-links`, `faq-list`, `practice-cta`, `site-nav`, `site-foot`.

Identità per pagina: kicker, H1, lede, aside, servizi, framework, metodo e FAQ diversi. Non è un copia-incolla delle 6.

## SEO

- Title e description specifici, H1 unico nominale (non slogan).
- Canonical `https://studiolegalelizzani.com/{file}`.
- `index, follow, max-snippet:-1, max-image-preview:large`.
- OG allineato alla foto `PHOTO_LANDINGS`.
- Breadcrumb Home → Competenze → pagina.
- Sitemap 35 URL classe A invariata (le 13 c'erano già).
- `robots.txt` invariato: `Allow: /`, sitemap dichiarata, `Disallow` solo `send-mail.php`.

## Structured data

`@graph` con LegalService (studio), Service (verticale), BreadcrumbList, FAQPage. Le FAQ nello schema coincidono con le 4 visibili.

## Hreflang

13 pagine: `it` + `x-default` self. Nessun `en`. Le 12 landing bilingui restano reciproche.

## Accessibilità

Skip link, un H1, heading H2/H3 in ordine, alt sulle foto, `aria-labelledby` sulle sezioni, focus/hover del logo già in `components.css`, reduced motion già presente. Menu drawer identico alle 6. Nessun lang-switch fantasma.

## Responsive

Stesso `practice.css` delle 6 (hero, griglia, bande). Home: 3 / 2 / 1 colonne; fascia prodotti a 2 voci affiancate, una colonna sotto 680px.

## Performance

Pagine passate da ~55–76 KB di HTML+CSS inline a HTML snello + CSS condiviso. Hero `eager` + `fetchpriority=high`; resto del sito invariato. Nessuna nuova dipendenza JS.

## Test

- `python verify_site.py` → **VERIFICA OK** (39 HTML, 25 landing foto, 35 sitemap, link e id).
- Controllo frammenti `#services` `#method` `#faq` `#contact` e `/#competenze`.
- Nessun `index.html` nei link home, nessun `/?lang=en`.
- Verifica browser locale su home, una verticale (accise), una practice principale (tecnologia-ai), viewport desktop e stretta: vedi report SEO, sezione test UI.

## Problemi residui

- Le 13 restano solo in italiano (scelta consapevole).
- Twitter Card non ripetute: le 6 practice non le usano; OG copre la condivisione.
- Verification Search Console e deploy restano fuori perimetro.
- Cluster home con una sola voce (sanitaria, accise): voluto, non un buco di contenuto.
