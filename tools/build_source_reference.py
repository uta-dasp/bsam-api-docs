#!/usr/bin/env python3
"""Rebuild a traceable BSAM source reference; never executes solver code.

Requires fparser, tree-sitter and tree-sitter-cpp. No source is downloaded.
Usage: python tools/build_source_reference.py --source ../bsam20
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from fparser.common.readfortran import FortranStringReader
from fparser.common.sourceinfo import FortranFormat
from tree_sitter import Language, Parser
import tree_sitter_cpp


START = re.compile(r"^\s*((?:(?:recursive|pure|impure|elemental|module)\s+)*(?:(?:double\s*precision|integer|real|complex|logical|character|type|class)(?:\s*(?:\([^)]*\)|\*\d+|\*\([^)]*\)))?\s*)?(?:(?:recursive|pure|impure|elemental|module)\s+)*)\b(subroutine|function|program)\s+(\w+)\s*(\([^)]*\))?", re.I)
END = re.compile(r"^\s*end\s*(subroutine|function|program)\b|^\s*end\s*$", re.I)
DECL = re.compile(r"^(integer\b|real\b|double\s*precision\b|complex\b|logical\b|character\b|type\s*\([^)]*\)|class\s*\([^)]*\)|procedure\s*\([^)]*\))(.*)$", re.I)
PARSERS = {'inp_ini', 'inp_block', 'inp_star', 'solve_ini', 'ufunction_ini', 'moisture', 'iap_ini', 'ibn_ini', 'con_ini', 'table_ini', 'stat_dist_ini', 'mat_ini', 'fai_ini', 'usf_ini', 'crk_ini', 'mod_fe_input', 'material', 'interface_material', 'material_param', 'table', 'ufunction', 'statistical_dist'}


def split_top(text: str, sep=',') -> list[str]:
    out, part, level, quote = [], '', 0, ''
    for ch in text:
        if quote:
            part += ch
            if ch == quote:
                quote = ''
        elif ch in "\"'":
            quote = ch
            part += ch
        elif ch == '(':
            level += 1
            part += ch
        elif ch == ')':
            level -= 1
            part += ch
        elif ch == sep and level == 0:
            out.append(part.strip())
            part = ''
        else:
            part += ch
    if part.strip():
        out.append(part.strip())
    return out


def cell(s):
    return str(s).replace('|', '&#124;').replace('\n', ' ').replace('<', '&lt;').replace('>', '&gt;')


def inline(s):
    return '`' + str(s).replace('\n',' ').replace('|','\\|').replace('`', '') + '`'


def preceding_comments(lines, start, fixed=False):
    found = []
    for line in reversed(lines[max(0, start-400):start-1]):
        if not line.strip():
            continue
        if line.lstrip().startswith('!') or (fixed and line[:1] in 'cC*'):
            found.append(re.sub(r'^\s*[!cC*]>?\s?', '', line).strip())
        else:
            break
    return list(reversed(found))


def brief(comments, name):
    for idx, line in enumerate(comments):
        if '@brief' in line or '\\brief' in line:
            s = re.sub(r'.*[@\\]brief\s*', '', line)
            if not s:
                s = ' '.join(x for x in comments[idx+1:idx+4] if not x.startswith('@'))
            if s.strip('=- '):
                return s.strip(), 'source comment'
    usable = [x for x in comments if x and not re.match(r'[-=*_@\\#]|\d|copyright', x, re.I)]
    if usable:
        return ' '.join(usable[:3])[:550], 'source comment'
    verbs = {'get':'Retrieve', 'set':'Set', 'init':'Initialize', 'setup':'Set up', 'read':'Read', 'write':'Write', 'update':'Update', 'calc':'Calculate', 'compute':'Compute', 'solve':'Solve', 'find':'Find', 'check':'Check', 'copy':'Copy', 'delete':'Delete', 'add':'Add', 'remove':'Remove', 'allocate':'Allocate', 'deallocate':'Deallocate', 'convert':'Convert', 'construct':'Construct'}
    words = name.lower().split('_')
    if words[0] in verbs:
        return verbs[words[0]] + ' ' + ' '.join(words[1:]) + ' (name-based interpretation; inspect implementation for physical meaning).', 'inferred'
    return 'Implementation routine; a reliable prose description is not supplied in the source comments. Use the module context, argument declarations and call list below.', 'unresolved'


def param_comment(comments, arg):
    for i, c in enumerate(comments):
        m = re.search(r'[@\\]param(?:\s*\[[^]]*\])?\s+(\w+)\s*(.*)', c, re.I)
        if m and m[1].lower() == arg.lower():
            out = m[2]
            for nxt in comments[i+1:i+3]:
                if nxt.startswith(('@', '\\')) or not nxt:
                    break
                out += ' ' + nxt
            return out.strip()
    return ''


def declared_args(proc, statements, lines):
    results = []
    for arg in proc['args']:
        key = arg.strip().lower()
        if key=='*':
            results.append({'name':arg,'declaration':'Alternate-return label dummy; not a data variable','intent':'control flow','shape':'not applicable','optional':False,'meaning':'Caller supplies an alternate-return label using Fortran alternate-return syntax. This legacy interface uses the label to transfer control.','line':proc['start']})
            continue
        match = None
        for line, span in statements:
            m = DECL.match(line)
            if not m:
                continue
            if '::' in line:
                attrs, entities = line.split('::', 1)
            else:
                # Old-style declarations: REAL*8 X, REAL(8) X, CHARACTER*(*) X.
                old = re.match(r'^(?:double\s*precision|integer|real|complex|logical|character)(?:\s*(?:\([^)]*\)|\*\([^)]*\)|\*\d+))?\s+(.+)$', line, re.I)
                if not old:
                    continue
                entities = old[1]
                attrs = line[:old.start(1)].strip()
            for entity in split_top(entities):
                em = re.match(r'(\w+)\s*(\([^)]*\))?', entity)
                if em and em[1].lower() == key:
                    im = re.search(r'intent\s*\(([^)]*)\)', attrs, re.I)
                    dm = re.search(r'dimension\s*(\([^)]*\))', attrs, re.I)
                    tail = lines[span[0]-1].partition('!')[2].lstrip('> ')
                    match = {'name':arg, 'declaration':attrs.strip()+' :: '+entity.strip(), 'intent': im[1] if im else 'not declared', 'shape':em[2] or (dm[1] if dm else 'scalar / see type'), 'optional':bool(re.search(r'\boptional\b', attrs,re.I)), 'meaning':param_comment(proc['comments'],arg) or tail or 'Meaning not documented; declaration and calling context are the available evidence.', 'line':span[0]}
                    break
            if match:
                break
        if not match:
            dim = None
            for line, span in statements:
                if re.match(r'^dimension\b',line,re.I):
                    for ent in split_top(re.sub(r'^dimension\s*(?:::)?\s*','',line,flags=re.I)):
                        dm=re.match(r'(\w+)\s*(\(.*\))',ent)
                        if dm and dm[1].lower()==key:
                            dim=(dm[2],span[0])
            implicit_none = any(re.match(r'^implicit\s+none',ln,re.I) for ln,_ in statements)
            implicit_overrides = [ln for ln,_ in statements if re.match(r'^implicit\b',ln,re.I) and not re.match(r'^implicit\s+none',ln,re.I)]
            declaration='Not resolved by extraction (include, host association or external declaration may apply).'
            if not implicit_none and not implicit_overrides and re.match(r'^\w+$',key):
                declaration=('INTEGER' if key[:1] in 'ijklmn' else 'default REAL')+' by default implicit typing (not an explicit declaration)'
            elif implicit_overrides:
                declaration='Implicit typing specification: '+'; '.join(implicit_overrides)
            match = {'name':arg, 'declaration':declaration, 'intent':'not declared', 'shape':dim[0] if dim else 'not explicitly resolved', 'optional':False, 'meaning':param_comment(proc['comments'],arg) or 'Physical meaning is undocumented; implicit type information is not a physical interpretation.', 'line':None}
        results.append(match)
    return results


def fortran(path, relative):
    text = path.read_text(encoding='utf-8', errors='replace')
    lines = text.splitlines()
    reader = FortranStringReader(text, ignore_comments=True)
    reader.set_format(FortranFormat(path.suffix.lower() != '.f', False))
    statements, warnings = [], []
    try:
        for item in reader:
            if hasattr(item, 'line'):
                statements.append((item.line, item.span))
    except Exception as exc:
        warnings.append(str(exc)[:300])
    procs, stack, module, interfaces = [], [], '', 0
    prototypes=[]
    prototype_stack=[]
    for idx, (line, span) in enumerate(statements):
        if re.match(r'^\s*(abstract\s+)?interface\b',line,re.I):
            interfaces += 1
        if re.match(r'^\s*end\s*interface\b',line,re.I):
            interfaces = max(0,interfaces-1)
        mm = re.match(r'^module\s+(?!procedure\b|subroutine\b|function\b)(\w+)',line,re.I)
        if mm:
            module = mm[1]
        if re.match(r'^end\s*module',line,re.I):
            module = ''
        sm = START.match(line)
        if sm and interfaces:
            proto={'name':sm[3], 'kind':'Fortran interface '+sm[2].lower(), 'signature':line, 'args':split_top((sm[4] or '()')[1:-1]), 'start':span[0], 'index':idx, 'comments':preceding_comments(lines,span[0]),'source':relative,'module':module}
            prototypes.append(proto)
            prototype_stack.append(proto)
        elif END.match(line) and interfaces and prototype_stack:
            proto=prototype_stack.pop()
            proto['arguments']=declared_args(proto,statements[proto['index']:idx+1],lines)
            proto['end']=span[1]
        if sm and not interfaces:
            args = split_top((sm[4] or '()')[1:-1])
            proc = {'name':sm[3], 'kind':sm[2].lower(), 'signature':line, 'args':args, 'module':module, 'parent':stack[-1]['name'] if stack else '', 'start':span[0], 'end':len(lines), 'index':idx, 'comments':preceding_comments(lines,span[0],path.suffix.lower()=='.f'), 'source':relative}
            procs.append(proc)
            stack.append(proc)
        elif END.match(line) and stack and not interfaces:
            proc=stack.pop()
            proc['end']=span[1]
            proc['statements']=statements[proc['index']:idx+1]
    for p in procs:
        body=p.pop('statements',statements[p['index']:])
        p['arguments']=declared_args(p,body,lines)
        if p['kind']=='function':
            result=re.search(r'\bresult\s*\(([^)]*)\)',p['signature'],re.I)
            resultname=result[1] if result else p['name']
            resultinfo=declared_args({**p,'args':[resultname]},body,lines)[0]
            typeprefix=re.split(r'\bfunction\b',p['signature'],maxsplit=1,flags=re.I)[0]
            typeprefix=re.sub(r'\b(recursive|pure|impure|elemental|module)\b','',typeprefix,flags=re.I).strip()
            p['return_declaration']=(typeprefix+' from the function signature') if typeprefix and resultinfo['line'] is None else resultinfo['declaration']
        p['description'],p['description_evidence']=brief(p['comments'],p['name'])
        p['calls']=sorted(set(re.findall(r'\bcall\s+([\w%]+)', '\n'.join(x[0] for x in body),re.I)),key=str.lower)
        p['uses']=sorted(set(re.findall(r'^\s*use\s*(?:,\s*intrinsic\s*::\s*)?(\w+)', '\n'.join(x[0] for x in body),re.I|re.M)),key=str.lower)
        p.pop('index',None)
    bindings=[]
    types=[]
    current_type=None
    for line,span in statements:
        td=re.match(r'^type\s*(?:(?:,.*?)?::\s*|\s+)(\w+)\b',line,re.I)
        if td and td[1].lower() not in {'is','default'}:
            current_type={'name':td[1],'line':span[0],'declaration':line,'members':[]}
            types.append(current_type)
        elif re.match(r'^end\s*type\b',line,re.I):
            current_type=None
        elif current_type and DECL.match(line):
            comment=lines[span[0]-1].partition('!')[2].lstrip('> ')
            current_type['members'].append((span[0],line,comment))
        if td or re.match(r'^\s*(generic\b|procedure\b|public\b|private\b|interface\b)',line,re.I):
            bindings.append((span[0],line))
    return {'procedures':procs,'prototypes':prototypes,'statements':statements,'warnings':warnings,'bindings':bindings,'data_types':types,'language':'Fortran'}


def cpp(path,relative,parser):
    data=path.read_bytes()
    tree=parser.parse(data)
    procs=[]
    missed=[]
    def txt(n):
        return data[n.start_byte:n.end_byte].decode('utf-8',errors='replace')
    def argname(n):
        if n is None: return '(unnamed)'
        if n.type in ('identifier','field_identifier'): return txt(n)
        child=n.child_by_field_name('declarator')
        if child: return argname(child)
        for child in n.named_children:
            if child.type in ('identifier','field_identifier','pointer_declarator','reference_declarator','parenthesized_declarator'):
                return argname(child)
        return txt(n)
    def function_declarator(n):
        if n is None: return None
        if n.type=='function_declarator': return n
        for child in n.named_children:
            result=function_declarator(child)
            if result is not None: return result
        return None
    def walk(node,parents):
        if node.type in ('class_specifier','struct_specifier','namespace_definition'):
            n=node.child_by_field_name('name')
            if n:
                parents=parents+[txt(n)]
        if node.type=='function_definition':
            dec=node.child_by_field_name('declarator')
            target=function_declarator(dec)
            if target:
                name=target.child_by_field_name('declarator')
                params=target.child_by_field_name('parameters')
                ret=node.child_by_field_name('type')
                args=[]
                if params:
                    for arg in params.named_children:
                        if 'parameter' not in arg.type:
                            continue
                        ad=arg.child_by_field_name('declarator')
                        if ad is None and txt(arg).strip()=='void':
                            continue
                        default=arg.child_by_field_name('default_value')
                        args.append({'name':argname(ad), 'declaration':txt(arg), 'intent':'C++ value/reference/pointer semantics; see declaration', 'shape':'see declaration', 'optional':default is not None, 'meaning':'Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation.', 'line':arg.start_point.row+1})
                lines=data.decode('utf-8',errors='replace').splitlines()
                comment=[]
                for ln in reversed(lines[max(0,node.start_point.row-45):node.start_point.row]):
                    if ln.strip().startswith(('//','*','/*')):
                        comment.append(re.sub(r'^\s*(?:///?|/\*+|\*+/?)\s?', '',ln).strip())
                    elif not ln.strip() and not comment:
                        continue
                    else:
                        break
                comment.reverse()
                desc,ev=brief(comment,txt(name) if name else 'unnamed')
                body=node.child_by_field_name('body')
                signature=data[node.start_byte:(body.start_byte if body else node.end_byte)].decode('utf-8',errors='replace').strip()
                for a in args:
                    am=re.search(r'(\w+)\s*(?:\[[^]]*\])?\s*$',a['name'])
                    if am:
                        pc=param_comment(comment,am[1])
                        if pc: a['meaning']=pc
                return_prefix=data[node.start_byte:target.start_byte].decode('utf-8',errors='replace').strip()
                procs.append({'name':txt(name) if name else 'unnamed', 'kind':'C++ function/method', 'signature':signature,'args':[a['name'] for a in args],'arguments':args,'module':'::'.join(parents),'parent':'','start':node.start_point.row+1,'end':node.end_point.row+1,'comments':comment,'source':relative,'description':desc,'description_evidence':ev,'uses':[],'calls':[],'return_type':return_prefix if ret else 'constructor/destructor or deduced return'})
            else:
                missed.append(node.start_point.row+1)
        for c in node.named_children:
            walk(c,parents)
    walk(tree.root_node,[])
    # Header-only declarations are captured separately so definitions aren't counted twice.
    declarations=[]
    def decl_walk(n):
        if n.type in ('declaration','field_declaration') and function_declarator(n) is not None:
            declarations.append((n.start_point.row+1,txt(n).strip()))
        for c in n.named_children:
            if c.type!='function_definition':
                decl_walk(c)
    decl_walk(tree.root_node)
    warnings=['Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.'] if tree.root_node.has_error else []
    if missed: warnings.append('Function-definition syntax nodes with unresolved declarators at lines '+','.join(map(str,missed)))
    return {'procedures':procs,'statements':[],'warnings':warnings,'bindings':declarations,'language':'C++'}


def slug(relative):
    return relative.removeprefix('source/').replace('/','--').replace('.','-').lower()+'.md'


def routine_anchor(p):
    return 'routine-'+re.sub(r'[^a-z0-9_-]+','-',p['name'].lower()).strip('-')+'-'+str(p['start'])


def write_file_page(out,relative,parsed,metadata):
    procs=parsed['procedures']
    parts=[f'# `{relative}`', '',f"Language: {parsed['language']}. Build classification: **{metadata['classification']}**.", '', f"SHA-256: `{metadata['sha256']}`.", '', '[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)', '', 'These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.', '']
    if parsed['warnings']:
        parts+=['Extraction notes: '+ '; '.join(parsed['warnings']), '']
    if parsed['bindings']:
        parts+=['## Types, bindings and declarations','','Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.','','| Line | Declaration |','|---|---|']
        parts += [f'| {line} | {inline(decl)} |' for line,decl in parsed['bindings']]
        parts+=['']
    if parsed.get('data_types'):
        parts+=['## Derived types and data members','','Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.','']
        for typ in parsed['data_types']:
            parts += [f"### `{typ['name']}`",'',f"Declaration at line {typ['line']}: {inline(typ['declaration'])}.",'','| Line | Member declaration | Source comment |','|---|---|---|']
            parts += [f'| {ln} | {inline(decl)} | {cell(comment) or "Not documented."} |' for ln,decl,comment in typ['members']]
            parts+=['']
    if parsed.get('prototypes'):
        parts+=['## Fortran interface declarations','','These declare external callable contracts, including C interoperability. They are declarations, not additional implementation definitions.','']
        for proto in parsed['prototypes']:
            parts += [f"### `{proto['name']}` at line {proto['start']}",'','```fortran',proto['signature'],'```','','| Argument | Declaration | Intent |','|---|---|---|']
            parts += [f"| {inline(a['name'])} | {inline(a['declaration'])} | {inline(a['intent'])} |" for a in proto.get('arguments',[])]
            parts+=['']
    if not procs:
        parts+=['No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.','']
    else:
        parts+=['## Procedures','','| Procedure | Scope | Location |','|---|---|---|']
        parts += [f"| [{cell(p['name'])}](#{routine_anchor(p)}) | {inline(p['module'] or 'external')} | {p['start']} |" for p in procs]
        parts+=['']
    for p in procs:
        anchor=routine_anchor(p)
        parts += [f'<a id="{anchor}"></a>',f"## `{p['name']}`",'', f"Source: `{relative}:{p['start']}` through line {p['end']}. Scope: {inline(p['module'] or 'external')}. Kind: {p['kind']}.", '',f"```{'fortran' if parsed['language']=='Fortran' else 'cpp'}",p['signature'],'```','',f"**Purpose ({p['description_evidence']}):** {p['description']}", '']
        if p['parent']:
            parts += [f"Contained in `{p['parent']}`; host-associated state may be used.", '']
        if p['arguments']:
            parts += ['| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |','|---|---|---|---|---|---|']
            for a in p['arguments']:
                parts += [f"| {inline(a['name'])} | {inline(a['declaration'])} | {inline(a['intent'])} | {inline(a['shape'])} | {'optional; see declaration' if a['optional'] else 'required / not marked OPTIONAL'} | {cell(a['meaning'])} |"]
            parts+=['']
        else:
            parts+=['No explicit dummy arguments. Module/host state and file I/O can still be used.','']
        if p['kind']=='function':
            result=re.search(r'\bresult\s*\(([^)]*)\)',p['signature'],re.I)
            parts += [f"Return: `{result[1] if result else p['name']}`. Declaration: {inline(p.get('return_declaration','see signature'))}. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.",'']
        elif 'return_type' in p:
            parts += [f"Return type: {inline(p['return_type'])}.",'']
        if p['uses']:
            parts+=['Direct `USE` dependencies: '+', '.join(inline(x) for x in p['uses'])+'.','']
        if p['calls']:
            parts+=['Direct `CALL` targets: '+', '.join(inline(x) for x in p['calls'])+'. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.','']
    (out/slug(relative)).write_text('\n'.join(parts),encoding='utf-8')


def input_page(root,relative,parsed):
    lines=['# Parser records: `'+relative+'`','','[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)','','This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.','','| Source line | Enclosing CASE branches | READ statement / conversion |','|---|---|---|']
    cases=[]
    for stmt,span in parsed['statements']:
        if re.match(r'^select\s*(case|type)',stmt,re.I):
            cases.append('')
        elif re.match(r'^end\s*select',stmt,re.I):
            if cases: cases.pop()
        elif re.match(r'^case\b|^class\s+is|^type\s+is',stmt,re.I):
            if cases: cases[-1]=stmt
        if re.search(r'\bread\s*\(',stmt,re.I):
            lines.append(f"| {span[0]} | {cell(' → '.join(x for x in cases if x)) or '—'} | {inline(stmt)} |")
    lines+=['','## Dispatch branches','','These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.','','| Source line | Branch |','|---|---|']
    for stmt,span in parsed['statements']:
        if re.match(r'^case\b',stmt,re.I):
            lines.append(f'| {span[0]} | {inline(stmt)} |')
    name=Path(relative).stem.lower()+'-records.md'
    (root/'docs/appendices'/name).write_text('\n'.join(lines),encoding='utf-8')
    return name


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--source',type=Path,required=True)
    args=ap.parse_args()
    source=args.source.resolve()
    root=Path(__file__).resolve().parents[1]
    out=root/'docs/source-api';out.mkdir(parents=True,exist_ok=True)
    parser=Parser(Language(tree_sitter_cpp.language()))
    inventory=[];symbols=[];parse_pages=[]
    semantics={}
    for semantic_file in sorted((root/'tools').glob('*-semantics.json')):
        semantics.update({k.lower():v for k,v in json.loads(semantic_file.read_text(encoding='utf-8-sig')).items()})
    paths=list((source/'source').rglob('*'))
    interface=source/'sheff_modules/first_party/bsam_sheff_interface'
    for part in ('source','fortran_wrappers','include/bsam_sheff_interface'):
        if (interface/part).is_dir(): paths.extend((interface/part).rglob('*'))
    for path in sorted(paths):
        if path.suffix.lower() not in {'.f','.f90','.f95','.cc','.cpp','.h','.hpp','.c'}:
            continue
        relative=path.relative_to(source).as_posix()
        parsed=fortran(path,relative) if path.suffix.lower().startswith('.f') else cpp(path,relative,parser)
        for p in parsed['procedures']:
            semantic=semantics.get((relative+'::'+p['name']).lower(),semantics.get(p['name'].lower(),{}))
            if semantic.get('purpose'):
                p['description']=semantic['purpose']
                p['description_evidence']='curated from implementation'
            argmap={k.lower():v for k,v in semantic.get('arguments',{}).items()}
            for a in p['arguments']:
                if a['name'].lower() in argmap:
                    a['meaning']=argmap[a['name'].lower()]+' (curated from implementation at the stated source location)'
        classification='active solver/library source'
        if relative.startswith('sheff_modules/first_party/bsam_sheff_interface/'):
            classification='BSAM-specific SHEFF interoperability source'
        if '/deprecated/' in relative: classification='legacy: excluded by top-level libbsam CMake glob'
        elif '/unit_tests/' in relative or '/test_' in relative: classification='test/support source'
        elif '/license_generator/' in relative: classification='license administration utility'
        elif '/gnu_specific/' in relative: classification='conditional compiler compatibility source'
        entry={'path':relative,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size,'classification':classification,'language':parsed['language'],'routines':len(parsed['procedures']),'interface_declarations':len(parsed.get('prototypes',[])),'arguments':sum(len(p['arguments']) for p in parsed['procedures']),'unresolved_arguments':sum(a['line'] is None for p in parsed['procedures'] for a in p['arguments']),'warnings':parsed['warnings'],'page':slug(relative)}
        inventory.append(entry)
        symbols.extend(parsed['procedures'])
        write_file_page(out,relative,parsed,entry)
        if path.parent==source/'source/libbsam' and path.stem.lower() in PARSERS:
            parse_pages.append((relative,input_page(root,relative,parsed)))
    index=['# BSAM source API catalogue','','[Documentation home](../../README.md) · [Input API](../reference/input-format.md) · [Evidence and limitations](../appendices/evidence-and-scope.md)','','This catalogue records procedure definitions in the BSAM-owned source tree and the BSAM-specific SHEFF interface, including Fortran routines, C++ methods and header implementations. Generic SHEFF libraries and vendored third-party libraries are dependencies rather than BSAM API and are excluded. Files under `deprecated/` and test directories remain visible with explicit build classifications. A definition in an active source file is not evidence that every branch is reachable from the executable. Fortran preprocessor branches are scanned together; C++ compiler-specific syntax can produce recovery notes.','','Each entry provides its exact signature, declared dummy-argument types, shape, intent, optional status, source-comment purpose when present, and direct Fortran subroutine dependencies. An absent INTENT is reported as absent. Undocumented physical meanings remain unresolved. C++ header prototypes appear separately from definitions.','','| File | Build classification | Definitions | Arguments |','|---|---|---|']
    index += [f"| [{cell(e['path'])}]({e['page']}) | {e['classification']} | {e['routines']} | {e['arguments']} |" for e in inventory]
    (out/'README.md').write_text('\n'.join(index)+'\n',encoding='utf-8')
    symbolindex=['# Alphabetical routine index','','[Source API catalogue](../source-api/README.md)','','Names can recur in modules, types, legacy files and tests. Resolve a routine using its scope and source file.','','| Symbol | Scope | Kind | Source |','|---|---|---|---|']
    for p in sorted(symbols,key=lambda x:(x['name'].lower(),x['source'],x['start'])):
        anchor=routine_anchor(p)
        symbolindex.append(f"| {inline(p['name'])} | {inline(p['module'] or 'external')} | {p['kind']} | [{cell(p['source'])}:{p['start']}](../source-api/{slug(p['source'])}#{anchor}) |")
    (root/'docs/appendices/routine-index.md').write_text('\n'.join(symbolindex)+'\n',encoding='utf-8')
    parserindex=['# Parser record catalogue','','[Input grammar](../reference/input-format.md)','','The following records expose every lexical READ and CASE branch in the selected current input/keyword implementation files. They preserve exact field order when prose meanings are unavailable. These are source audits, not executable input templates.','']
    parserindex += [f'- [{path}]({page})' for path,page in parse_pages]
    (root/'docs/appendices/parser-records.md').write_text('\n'.join(parserindex)+'\n',encoding='utf-8')
    summary={'source_files':len(inventory),'procedure_definitions':len(symbols),'fortran_interface_declarations':sum(e['interface_declarations'] for e in inventory),'argument_occurrences':sum(e['arguments'] for e in inventory),'unresolved_argument_declarations':sum(e['unresolved_arguments'] for e in inventory),'description_evidence':dict(Counter(p['description_evidence'] for p in symbols)),'classifications':dict(Counter(e['classification'] for e in inventory)),'parser_audit_files':len(parse_pages),'files_with_extraction_notes':sum(bool(e['warnings']) for e in inventory)}
    (root/'docs/appendices/source-inventory.json').write_text(json.dumps({'summary':summary,'files':inventory},indent=2)+'\n',encoding='utf-8')
    (root/'docs/appendices/symbols.json').write_text(json.dumps(symbols,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    main()
