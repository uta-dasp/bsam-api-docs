#!/usr/bin/env python3
"""Independently compare the catalogue against fparser's Fortran grammar.

The builder locates definitions with a lightweight scanner; this audit uses
Fortran2003 statement parsers instead. Interfaces are declarations, not counted
as implementation definitions. Requires the pinned documentation dependencies.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from fparser.common.readfortran import FortranStringReader
from fparser.common.sourceinfo import FortranFormat
from fparser.two import Fortran2003
from fparser.two.parser import ParserFactory


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,required=True)
    args=ap.parse_args()
    root=Path(__file__).resolve().parents[1]
    symbols=json.loads((root/'docs/appendices/symbols.json').read_text())
    inventory=json.loads((root/'docs/appendices/source-inventory.json').read_text())
    actual={(p['source'],p['start'],p['name'].lower()) for p in symbols if p['kind']!='C++ function/method'}
    expected=set()
    ParserFactory().create(std='f2008')
    for entry in inventory['files']:
        if entry['language']!='Fortran':
            continue
        path=args.source/entry['path']
        reader=FortranStringReader(path.read_text(encoding='utf-8',errors='replace'))
        reader.set_format(FortranFormat(path.suffix.lower()!='.f',False))
        interface=0
        for item in reader:
            if not hasattr(item,'line'):
                continue
            line=item.line
            if re.match(r'^(abstract\s+)?interface\b',line,re.I):
                interface+=1
            if re.match(r'^end\s*interface',line,re.I):
                interface-=1
            if interface or not re.search(r'\b(subroutine|function|program)\b',line,re.I):
                continue
            for stmtclass in (Fortran2003.Subroutine_Stmt,Fortran2003.Function_Stmt,Fortran2003.Program_Stmt):
                try:
                    parsed=stmtclass(line)
                except Exception:
                    continue
                expected.add((entry['path'],item.span[0],str(parsed.items[1]).lower()))
                break
    result={'audit':'Independent Fortran statement grammar versus generated source catalogue','grammar_definitions':len(expected),'catalogued_definitions':len(actual),'missing':sorted(expected-actual),'extra':sorted(actual-expected)}
    target=root/'docs/appendices/signature-audit.json'
    target.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
    raise SystemExit(1 if result['missing'] or result['extra'] else 0)


if __name__=='__main__':
    main()
