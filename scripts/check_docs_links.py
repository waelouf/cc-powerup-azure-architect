"""Check that every URL in the skill's markdown files still resolves.

Usage (from the repo root):
    python scripts/check_docs_links.py            # check all skill markdown
    python scripts/check_docs_links.py --verbose  # also list the OK links

Exits non-zero if any link is broken, so it can run in CI on a schedule.
Learn pages move often; a broken link here is a prompt to update
references/docs-map.md, not an emergency (the skill falls back to search).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import pathlib
import re
import sys
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "skills" / "azure-architect"
URL_RE = re.compile(r"https?://[^\s)|>`\"']+")
# Endpoints that are APIs or need parameters; not meant to be opened as pages.
SKIP_PREFIXES = (
    "https://learn.microsoft.com/api/mcp",
    "https://prices.azure.com/api/retail/prices",
)
HEADERS = {"User-Agent": "docs-link-checker/1.0"}


def collect_urls() -> dict[str, set[str]]:
    found: dict[str, set[str]] = {}
    for md in sorted(SKILL_DIR.rglob("*.md")):
        for url in URL_RE.findall(md.read_text(encoding="utf-8")):
            url = url.rstrip(".,;:")
            if "<" in url or url.startswith(SKIP_PREFIXES):
                continue  # templated example URL or API endpoint
            found.setdefault(url, set()).add(str(md.relative_to(ROOT)))
    return found


def check(url: str) -> tuple[str, int | str, str]:
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers=HEADERS)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return url, resp.status, resp.geturl()
        except urllib.error.HTTPError as e:
            if method == "HEAD" and e.code in (403, 405, 429):
                continue  # some hosts reject HEAD; retry with GET
            return url, e.code, url
        except Exception as e:  # noqa: BLE001 - report any network failure
            if method == "HEAD":
                continue
            return url, type(e).__name__, url
    return url, "unknown", url


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    args = ap.parse_args()

    urls = collect_urls()
    broken = 0
    with cf.ThreadPoolExecutor(max_workers=8) as pool:
        for url, status, final in pool.map(check, sorted(urls)):
            ok = isinstance(status, int) and status < 400
            if not ok:
                broken += 1
                print(f"BROKEN {status}  {url}\n        in: {', '.join(sorted(urls[url]))}")
            elif args.verbose:
                moved = f"  -> {final}" if final.rstrip("/") != url.rstrip("/") else ""
                print(f"ok     {status}  {url}{moved}")
    print(f"\n{len(urls)} links checked, {broken} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
