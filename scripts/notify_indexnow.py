#!/usr/bin/env python3
"""Ping IndexNow (Bing) for changed or listed URLs after a deploy.

Requires INDEXNOW_KEY in the environment. Do not invent a key. Host the same
value at https://studiolegalelizzani.com/{KEY}.txt (plain text, the key only).

If INDEXNOW_KEY is unset the script exits 0 with a skip message so deploys
are not blocked before the key exists.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOST = "studiolegalelizzani.com"
SITEMAP = ROOT / "sitemap.xml"
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}


def urls_from_sitemap() -> list[str]:
    tree = ET.parse(SITEMAP)
    return [node.text for node in tree.findall("sm:url/sm:loc", NS) if node.text]


def main() -> int:
    key = (os.environ.get("INDEXNOW_KEY") or "").strip()
    if not key:
        print(
            "IndexNow skipped: set INDEXNOW_KEY and publish {KEY}.txt at the site root."
        )
        return 0
    if not SITEMAP.exists():
        print("sitemap.xml missing; run python scripts/generate_sitemap.py", file=sys.stderr)
        return 1
    urls = urls_from_sitemap()
    if not urls:
        print("no URLs in sitemap.xml", file=sys.stderr)
        return 1
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key}.txt",
        "urlList": urls,
    }
    request = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            print(f"IndexNow {response.status}: {len(urls)} URL notified")
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        print(f"IndexNow HTTP {exc.code}: {detail}", file=sys.stderr)
        return 1
    except urllib.error.URLError as exc:
        print(f"IndexNow request failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
