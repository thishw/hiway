#!/usr/bin/env python3
"""Tell IndexNow (Bing, Yandex and the other participating engines) about every URL in the site's sitemap.

The key is the public file ``static/<key>.txt`` whose content is its own name (32 hex
characters); IndexNow fetches ``https://<host>/<key>.txt`` to check that we own the host.
Nothing here is secret.

``pages.yml`` runs this after GitHub Pages has deployed, against the live sitemap, so only
URLs that are already served are submitted. The sitemap is small (well under IndexNow's
10,000-URL limit per request), so every deploy submits the whole list.

Usage:
  scripts/indexnow.py --sitemap https://hiway.thishw.com/sitemap.xml          # submit
  scripts/indexnow.py --sitemap public/sitemap.xml --dry-run                  # print payload
Exit status: 0 when IndexNow answers 200 or 202 (or on --dry-run), 1 otherwise.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENDPOINT = "https://api.indexnow.org/indexnow"
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
KEY_NAME = re.compile(r"^[0-9a-f]{32}$")
LIMIT = 10_000


def find_key(static: Path) -> str:
    """The one static/<32 hex>.txt whose content equals its name."""
    keys = [
        p.stem
        for p in sorted(static.glob("*.txt"))
        if KEY_NAME.match(p.stem) and p.read_text(encoding="utf-8").strip() == p.stem
    ]
    if len(keys) != 1:
        raise SystemExit(f"indexnow: expected one key file in {static}, found {len(keys)}")
    return keys[0]


def _read(src: str) -> bytes:
    if re.match(r"^https?://", src):
        req = urllib.request.Request(src, headers={"User-Agent": "hiway-site-indexnow"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read()
    return Path(src).read_bytes()


def sitemap_urls(src: str, base: str | None = None) -> list[str]:
    """Every <loc> of a sitemap, following a sitemap index one level down.

    A child sitemap is read from the same place as the index: over HTTP when the index came
    over HTTP, otherwise from the local build directory (``public/``) at the same path.
    """
    root = ET.fromstring(_read(src))
    locs = [e.text.strip() for e in root.iter(f"{NS}loc") if e.text]
    if root.tag != f"{NS}sitemapindex":
        return locs
    out: list[str] = []
    for child in locs:
        if re.match(r"^https?://", src):
            out += sitemap_urls(child)
        else:
            local = Path(src).parent / urllib.parse.urlparse(child).path.lstrip("/")
            out += sitemap_urls(str(local))
    return out


def payload(urls: list[str], key: str) -> dict:
    hosts = {urllib.parse.urlparse(u).netloc for u in urls}
    if len(hosts) != 1:
        raise SystemExit(f"indexnow: sitemap URLs span {len(hosts)} hosts: {sorted(hosts)}")
    host = hosts.pop()
    unique = list(dict.fromkeys(urls))[:LIMIT]
    return {
        "host": host,
        "key": key,
        "keyLocation": f"https://{host}/{key}.txt",
        "urlList": unique,
    }


def submit(body: dict) -> int:
    req = urllib.request.Request(
        ENDPOINT,
        data=json.dumps(body).encode("utf-8"),
        method="POST",
        headers={"Content-Type": "application/json; charset=utf-8"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--sitemap", required=True, help="sitemap URL or local path (public/sitemap.xml)")
    ap.add_argument("--static", default=str(ROOT / "static"), help="directory holding <key>.txt")
    ap.add_argument("--dry-run", action="store_true", help="print the JSON payload, send nothing")
    args = ap.parse_args(argv)

    body = payload(sitemap_urls(args.sitemap), find_key(Path(args.static)))
    if args.dry_run:
        print(json.dumps(body, indent=2))
        return 0
    status = submit(body)
    print(f"indexnow: {len(body['urlList'])} URLs for {body['host']} → HTTP {status}")
    return 0 if status in (200, 202) else 1


if __name__ == "__main__":
    sys.exit(main())
