#!/usr/bin/env python3
"""Stamp every CSS/JS reference in public/*.html with a content hash: css/main.css?v=1a2b3c4d.

Why: browsers keep /css/* and /js/* for a long time (see public/_headers). Without a version in the URL, a
visitor can get a new index.html with yesterday's main.css/main.js (unstyled markup, dead buttons). The hash
changes only when the file changes, so a deploy reaches everyone at once and unchanged files stay cached.

    python3 tools/asset_versions.py           # rewrite the HTML in place
    python3 tools/asset_versions.py --check   # exit 1 if any reference is stale (used by the smoke tests)
"""
from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

PUBLIC = Path(__file__).resolve().parent.parent / "public"
# href="css/main.css" · href="/css/main.css?v=0123abcd" · src="js/main.js"
REF = re.compile(r'(?P<attr>(?:href|src)=")(?P<path>/?(?:css|js)/[^"?]+\.(?:css|js))(?:\?v=[0-9a-f]*)?"')


def file_hash(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()[:8]


def stamp(html: str) -> str:
    def repl(m: re.Match) -> str:
        target = PUBLIC / m["path"].lstrip("/")
        if not target.exists():
            raise SystemExit(f"asset_versions: {m['path']} is referenced but missing in public/")
        return f'{m["attr"]}{m["path"]}?v={file_hash(target)}"'
    return REF.sub(repl, html)


def main() -> int:
    check = "--check" in sys.argv[1:]
    stale = []
    for page in sorted(PUBLIC.glob("*.html")):
        old = page.read_text()
        new = stamp(old)
        if new != old:
            stale.append(page.name)
            if not check:
                page.write_text(new)
    if check and stale:
        print(f"asset_versions: stale CSS/JS versions in {', '.join(stale)} — run python3 tools/asset_versions.py")
        return 1
    if not check:
        print(f"asset_versions: {'updated ' + ', '.join(stale) if stale else 'all up to date'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
