#!/usr/bin/env python3
"""Controlli statici essenziali per il pacchetto Hostinger."""
from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from PIL import Image

ROOT = Path(__file__).resolve().parent
PRACTICE_PAIRS = {
    "tecnologia-ai.html": ("it", "technology-ai-en.html"),
    "technology-ai-en.html": ("en", "tecnologia-ai.html"),
    "corporate-commercial.html": ("it", "corporate-commercial-en.html"),
    "corporate-commercial-en.html": ("en", "corporate-commercial.html"),
    "cybersecurity-data.html": ("it", "cybersecurity-data-en.html"),
    "cybersecurity-data-en.html": ("en", "cybersecurity-data.html"),
    "spazio-deep-tech.html": ("it", "space-deep-tech-en.html"),
    "space-deep-tech-en.html": ("en", "spazio-deep-tech.html"),
    "energia-infrastrutture.html": ("it", "energy-infrastructure-en.html"),
    "energy-infrastructure-en.html": ("en", "energia-infrastrutture.html"),
    "contenzioso-regolatorio.html": ("it", "disputes-regulatory-en.html"),
    "disputes-regulatory-en.html": ("en", "contenzioso-regolatorio.html"),
}
MAIN_PAGES = {"index.html", "index-en.html", *PRACTICE_PAIRS}
ARTICLE_PAGE = "truffe-finanziarie-online-crypto-asset-recovery.html"
ARTICLE_IMAGE = "assets/images/online-financial-fraud-asset-tracing.webp"
DATA_ARTICLE_PAGE = "protezione-dati-2026-obblighi-sanzioni-plicum.html"
DATA_ARTICLE_IMAGE = "assets/images/data-protection-governance-2026.webp"
PHOTO_ASSET_VERSION = "20260824-4"
COMPONENT_ASSET_VERSION = "20260824-6"
BASE_ASSET_VERSION = "20260825-1"
LOGO_VERSION = "20260824-1"
COMPONENT_HOVER_MARKERS = (
    "@media (hover: hover) and (pointer: fine)",
    ".brand:hover .brand-logo",
    ".brand:focus-visible .brand-logo",
    "transform: scale(1.65)",
    "@media (prefers-reduced-motion: reduce)",
    ".brand-logo { transition: none; }",
)
PHOTO_LANDINGS = {
    "tecnologia-ai.html": "innovation-research.webp",
    "technology-ai-en.html": "innovation-research.webp",
    "corporate-commercial.html": "corporate-governance.webp",
    "corporate-commercial-en.html": "corporate-governance.webp",
    "cybersecurity-data.html": "cyber-data.webp",
    "cybersecurity-data-en.html": "cyber-data.webp",
    "spazio-deep-tech.html": "space-energy-infrastructure.webp",
    "space-deep-tech-en.html": "space-energy-infrastructure.webp",
    "energia-infrastrutture.html": "energy-infrastructure.webp",
    "energy-infrastructure-en.html": "energy-infrastructure.webp",
    "contenzioso-regolatorio.html": "disputes-regulatory.webp",
    "disputes-regulatory-en.html": "disputes-regulatory.webp",
    "pianificazione-successoria.html": "wealth-succession.webp",
    "diritto-successorio.html": "wealth-succession.webp",
    "separazioni-patrimoniali.html": "wealth-succession.webp",
    "responsabilita-medica.html": "medical-liability.webp",
    "cittadinanza-iure-sanguinis.html": "citizenship-archives.webp",
    "edilizia-e-proprieta.html": "real-estate-planning.webp",
    "immobiliare-pregio.html": "real-estate-planning.webp",
    "accertamenti-fiscali.html": "tax-research.webp",
    "contenzioso-rd.html": "tax-research.webp",
    "fondo-nuove-competenze.html": "tax-research.webp",
    "accise-gas-naturale.html": "energy-infrastructure.webp",
    "reputazione-digitale.html": "digital-reputation-fraud.webp",
    "truffe-online.html": "digital-reputation-fraud.webp",
}

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.title_parts: list[str] = []
        self.in_title = False
        self.description = ""
        self.canonical = ""
        self.hreflangs: dict[str, str] = {}
        self.h1_count = 0
        self.ids: list[str] = []
        self.refs: list[tuple[str, str]] = []
        self.images: list[dict[str, str]] = []
        self.meta_properties: dict[str, str] = {}
        self.jsonld: list[str] = []
        self.in_jsonld = False
        self.json_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs_list: list[tuple[str, str | None]]) -> None:
        attrs = dict(attrs_list)
        if tag == "html":
            self.lang = attrs.get("lang") or ""
        if tag == "title":
            self.in_title = True
        if tag == "meta" and (attrs.get("name") or "").lower() == "description":
            self.description = attrs.get("content") or ""
        if tag == "meta" and attrs.get("property"):
            self.meta_properties[attrs["property"] or ""] = attrs.get("content") or ""
        if tag == "link" and (attrs.get("rel") or "").lower() == "canonical":
            self.canonical = attrs.get("href") or ""
        if tag == "link" and (attrs.get("rel") or "").lower() == "alternate" and attrs.get("hreflang"):
            self.hreflangs[attrs["hreflang"] or ""] = attrs.get("href") or ""
        if tag == "h1":
            self.h1_count += 1
        if attrs.get("id"):
            self.ids.append(attrs["id"] or "")
        if tag == "img":
            self.images.append({key: value or "" for key, value in attrs.items()})
        for attribute in ("href", "src", "poster"):
            value = attrs.get(attribute)
            if value:
                self.refs.append((attribute, value))
        if tag == "script" and (attrs.get("type") or "").lower() == "application/ld+json":
            self.in_jsonld = True
            self.json_parts = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self.in_title = False
        if tag == "script" and self.in_jsonld:
            self.in_jsonld = False
            self.jsonld.append("".join(self.json_parts).strip())
            self.json_parts = []

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_jsonld:
            self.json_parts.append(data)

    @property
    def title(self) -> str:
        return "".join(self.title_parts).strip()


def local_target(page: Path, reference: str) -> tuple[Path | None, str]:
    parsed = urlsplit(reference)
    if parsed.scheme or parsed.netloc or reference.startswith(("mailto:", "tel:", "javascript:", "data:")):
        return None, ""
    path = unquote(parsed.path)
    if not path:
        return page, parsed.fragment
    if path == "/":
        return ROOT / "index.html", parsed.fragment
    target = (ROOT / path.lstrip("/")) if path.startswith("/") else (page.parent / path)
    if path.endswith("/"):
        target /= "index.html"
    return target.resolve(), parsed.fragment


def main() -> int:
    errors: list[str] = []
    pages: dict[Path, PageParser] = {}
    html_files = sorted(ROOT.glob("*.html"))
    if len(html_files) != 39:
        errors.append(f"attese 39 pagine HTML, trovate {len(html_files)}")

    for page in html_files:
        parser = PageParser()
        try:
            html_text = page.read_text(encoding="utf-8")
            parser.feed(html_text)
        except Exception as exc:
            errors.append(f"{page.name}: HTML non leggibile: {exc}")
            continue
        pages[page.resolve()] = parser

        header_logos = [
            image for image in parser.images
            if "brand-logo" in (image.get("class") or "").split()
        ]
        if len(header_logos) != 1:
            errors.append(f"{page.name}: atteso un logo header, trovati {len(header_logos)}")
        elif (
            header_logos[0].get("src") != f"logo-lizzani.svg?v={LOGO_VERSION}"
            or header_logos[0].get("width") != "1200"
            or header_logos[0].get("height") != "340"
            or not (header_logos[0].get("alt") or "").strip()
        ):
            errors.append(f"{page.name}: logo header nuovo mancante o errato")

        footer_logos = [
            image for image in parser.images
            if "brand-full" in (image.get("class") or "").split()
        ]
        if len(footer_logos) != 1:
            errors.append(f"{page.name}: atteso un logo footer, trovati {len(footer_logos)}")
        elif (
            footer_logos[0].get("src") != f"logo-lizzani-reversed.svg?v={LOGO_VERSION}"
            or footer_logos[0].get("width") != "1200"
            or footer_logos[0].get("height") != "340"
            or not (footer_logos[0].get("alt") or "").strip()
        ):
            errors.append(f"{page.name}: logo footer nuovo mancante o errato")

        obsolete_visuals = ("marchio-lizzani.png", 'src="logo-lizzani.png"', "footer-wordmark")
        for obsolete in obsolete_visuals:
            if obsolete in html_text:
                errors.append(f"{page.name}: riferimento visivo obsoleto → {obsolete}")
        for forbidden in ("utm_source", "chatgpt.com"):
            if forbidden in html_text:
                errors.append(f"{page.name}: traccia vietata presente → {forbidden}")

        duplicate_ids = sorted({item for item in parser.ids if parser.ids.count(item) > 1})
        if duplicate_ids:
            errors.append(f"{page.name}: id duplicati: {', '.join(duplicate_ids)}")

        if page.name in MAIN_PAGES:
            if parser.lang not in {"it", "en"}:
                errors.append(f"{page.name}: attributo lang mancante o non valido")
            if not parser.title:
                errors.append(f"{page.name}: title mancante")
            if not parser.description:
                errors.append(f"{page.name}: meta description mancante")
            if not parser.canonical.startswith("https://studiolegalelizzani.com/"):
                errors.append(f"{page.name}: canonical mancante o non assoluto")
            if not parser.jsonld:
                errors.append(f"{page.name}: JSON-LD mancante")
            if parser.h1_count != 1:
                errors.append(f"{page.name}: atteso un solo H1, trovati {parser.h1_count}")

        if page.name == ARTICLE_PAGE:
            expected_url = f"https://studiolegalelizzani.com/{ARTICLE_PAGE}"
            required_markers = (
                "<title>Truffe crypto e falsi investimenti: tutela e recupero | Lizzani</title>",
                'meta name="description"',
                f'<link rel="canonical" href="{expected_url}">',
                "Truffe finanziarie online e falsi investimenti in criptovalute: strumenti di tutela e recupero dei capitali</h1>",
                '"@type": "Article"',
                '"@type": "BreadcrumbList"',
                "Fonti istituzionali",
                "Link verificati il 25 agosto 2026",
            )
            for marker in required_markers:
                if marker not in html_text:
                    errors.append(f"{page.name}: requisito articolo mancante → {marker}")
            article_images = [
                image for image in parser.images
                if image.get("src") == ARTICLE_IMAGE
            ]
            if len(article_images) != 1:
                errors.append(f"{page.name}: hero editoriale mancante o duplicata")
            else:
                image = article_images[0]
                if image.get("width") != "1536" or image.get("height") != "864":
                    errors.append(f"{page.name}: dimensioni hero errate")
                if image.get("loading") != "eager" or image.get("fetchpriority") != "high":
                    errors.append(f"{page.name}: priorità hero errata")
                if not (image.get("alt") or "").strip():
                    errors.append(f"{page.name}: alt hero mancante")
            image_path = ROOT / ARTICLE_IMAGE
            if not image_path.exists():
                errors.append(f"{page.name}: immagine articolo mancante")
            else:
                with Image.open(image_path) as image:
                    if image.format != "WEBP" or image.size != (1536, 864):
                        errors.append(f"{page.name}: immagine articolo non WebP 1536x864")
            expected_image_url = f"https://studiolegalelizzani.com/{ARTICLE_IMAGE}"
            if parser.meta_properties.get("og:image") != expected_image_url:
                errors.append(f"{page.name}: og:image errata")
            if not any('"datePublished": "2026-08-25"' in item and expected_image_url in item for item in parser.jsonld):
                errors.append(f"{page.name}: Article JSON-LD incompleto")

        if page.name == DATA_ARTICLE_PAGE:
            expected_url = f"https://studiolegalelizzani.com/{DATA_ARTICLE_PAGE}"
            required_markers = (
                "<title>Protezione dati 2026: obblighi e sanzioni | Lizzani</title>",
                f'<link rel="canonical" href="{expected_url}">',
                "Protezione dei dati nel 2026: obblighi, sanzioni e nuovi standard operativi</h1>",
                '"@type":"Article"',
                '"@type":"BreadcrumbList"',
                "Link verificati il 25 agosto 2026",
                "Non risultano fonti indipendenti sufficienti a documentare un primato mondiale",
                "https://smartbusinesssolutionsrl.com/smartpdf/",
                "https://smartbusinesssolutionsrl.com/wp-content/themes/smart-business-solution/smartpdf/index.html",
                "https://smartbusinesssolutionsrl.com/smartpdf/pseudonimizzazione-documenti-prima-ai/",
            )
            for marker in required_markers:
                if marker not in html_text:
                    errors.append(f"{page.name}: requisito articolo dati mancante → {marker}")
            if parser.h1_count != 1:
                errors.append(f"{page.name}: atteso un solo H1, trovati {parser.h1_count}")
            article_images = [image for image in parser.images if image.get("src") == DATA_ARTICLE_IMAGE]
            if len(article_images) != 1:
                errors.append(f"{page.name}: hero dati mancante o duplicata")
            else:
                image = article_images[0]
                if image.get("width") != "1536" or image.get("height") != "864":
                    errors.append(f"{page.name}: dimensioni hero dati errate")
                if image.get("loading") != "eager" or image.get("fetchpriority") != "high":
                    errors.append(f"{page.name}: priorità hero dati errata")
                if not (image.get("alt") or "").strip():
                    errors.append(f"{page.name}: alt hero dati mancante")
            image_path = ROOT / DATA_ARTICLE_IMAGE
            if not image_path.exists():
                errors.append(f"{page.name}: immagine articolo dati mancante")
            else:
                with Image.open(image_path) as image:
                    if image.format != "WEBP" or image.size != (1536, 864):
                        errors.append(f"{page.name}: immagine dati non WebP 1536x864")
            expected_image_url = f"https://studiolegalelizzani.com/{DATA_ARTICLE_IMAGE}"
            if parser.meta_properties.get("og:image") != expected_image_url:
                errors.append(f"{page.name}: og:image dati errata")
            if not any('"datePublished":"2026-08-25"' in item and expected_image_url in item for item in parser.jsonld):
                errors.append(f"{page.name}: Article JSON-LD dati incompleto")
            for forbidden_title_rule in ("overflow-wrap:anywhere", "word-break:break-all", "hyphens:auto"):
                if forbidden_title_rule in html_text.replace(" ", "").lower():
                    errors.append(f"{page.name}: regola titoli vietata → {forbidden_title_rule}")

        if page.name in PRACTICE_PAIRS:
            expected_lang, twin = PRACTICE_PAIRS[page.name]
            own_url = f"https://studiolegalelizzani.com/{page.name}"
            twin_url = f"https://studiolegalelizzani.com/{twin}"
            if parser.lang != expected_lang:
                errors.append(f"{page.name}: lang atteso {expected_lang}, trovato {parser.lang or 'mancante'}")
            expected_it = own_url if expected_lang == "it" else twin_url
            expected_en = own_url if expected_lang == "en" else twin_url
            if parser.hreflangs.get("it") != expected_it:
                errors.append(f"{page.name}: hreflang it mancante o errato")
            if parser.hreflangs.get("en") != expected_en:
                errors.append(f"{page.name}: hreflang en mancante o errato")
            if parser.hreflangs.get("x-default") != expected_it:
                errors.append(f"{page.name}: hreflang x-default mancante o errato")

        for index, raw_json in enumerate(parser.jsonld, 1):
            try:
                payload = json.loads(raw_json)
            except json.JSONDecodeError as exc:
                errors.append(f"{page.name}: JSON-LD #{index} non valido: {exc}")
                continue
            if page.name in PRACTICE_PAIRS:
                nodes = payload.get("@graph", []) if isinstance(payload, dict) else []
                types = {node.get("@type") for node in nodes if isinstance(node, dict)}
                required = {"LegalService", "Service", "BreadcrumbList", "FAQPage"}
                missing = required - types
                if missing:
                    errors.append(f"{page.name}: JSON-LD privo di {', '.join(sorted(missing))}")

    for page_path, parser in pages.items():
        for attribute, reference in parser.refs:
            target, fragment = local_target(page_path, reference)
            if target is None:
                continue
            if not target.exists():
                errors.append(f"{page_path.name}: {attribute} rotto → {reference}")
                continue
            if fragment and target.suffix.lower() == ".html":
                target_parser = pages.get(target.resolve())
                if target_parser and fragment not in target_parser.ids:
                    errors.append(f"{page_path.name}: ancora inesistente → {reference}")

    pages_with_editorial_photo: set[str] = set()
    editorial_classes = {"practice-hero__image", "practice-photo-band__image"}
    for page_path, parser in pages.items():
        editorial_images = [
            image for image in parser.images
            if editorial_classes.intersection((image.get("class") or "").split())
        ]
        if editorial_images:
            pages_with_editorial_photo.add(page_path.name)
        if page_path.name not in PHOTO_LANDINGS:
            continue
        if len(editorial_images) != 1:
            errors.append(
                f"{page_path.name}: attesa una fotografia editoriale, trovate {len(editorial_images)}"
            )
            continue
        image = editorial_images[0]
        expected_name = PHOTO_LANDINGS[page_path.name]
        expected_src = f"assets/images/{expected_name}?v={PHOTO_ASSET_VERSION}"
        if image.get("src") != expected_src:
            errors.append(f"{page_path.name}: fotografia inattesa → {image.get('src') or 'mancante'}")
        if not (image.get("alt") or "").strip():
            errors.append(f"{page_path.name}: alt della fotografia vuoto")
        if image.get("width") != "1536" or image.get("height") != "864":
            errors.append(f"{page_path.name}: dimensioni fotografia mancanti o errate")
        target, _ = local_target(page_path, image.get("src") or "")
        if target and target.exists():
            header = target.read_bytes()[:12]
            if not (header[:4] == b"RIFF" and header[8:12] == b"WEBP"):
                errors.append(f"{page_path.name}: {expected_name} non è un WebP reale")
        expected_og = (
            f"https://studiolegalelizzani.com/assets/images/"
            f"{expected_name}?v={PHOTO_ASSET_VERSION}"
        )
        if parser.meta_properties.get("og:image") != expected_og:
            errors.append(f"{page_path.name}: og:image specifica mancante o errata")
        if parser.meta_properties.get("og:image:width") != "1536":
            errors.append(f"{page_path.name}: og:image:width errata")
        if parser.meta_properties.get("og:image:height") != "864":
            errors.append(f"{page_path.name}: og:image:height errata")
        if not parser.meta_properties.get("og:image:alt", "").strip():
            errors.append(f"{page_path.name}: og:image:alt vuota")

    unexpected_photo_pages = pages_with_editorial_photo - set(PHOTO_LANDINGS)
    missing_photo_pages = set(PHOTO_LANDINGS) - pages_with_editorial_photo
    if unexpected_photo_pages:
        errors.append(
            "fotografie editoriali presenti fuori dalle 25 landing: "
            + ", ".join(sorted(unexpected_photo_pages))
        )
    if missing_photo_pages:
        errors.append(
            "landing prive di fotografia editoriale: "
            + ", ".join(sorted(missing_photo_pages))
        )

    for page_path, parser in pages.items():
        stylesheet_refs = [
            reference for attribute, reference in parser.refs
            if attribute == "href" and reference.startswith("assets/")
            and reference.split("?", 1)[0].endswith(".css")
        ]
        for stylesheet in stylesheet_refs:
            bare = stylesheet.split("?", 1)[0]
            if bare == "assets/base.css":
                expected = f"{bare}?v={BASE_ASSET_VERSION}"
                if stylesheet != expected:
                    errors.append(f"{page_path.name}: versione base.css errata → {stylesheet}")
            if bare == "assets/components.css":
                expected = f"{bare}?v={COMPONENT_ASSET_VERSION}"
                if stylesheet != expected:
                    errors.append(f"{page_path.name}: versione CSS errata → {stylesheet}")

    components_css = ROOT / "assets" / "components.css"
    if not components_css.exists():
        errors.append("assets/components.css: file mancante")
    else:
        components_text = components_css.read_text(encoding="utf-8")
        missing_markers = [
            marker for marker in COMPONENT_HOVER_MARKERS
            if marker not in components_text
        ]
        if missing_markers:
            errors.append(
                "assets/components.css: regola logo hover/focus incompleta → "
                + ", ".join(missing_markers)
            )

    base_css = ROOT / "assets" / "base.css"
    if not base_css.exists():
        errors.append("assets/base.css: file mancante")
    else:
        base_text = base_css.read_text(encoding="utf-8")
        if ".blueprint-field::before" in base_text:
            errors.append("assets/base.css: reticolo blueprint ancora presente")
        if ".blueprint-field { position: relative; isolation: isolate; }" not in base_text:
            errors.append("assets/base.css: regola blueprint pulita mancante")

    required_svgs = {
        "logo-lizzani.svg": 'viewBox="0 0 1200 340"',
        "logo-lizzani-reversed.svg": 'viewBox="0 0 1200 340"',
        "favicon.svg": 'viewBox="0 0 512 512"',
    }
    for filename, marker in required_svgs.items():
        asset = ROOT / filename
        if not asset.exists():
            errors.append(f"{filename}: file mancante")
        elif marker not in asset.read_text(encoding="utf-8"):
            errors.append(f"{filename}: viewBox inatteso")

    sitemap_path = ROOT / "sitemap.xml"
    try:
        sitemap_root = ET.parse(sitemap_path).getroot()
        sitemap_urls = sitemap_root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
        sitemap_text = sitemap_path.read_text(encoding="utf-8")
        if "<priority>" in sitemap_text or "<changefreq>" in sitemap_text:
            errors.append("sitemap.xml: rimuovere priority/changefreq")
        locs = []
        for url_node in sitemap_urls:
            loc_node = url_node.find("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")
            lastmod_node = url_node.find("{http://www.sitemaps.org/schemas/sitemap/0.9}lastmod")
            if loc_node is None or not (loc_node.text or "").strip():
                errors.append("sitemap.xml: url senza loc")
                continue
            locs.append(loc_node.text.strip())
            if lastmod_node is None or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", lastmod_node.text or ""):
                errors.append(f"sitemap.xml: lastmod mancante o non data ISO → {loc_node.text}")
        expected_locs = set()
        for page in html_files:
            html_text = page.read_text(encoding="utf-8")
            robots_match = re.search(
                r'<meta\s+name="robots"\s+content="([^"]+)"', html_text, re.I
            )
            noindex = bool(robots_match and "noindex" in robots_match.group(1).lower())
            if page.name == "404.html" or noindex:
                continue
            expected_locs.add(
                "https://studiolegalelizzani.com/"
                if page.name == "index.html"
                else f"https://studiolegalelizzani.com/{page.name}"
            )
        missing_locs = sorted(expected_locs - set(locs))
        extra_locs = sorted(set(locs) - expected_locs)
        if missing_locs:
            errors.append("sitemap.xml: URL pubblicabili mancanti → " + ", ".join(missing_locs))
        if extra_locs:
            errors.append("sitemap.xml: URL extra → " + ", ".join(extra_locs))
        if "https://studiolegalelizzani.com/index.html" in locs:
            errors.append("sitemap.xml: /index.html non deve comparire, usare /")
        for excluded in (
            "https://studiolegalelizzani.com/404.html",
            "https://studiolegalelizzani.com/send-mail.php",
            "https://studiolegalelizzani.com/?lang=en",
        ):
            if f"<loc>{excluded}</loc>" in sitemap_text:
                errors.append(f"sitemap.xml: URL escluso presente → {excluded}")
        if "hreflang=\"de\"" in sitemap_text or "hreflang=\"es\"" in sitemap_text:
            errors.append("sitemap.xml: hreflang di lingue inesistenti")
    except Exception as exc:
        errors.append(f"sitemap.xml: non valida: {exc}")

    expected_raster_sizes = {
        "logo-lizzani.png": (1200, 340),
        "marchio-lizzani.png": (1200, 340),
        "apple-touch-icon.png": (180, 180),
        "og-image.png": (1200, 630),
    }
    for filename, expected_size in expected_raster_sizes.items():
        asset = ROOT / filename
        if not asset.exists():
            errors.append(f"{filename}: file mancante")
            continue
        try:
            with Image.open(asset) as image:
                image.verify()
            with Image.open(asset) as image:
                if image.size != expected_size:
                    errors.append(
                        f"{filename}: dimensioni {image.size}, attese {expected_size}"
                    )
        except Exception as exc:
            errors.append(f"{filename}: immagine non valida: {exc}")

    if errors:
        print(f"VERIFICA FALLITA: {len(errors)} problema/i")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"VERIFICA OK: {len(html_files)} pagine HTML")
    print("- link e asset locali presenti")
    print("- nessun id duplicato")
    print("- home e 12 landing con lang, title, description, canonical e un H1")
    print("- hreflang reciproci e JSON-LD richiesto validi")
    print(f"- {len(PHOTO_LANDINGS)} landing con fotografia WebP, dimensioni e Open Graph validi")
    print("- 39 header e 39 footer con il nuovo marchio")
    print("- sitemap allineata alle pagine indicizzabili, con lastmod e senza priority")
    print("- favicon, Apple touch icon e Open Graph validi")
    print(f"- components.css versionato {COMPONENT_ASSET_VERSION}")
    print(f"- base.css versionato {BASE_ASSET_VERSION} e privo di reticolo")
    print("- logo hover/focus e reduced motion presenti")
    return 0


if __name__ == "__main__":
    sys.exit(main())
