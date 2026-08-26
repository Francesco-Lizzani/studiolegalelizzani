#!/usr/bin/env python3
"""Generate sitemap.xml from publishable HTML pages.

lastmod policy: git last-commit date for the file (`%cs`) when .git exists;
otherwise the UTC date of the filesystem mtime. Hostinger FTP publishes this
tree without git, so mtime is the fallback.

Excludes: 404.html and any page whose robots meta contains noindex.
Home (index.html) is emitted as https://studiolegalelizzani.com/.
hreflang xhtml:link nodes are copied from each page's real alternate links.
priority and changefreq are omitted (ignored by Google).
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://studiolegalelizzani.com"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML = "http://www.w3.org/1999/xhtml"

HREFLANG_RE = re.compile(
    r'<link\s+rel="alternate"\s+hreflang="([^"]+)"\s+href="([^"]+)"\s*/?>',
    re.IGNORECASE,
)
ROBOTS_RE = re.compile(
    r'<meta\s+name="robots"\s+content="([^"]+)"\s*/?>',
    re.IGNORECASE,
)


def loc_for(page: Path) -> str:
    if page.name == "index.html":
        return f"{ORIGIN}/"
    return f"{ORIGIN}/{page.name}"


def is_indexable(html: str) -> bool:
    match = ROBOTS_RE.search(html)
    if not match:
        return True
    return "noindex" not in match.group(1).lower()


def hreflangs(html: str) -> list[tuple[str, str]]:
    seen: dict[str, str] = {}
    for lang, href in HREFLANG_RE.findall(html):
        seen[lang.lower()] = href
    # Stable order: it, en, then x-default, then any other real codes.
    order = ["it", "en", "x-default"]
    ordered: list[tuple[str, str]] = []
    for key in order:
        if key in seen:
            ordered.append((key, seen.pop(key)))
    for key in sorted(seen):
        ordered.append((key, seen[key]))
    return ordered


def lastmod(page: Path) -> str:
    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", page.name],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        date = (result.stdout or "").strip()
        if result.returncode == 0 and date:
            return date
    except OSError:
        pass
    stamp = dt.datetime.fromtimestamp(page.stat().st_mtime, tz=dt.timezone.utc)
    return stamp.date().isoformat()


def collect_urls() -> list[tuple[str, str, list[tuple[str, str]]]]:
    urls: list[tuple[str, str, list[tuple[str, str]]]] = []
    for page in sorted(ROOT.glob("*.html"), key=lambda p: loc_for(p)):
        if page.name == "404.html":
            continue
        html = page.read_text(encoding="utf-8")
        if not is_indexable(html):
            continue
        urls.append((loc_for(page), lastmod(page), hreflangs(html)))
    return urls


def render(urls: list[tuple[str, str, list[tuple[str, str]]]]) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<urlset xmlns="{NS}"',
        f'        xmlns:xhtml="{XHTML}">',
    ]
    for loc, modified, alts in urls:
        lines.append("  <url>")
        lines.append(f"    <loc>{loc}</loc>")
        lines.append(f"    <lastmod>{modified}</lastmod>")
        for lang, href in alts:
            lines.append(
                f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{href}"/>'
            )
        lines.append("  </url>")
    lines.append("</urlset>")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="exit 1 if sitemap.xml is stale (do not write)",
    )
    args = parser.parse_args()
    body = render(collect_urls())
    target = ROOT / "sitemap.xml"
    if args.check:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        strip_lastmod = lambda text: re.sub(r"\s*<lastmod>[^<]*</lastmod>", "", text)
        if strip_lastmod(current) != strip_lastmod(body):
            print("sitemap.xml is stale; run python scripts/generate_sitemap.py", file=sys.stderr)
            return 1
        print(f"sitemap.xml OK ({body.count('<loc>')} URL)")
        return 0
    target.write_text(body, encoding="utf-8", newline="\n")
    print(f"wrote sitemap.xml with {body.count('<loc>')} URL")
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
