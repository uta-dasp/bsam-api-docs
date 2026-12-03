# Documentation validation and coverage

Snapshot: **2026-12-03**. This report distinguishes structural coverage, source interpretation and one completed numerical example. It does not assert numerical validation of every BSAM feature.

## Coverage

| Item | Result |
|---|---:|
| Catalogued BSAM/source-interface files | 318 |
| Procedure definitions with signatures, purpose text and argument tables | 1607 |
| Fortran implementation definitions | 1,138 |
| C++ implementation/defaulted/deleted definitions | 469 |
| Additional Fortran interface declarations | 29 |
| Dummy-argument occurrences in implementation definitions | 5328 |
| Parser READ/CASE audit files | 22 |
| Input/mesh files scanned across bounded relevant roots | 1,445 |
| Distinct input/mesh byte contents | 86 |
| Locally extracted manual documents | 3 |

Every implementation definition has a purpose entry: 766 are curated from implementation, 818 follow source comments, and 23 are explicitly name-based interpretations. Source comments can be stale; the prose chapters and known-differences appendix explain reviewed conflicts.

## Explicit limits

There are **113 argument occurrences without an explicitly resolved type declaration**, largely in historical or implicitly typed code. The tables retain known shape, implicit-typing rules or alternate-interface context instead of supplying a made-up type. There are **1957 argument occurrences without an independently documented semantic meaning**: their formal declaration, order, intent and scope remain present, but a physical interpretation is explicitly left unspecified. Important user-facing field meanings and reviewed public-interface array packing are explained in the authored chapters and curated annotations. These counts are argument occurrences across all build/legacy/test variants, not counts of unique user input fields.

C++ parsing reports compiler/preprocessor-specific syntax recovery in **14 files**. The extractor records those notes and covers every function-definition syntax node it recognizes; compiler recovery is not a guarantee of complete C++ language analysis. A definition in a source file is not a proof of runtime reachability or support in every executable build.

## Checks performed

- Relative Markdown file and anchor links checked by the repository validator.
- Every catalogued source file compared by SHA-256 with the inspected local source.
- Routine counts and signatures reconciled with their argument records and source pages.
- A separate Fortran statement-grammar audit matched all **1,138** implementation definitions by source path, location and name, with **zero missing or extra entries**.
- Independent source review sampled the solver, boundary, mesh, strings, numerical utilities, system routines, materials, moisture, cracks, statistical and interoperability files. It corrected reference-return C++ extraction, C++ `(void)` parameter handling and explicitly typed Fortran function return types.
- The original elastic cube completed **ten steps** with the recorded BSAM 2.4 executable; **11 numerical/completion checks passed**. Axial reaction/stress, displacement/strain and transverse strains matched the analytical solution.
- Existing solver source and engineering input models were not modified. The documentation is a separate Git repository, shared through a private GitHub repository; hosting/sharing configuration is separate from solver validation.

The machine-readable check results are in [documentation-validation.json](documentation-validation.json), [signature-audit.json](signature-audit.json), [source-inventory.json](source-inventory.json) and [example-validation.md](example-validation.md). Source identities and manual scope are detailed in [evidence and scope](evidence-and-scope.md). Reproduction commands are in [CONTRIBUTING.md](../../CONTRIBUTING.md).
