# Evidence, coverage and scope

[Documentation home](../../README.md) · [Source inventory](source-inventory.json) · [Evidence manifest](evidence-manifest.json) · [Input corpus](input-corpus.md)

## What this reference documents

The primary API is BSAM's executable plus its input/output file contract. The handwritten reference explains all discovered active top-level blocks, the geometry commands, material/constitutive/failure selectors, boundary/loading/convergence controls, named and numbered functions, stochastic properties, moisture coupling, and output requests. The implementation catalogue separately records BSAM-owned Fortran/C++ procedures and the BSAM-specific SHEFF interoperability layer.

The catalogue includes each discovered implementation definition's signature and explicit dummy-argument declaration, shape, INTENT and optional attribute where supplied, source location, and source/curated purpose. It also includes Fortran interface declarations, C++ header prototypes, derived-type fields and generic/type-bound declarations. The alphabetical index preserves duplicate names in their individual scopes. Historical and test code is classified separately from active library source.

This is comprehensive coverage of the inspected interface surface, not a claim that every internal symbol has a proven physical interpretation. Undocumented meanings remain marked, some helper descriptions are explicitly inferred from their names, and extraction notes identify compiler-specific syntax recovery. The documentation does not invent defaults, numerical results, compatible model combinations or an external API that the source does not implement. The generated [documentation validation report](documentation-validation.md) gives the actual final coverage totals, including remaining unresolved semantics.

## Source identity

The local source is the `bsam20` checkout, whose CMake version is **2.4**. Its base commit is:

```text
9954027f1c325c63d58aeb836e8fec41a4b363af
```

At inspection, top-level solver source files had no tracked modifications against that commit. Four first-party SHEFF submodules were modified: `bsam_sheff_interface`, `mesh`, `simple_math`, and `utility`. Consequently, a commit hash alone does not fully identify the local linked behavior. Every catalogued source file has its actual SHA-256 and byte count in [source-inventory.json](source-inventory.json); that inventory includes the inspected BSAM-specific interface files. Generic SHEFF internals are dependency scope rather than a copied API catalogue.

Source citations such as `bsam20/source/libbsam/mat_ini.f90:133` identify a local upstream path and line. They are intentionally rendered as provenance text, not broken links outside this documentation repository. The generated source pages reproduce signatures/declarations and identity information, not full implementations.

## Local manuals

| Source | Identity and use |
|---|---|
| *BSAM 2020 User Manual v004 1.docx* | SHA-256 `f5577a85e707dc2cae033e99300a5f329b12287b52f58dc71575cdcc95f1882a`; 3,674 OOXML paragraphs extracted locally. Used for concepts, older input organization and parameter explanations. |
| *BSAM2020_Edit_026 1.docx* | SHA-256 `93acb384beb3df28e051b7593ffae4b99437fff137945167a7880afab4739e51`; 1,414 OOXML paragraphs extracted locally. Used for newer cluster/BOUNDARY conventions and engineering terminology. |
| *Introduction to VTMS v3.0.pdf* | SHA-256 `2f1b0eaceee75e00775c41879cb65d5fa467cfa68d5ef6783d1eca8c59bc1996`; 372 pages extracted locally. Supplies textile modeling and BSAM export context. Its exporter syntax is not assumed to override the BSAM 2.4 parser. |

The original manuals and their full text extractions are not bundled. Available project decks are evidence of real input practice, not automatically valid current templates. [Input corpus](input-corpus.md) records the actual scan scope rather than claiming access to every disk, network location or cloud document on the computer.

The [auxiliary input scan](auxiliary-input-corpus.md) also inspected generated and historical solver fixtures in the relevant local task/work directories. Combined with the primary engineering corpus, this covers 1,445 input/mesh files and 86 distinct byte contents. Repeated generated copies are counted explicitly and do not multiply independent engineering evidence. They add current UFUNCTIONS examples absent from the primary corpus.

Existing local BSAM syntax audit records were useful discovery aids. Their claims were checked against the actual source. Their agent-side APIs, capability schemas, service endpoints and orchestration code are not part of this solver documentation.

## Literature and evidence precedence

1. Actual parser and execution code establish what the inspected build can read and which branches execute.
2. Controlled examples establish the observed behavior of a specifically identified executable on specifically identified inputs.
3. Manuals explain author terminology and intended use, with revision-sensitive differences recorded.
4. Primary research explains the physical method; it does not establish software argument order or a feature's runtime availability.
5. Engineering interpretation and name-based interpretation are labeled where direct evidence is absent.

See [physics and literature](../guides/physics-and-literature.md) for linked papers and institutional technical reports. No paper's full text is reproduced. [Known differences](known-differences.md) records concrete conflicts rather than blending incompatible versions.

## Coverage numbers and reproducibility

The authoritative generated totals are in the `summary` object of [source-inventory.json](source-inventory.json). It records source file count, procedure definitions, Fortran interface declarations, argument occurrences, declarations the extractor could not explicitly resolve, purpose-evidence classes, build classifications, and files with extraction notes.

There are parser READ/CASE audits for 22 current parser and keyword implementation files. These retain exact read order and lexical branch context even for a rarely used or insufficiently explained field. They include inactive legacy branches, so the prose's runtime-gate explanation remains essential. Branch presence is not a promise of support.

The catalogue uses fparser's logical-line reader for Fortran continuation/span handling and tree-sitter's C++ parser for definitions. It is not a compiler/type checker. Conditional branches are inventoried together rather than compiled with a single macro configuration. It does not attempt a complete expression-level call graph; the call lists contain explicit Fortran CALL targets and direct USE dependencies only.

An [independent Fortran grammar audit](signature-audit.json) compares the catalogue's definition scanner with fparser's separate Subroutine/Function/Program statement parsers. It found matching names and source locations for all 1,138 Fortran definitions in this snapshot, with no missing or extra entries. C++ syntax-recovery notes remain a limitation of the C++ catalogue rather than being covered by that Fortran check.

Run:

```powershell
python tools/validate_docs.py
python tools/validate_docs.py --source ../bsam20
```

The second command also verifies source file hashes. These checks establish link integrity, signature/argument consistency, inventory coverage and unchanged source evidence. They do not validate every numerical method or material model. A regeneration procedure is given in [CONTRIBUTING.md](../../CONTRIBUTING.md).

## Runtime validation and boundaries

The synthetic example's actual run status and executable identity are recorded in [example-validation.md](example-validation.md). Larger local models and every possible selector combination have not been rerun for this documentation. Snippets in individual reference chapters explain syntax; they are not automatically complete solver inputs.

No original solver source or existing model was changed as part of this documentation task. The documentation is a separate local repository. Generic Intel MKL/MPI, SHEFF, PETSc and vendored library interfaces require their own documentation and matching installed versions. The unrelated Fortran/C/Python addition demonstration under `D:/Partha/Zhenjia` was inspected and excluded because it calls a Python `add_numbers` function rather than providing a BSAM solver API.
