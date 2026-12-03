# Maintaining the reference

Use active BSAM parser/execution code to establish accepted syntax and behavior. Use manuals to explain engineering terminology and published research for physical background. Label an inference and record conflicts rather than silently replacing the implementation with a manual's intended behavior.

For each edited input entry, preserve the exact record order, dimensional meaning, defaults, identifier relationships, termination rule and implementation limits. A runnable example must state which source/executable it was checked against and what output was observed. Do not label a syntax-only snippet as a completed solver test.

## Validate Markdown and coverage

From the repository root:

```powershell
python tools/validate_docs.py
```

The validator uses the Python standard library. It checks local Markdown file/anchor links, routine catalogue coverage and signature/argument consistency. It does not compile or run BSAM and does not make an engineering correctness claim.

## Regenerate source catalogues

The source tree is deliberately external to this repository. The documentation tools were run with Python 3.10.11 and the pinned packages in `tools/requirements.txt`. With the matching source available at `../bsam20`:

```powershell
python -m pip install -r tools/requirements.txt
python tools/build_source_reference.py --source ../bsam20
python tools/audit_fortran_signatures.py --source ../bsam20
python tools/validate_docs.py
```

The builder reads BSAM-owned files under `source/` and writes the per-file catalogue, routine index, parser READ/CASE audits and JSON provenance. `tools/*-semantics.json` contains curated purpose/argument explanations used by the generator. Compare their claims with the current source when updating versions. The handwritten chapters are not overwritten by regeneration.

The extractor reads Fortran logical records, preserving continuation and source spans. It includes conditional preprocessor branches without choosing a compiler configuration. C++ definitions use a syntax tree; compiler-specific macros can require error recovery. Neither extraction method proves runtime reachability, an ABI contract or that every external dependency definition is represented. See [evidence and scope](docs/appendices/evidence-and-scope.md).

The independent Fortran audit uses fparser's statement grammar to compare procedure names and locations against the builder's separate definition scanner. Its result is stored in `docs/appendices/signature-audit.json`.
