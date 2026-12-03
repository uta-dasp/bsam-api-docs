#!/usr/bin/env python3
"""Validate portable Markdown links and generated BSAM reference coverage."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote, urlsplit


def without_fences(text):
    return re.sub(r'^```[^\n]*\n.*?^```\s*$', '', text, flags=re.M|re.S)


def anchors(text):
    result=set(re.findall(r'<a\s+(?:id|name)=[\"\']([^\"\']+)', text))
    used=Counter()
    for heading in re.findall(r'^#{1,6}\s+(.+?)\s*#*\s*$',without_fences(text),re.M):
        heading=re.sub(r'<[^>]+>','',heading).lower().replace('`','').replace('**','')
        heading=re.sub(r'[^\w\- ]','',heading)
        base=heading.replace(' ','-')
        n=used[base]
        used[base]+=1
        result.add(base+(f'-{n}' if n else ''))
    return result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,help='Also compare source file hashes against a local BSAM tree.')
    args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]
    generated={'.git','.site','.site-source','.venv','venv','__pycache__'}
    pages=[]
    for directory, subdirectories, filenames in os.walk(root):
        subdirectories[:]=sorted(name for name in subdirectories if name not in generated)
        pages.extend(Path(directory)/name for name in filenames if name.lower().endswith('.md'))
    pages.sort()
    errors=[];links=0
    page_text={p:p.read_text(encoding='utf-8-sig') for p in pages}
    page_anchors={p:anchors(t) for p,t in page_text.items()}
    for page,text in page_text.items():
        for match in re.finditer(r'(?<!!)\[[^\]\n]+\]\(([^)\n]+)\)',without_fences(text)):
            raw=match[1].strip().split(' "',1)[0].strip('<>')
            if urlsplit(raw).scheme or raw.startswith('//'):
                continue
            links+=1
            path,_,anchor=raw.partition('#')
            target=(page.parent/unquote(path)).resolve() if path else page
            if root not in target.parents and target!=root:
                errors.append(f'{page.relative_to(root)}: link escapes repository: {raw}')
            elif not target.is_file():
                errors.append(f'{page.relative_to(root)}: missing link: {raw}')
            elif anchor and target.suffix=='.md' and unquote(anchor) not in page_anchors.get(target,set()):
                errors.append(f'{page.relative_to(root)}: missing anchor: {raw}')
    inv=json.loads((root/'docs/appendices/source-inventory.json').read_text())
    symbols=json.loads((root/'docs/appendices/symbols.json').read_text())
    if len(inv['files'])!=inv['summary']['source_files']:
        errors.append('Source inventory file count mismatch.')
    if len(symbols)!=inv['summary']['procedure_definitions']:
        errors.append('Source inventory procedure count mismatch.')
    count=Counter(p['source'] for p in symbols)
    for entry in inv['files']:
        page=root/'docs/source-api'/entry['page']
        if not page.is_file():
            errors.append('Missing source page '+entry['page'])
        if count[entry['path']]!=entry['routines']:
            errors.append('Routine count mismatch '+entry['path'])
        if args.source:
            sourcefile=args.source/entry['path']
            if not sourcefile.is_file() or hashlib.sha256(sourcefile.read_bytes()).hexdigest()!=entry['sha256']:
                errors.append('Source missing or changed: '+entry['path'])
    for p in symbols:
        if p['args']!=[a['name'] for a in p['arguments']]:
            errors.append('Argument list mismatch '+p['source']+'::'+p['name'])
        if p['end']<p['start']:
            errors.append('Invalid source span '+p['source']+'::'+p['name'])
        if re.match(r'\s*(write|print|stop|format|call)\b',p['signature'],re.I):
            errors.append('Executable statement misidentified as procedure '+p['source']+'::'+p['name'])
        if p['kind']=='function':
            prefix=re.split(r'\bfunction\b',p['signature'],maxsplit=1,flags=re.I)[0]
            if re.search(r'\b(integer|real|logical|complex|character|precision|type|class)\b',prefix,re.I) and 'by default implicit typing' in p.get('return_declaration',''):
                errors.append('Explicit return type lost '+p['source']+'::'+p['name'])
    report={'markdown_files':len(pages),'local_links_checked':links,**inv['summary'],'errors':errors}
    print(json.dumps(report,indent=2))
    raise SystemExit(1 if errors else 0)


if __name__=='__main__':
    main()
