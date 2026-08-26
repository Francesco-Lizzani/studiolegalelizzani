# Report finale sitemap SEO

**Sito:** https://studiolegalelizzani.com/  
**Data:** 26 agosto 2026  
**Fonte:** `SEO_SITEMAP_AUDIT.md`  
**Stato:** `PASS`

---

## File modificati

| File | Motivo |
| --- | --- |
| 33 pagine HTML (elenco sotto) | Link interni alla home da `index.html` a `/` |
| `404.html` | Rimossi canonical sulla home, hreflang e `/?lang=en`; `og:url` allineato alla 404 |
| `assets/site.js` | Fallback lingua italiana da `index.html` a `/` |
| `.htaccess` | Redirect 301 `/index.html` → `/` |
| `sitemap.xml` | Sitemap definitiva, 35 URL di classe A |
| `verify_site.py` | Atteso sitemap 35 URL e controlli di esclusione/inclusione |

`robots.txt` non è stato modificato: era già corretto.

Pagine HTML con sostituzione dei link home:  
`404.html`, `accertamenti-fiscali.html`, `accise-gas-naturale.html`, `ai-governance-legal-tech.html`, `ai-governance-legal-tech-en.html`, `cittadinanza-iure-sanguinis.html`, `contenzioso-rd.html`, `contenzioso-regolatorio.html`, `cookie-policy.html`, `corporate-commercial.html`, `cybersecurity-data.html`, `diritto-successorio.html`, `edilizia-e-proprieta.html`, `energia-infrastrutture.html`, `fondo-nuove-competenze.html`, `immobiliare-pregio.html`, `index.html`, `index-en.html`, `lex-risk-intelligence.html`, `note-legali.html`, `pianificazione-successoria.html`, `privacy-policy.html`, `protezione-dati-2026-obblighi-sanzioni-plicum.html`, `reputazione-digitale.html`, `responsabilita-medica.html`, `separazioni-patrimoniali.html`, `smart-platform.html`, `space-law.html`, `space-law-en.html`, `spazio-deep-tech.html`, `tecnologia-ai.html`, `truffe-finanziarie-online-crypto-asset-recovery.html`, `truffe-online.html`.

Non toccati, perché non contenevano `href="index.html"` / `data-href="index.html"`: le sei landing practice inglesi (logo già su `index-en.html`).

---

## Decisioni editoriali applicate

| Pagina | Decisione | Sitemap |
| --- | --- | --- |
| LexRisk | D → **A**, resta `index, follow` | Inclusa |
| Smart Legal Platform | D → **A**, resta `index, follow` | Inclusa |
| Privacy Policy | Resta accessibile e `index, follow` | Esclusa |
| Cookie Policy | Resta accessibile e `index, follow` | Esclusa |
| Note legali | Resta accessibile e `index, follow` | Esclusa |

Title, description e H1 non sono stati modificati.

---

## Numero finale URL in sitemap

**35**

Derivato deterministicamente: 33 URL di classe A dell’audit + LexRisk + Smart Legal Platform.  
Nessun `priority`, `changefreq` o `lastmod` (date di modifica per-pagina non affidabili in modo uniforme).  
Le 9 coppie IT/EN hanno `xhtml:link` hreflang coerenti con il markup delle pagine.

---

## URL inclusi (35)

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
34. `https://studiolegalelizzani.com/lex-risk-intelligence.html`
35. `https://studiolegalelizzani.com/smart-platform.html`

---

## URL esclusi e motivo

| URL | Motivo |
| --- | --- |
| `https://studiolegalelizzani.com/404.html` | Errore, `noindex`; non deve competere in organico |
| `https://studiolegalelizzani.com/index.html` | Alias della home; canonical e redirect verso `/` |
| `https://studiolegalelizzani.com/send-mail.php` | Endpoint POST; `X-Robots-Tag` + `Disallow` |
| `https://studiolegalelizzani.com/?lang=en` | URL fantasma, nessuna route |
| `https://studiolegalelizzani.com/privacy-policy.html` | Indicizzabile, esclusa per decisione editoriale |
| `https://studiolegalelizzani.com/cookie-policy.html` | Indicizzabile, esclusa per decisione editoriale |
| `https://studiolegalelizzani.com/note-legali.html` | Indicizzabile, esclusa per decisione editoriale |
| `robots.txt`, `llms.txt`, `site.webmanifest`, asset | Non sono pagine di contenuto |

---

## Correzioni canonical

- Home: invariato, `https://studiolegalelizzani.com/`.
- `404.html`: rimosso il canonical verso la home. Nessun canonical sostitutivo (la 404 resta `noindex` e non è una pagina da consolidare).
- `og:url` della 404 aggiornato da `/` a `https://studiolegalelizzani.com/404.html`, per non segnalare la pagina errore come homepage.
- Tutte le 35 URL in sitemap hanno canonical self (home → `/`) verificato.

---

## Correzioni hreflang

- Rimosso da `404.html` l’intero blocco hreflang, incluso `https://studiolegalelizzani.com/?lang=en`.
- Nessun altro riferimento a `/?lang=en` nel codice del sito (`html`, `js`, `xml`, `robots.txt`).
- 9 coppie IT/EN ricontrollate: lingua, canonical, hreflang `it` / `en` / `x-default` reciproci, URL esistenti. Nessuna coppia inventata.

---

## Link `index.html` sostituiti

**244 occorrenze** di collegamento alla home italiana:

- **243** attributi `href` / `data-href` nelle pagine HTML (`index.html` e `index.html#…` → `/` e `/#…`)
- **1** in `assets/site.js` (`window.location.href = '/'`)

Non sostituiti, perché non sono la home italiana:

- `index-en.html` (home inglese)
- URL esterni Plicum che terminano con `/smartpdf/index.html`

---

## Redirect `/index.html` → `/`

**Configurato in `.htaccess`**, nello stesso blocco `mod_rewrite` già usato per HTTPS e `www`:

```
RewriteCond %{THE_REQUEST} \s/+index\.html[?\s] [NC]
RewriteRule ^index\.html$ / [R=301,L]
```

Hostinger è Apache: il redirect è implementabile dal repository. `THE_REQUEST` evita loop dopo il rewrite interno di `DirectoryIndex`.

Dopo il deploy, verificare in produzione una richiesta a `https://studiolegalelizzani.com/index.html` (atteso 301 verso `/`).

---

## Stato `robots.txt`

Invariato e coerente:

- `Allow: /` per le pagine in sitemap
- `Disallow: /send-mail.php`
- `Sitemap: https://studiolegalelizzani.com/sitemap.xml`

Non blocca LexRisk, Smart Platform, landing, articoli o home.

---

## Validazione finale

| Controllo | Esito |
| --- | --- |
| 1. XML sitemap valido | OK |
| 2. URL duplicati in sitemap | 0 |
| 3. URL noindex in sitemap | 0 |
| 4. Assenza `404.html` | OK |
| 5. Assenza `/index.html` | OK |
| 6. Assenza `/?lang=en` | OK (rimosso dal sito) |
| 7. Assenza Privacy / Cookie / Note legali | OK |
| 8. Presenza LexRisk | OK |
| 9. Presenza Smart Legal Platform | OK |
| 10. Ogni `<loc>` corrisponde a un file reale | OK |
| 11. Canonical coerenti | OK |
| 12. Hreflang validi e reciproci (9 coppie) | OK |
| 13. Link interni home senza `index.html` | OK |
| 14. robots.txt coerente | OK |
| `python verify_site.py` | VERIFICA OK, 39 HTML, 35 URL sitemap |

---

## Problemi residui (fuori perimetro sitemap)

Non bloccano lo stato PASS:

- Description lunghe e overlap tematico spazio (landing vs articolo), già in audit: non corretti perché fuori dallo scope di questa fase.
- `index-en.html` resta l’URL della home inglese (file reale, in sitemap, hreflang corretto). Non è l’alias `/index.html`.
- Il 301 `/index.html` → `/` va confermato dopo il caricamento su Hostinger.

---

## Stato

`PASS`
