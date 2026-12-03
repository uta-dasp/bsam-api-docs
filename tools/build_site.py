#!/usr/bin/env python3
"""Stage the existing Markdown without changing it, then build the static site.

python -m pip install -r tools/site-requirements.txt
python tools/build_site.py
python tools/build_site.py --serve
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGING = ROOT / ".site-source"


def stage() -> int:
    # Only these known generated directories may be cleared. Check absolute
    # containment before a recursive filesystem operation on any platform.
    expected = (ROOT / ".site-source").resolve()
    if STAGING.resolve() != expected or expected.parent != ROOT.resolve():
        raise RuntimeError("The staging path is outside the documentation repository")
    if expected.exists():
        shutil.rmtree(expected)
    expected.mkdir()
    sources = []
    for directory in (ROOT / "docs", ROOT / "examples"):
        sources.extend(p for p in directory.rglob("*") if p.is_file())
    sources.extend(ROOT / p for p in ("README.md", "CONTRIBUTING.md", "NOTICE.md", "HOSTING.md"))
    for source in sources:
        relative = source.relative_to(ROOT)
        # README continues to work on GitHub. The site gets conventional index
        # files so URLs and sidebar links remain predictable.
        if source.name == "README.md":
            relative = relative.with_name("index.md")
        target = expected / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix.lower() == ".md":
            text = source.read_text(encoding="utf-8-sig")
            # Replace only Markdown link destinations, not code examples or prose.
            text = re.sub(r"(\]\([^\n)]*)\bREADME\.md(?=[#)])", r"\1index.md", text)
            target.write_text(text, encoding="utf-8", newline="\n")
        else:
            shutil.copyfile(source, target)
    shutil.copytree(ROOT / "site_assets", expected / "assets", dirs_exist_ok=True)
    (expected / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n"
        "Sitemap: https://uta-dasp.github.io/bsam-api-docs/sitemap.xml\n",
        encoding="utf-8",
    )
    return len(sources)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serve", action="store_true", help="Serve on http://127.0.0.1:8000")
    args = parser.parse_args()
    count = stage()
    print(f"Staged {count} documentation/download files.", flush=True)
    command = [sys.executable, "-m", "mkdocs", "serve" if args.serve else "build"]
    if args.serve:
        command += ["--dev-addr", "127.0.0.1:8000"]
    else:
        command += ["--strict"]
    return subprocess.call(command, cwd=ROOT)


if __name__ == "__main__":
    raise SystemExit(main())
