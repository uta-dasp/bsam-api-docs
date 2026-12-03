# BSAM API documentation

Reference documentation for **BSAM 2.4 / BSAM2020**, the structural analysis solver. This repository documents the solver's input language, physical parameters, executable interface, output files and Fortran/C++ implementation interfaces.

Read and share the documentation in the [private GitHub repository](https://github.com/uta-dasp/bsam-api-docs). Access requires signing into GitHub with an account invited to the repository.

Prepared 3 December 2026 from the locally available source, manuals and model decks. The source base commit is `9954027f1c325c63d58aeb836e8fec41a4b363af`; file hashes identify the actual inspected contents. This is an independently assembled reference, not an official release manual. Implementation behavior takes precedence over older examples and manual text.

Coverage: **318 source files, 1,607 procedure definitions, 29 Fortran interface declarations and 5,328 argument entries**. The engineering and auxiliary input scans cover **1,445 files representing 86 distinct byte contents**. The [validation report](docs/appendices/documentation-validation.md) distinguishes documented behavior, inferred meanings and remaining unknowns.

## Start here

- [Run and build BSAM](docs/guides/running-and-building.md): executable arguments, dependencies, serial/MPI operation and source builds.
- [Input language and block order](docs/reference/input-format.md): required blocks, case handling, terminators, names and units.
- [Worked examples](docs/guides/worked-examples.md): small models, example provenance and verification status.
- [Physics and literature](docs/guides/physics-and-literature.md): modeling assumptions, damage mechanics and primary references.
- [Library architecture and APIs](docs/guides/library-api.md): principal types, routines, state and execution flow.

## Input and output reference

| Topic | Contents |
|---|---|
| [Geometry and clusters](docs/reference/geometry-and-clusters.md) | Meshes, element types, nodes, sets, selections, sections and orientations |
| [Inclusions and approximation](docs/reference/inclusions-and-approximation.md) | Includes, transformations, mesh exclusions and local crack controls |
| [Connections](docs/reference/connections.md) | Cluster interfaces, penalties and nodal/surface coupling |
| [Solver and boundary controls](docs/reference/solver-controls.md) | Linear solvers, load cases, constraints, loading, convergence and restart |
| [Materials and constitutive models](docs/reference/materials.md) | Numeric and keyword material definitions, every material selector, arguments and units |
| [Failure and cracks](docs/reference/failure-and-cracks.md) | Failure criteria, damage, crack-growth selectors and limitations |
| [Functions, tables and distributions](docs/reference/functions-and-tables.md) | USER, UFUNCTIONS, TABLES and STATISTICAL parameters |
| [Moisture coupling](docs/reference/moisture.md) | MDSIM setup, steps, file contracts and coupled execution |
| [Outputs](docs/reference/outputs.md) | Results, history, visualization and restart files |

## Complete catalogues and provenance

- [Source API catalogue](docs/source-api/README.md): a page for every BSAM-owned source file, with procedure signatures and argument tables.
- [Alphabetical routine index](docs/appendices/routine-index.md): locate a function across current, legacy and test code.
- [Parser record catalogue](docs/appendices/parser-records.md): exact READ order and CASE branches for the current parser implementations.
- [Input corpus](docs/appendices/input-corpus.md): inspected local example/project model families and observed syntax.
- [Auxiliary input corpus](docs/appendices/auxiliary-input-corpus.md): additional generated/historical fixtures, duplicates and named-function evidence.
- [Evidence, coverage and limits](docs/appendices/evidence-and-scope.md): source identity, manual revisions, uncertain semantics and reproduction instructions.
- [Known source/manual differences](docs/appendices/known-differences.md): version-sensitive or parsed-but-inactive features.
- [Machine-readable source inventory](docs/appendices/source-inventory.json) and [routine records](docs/appendices/symbols.json).

The prose chapters explain the main user interface. The catalogues preserve signatures, declared argument types, dimensions, optional flags and direct subroutine calls for implementation work. Missing physical meanings are identified explicitly; source presence alone does not establish runtime support. Bundled dependency APIs such as SHEFF, MKL and third-party C++ libraries are outside the BSAM-owned function catalogue.

## Use this repository on GitHub

All navigation uses relative Markdown links and works in GitHub without a documentation generator. The repository is private; invite colleagues through **Settings > Collaborators > Add people**, then share the repository link. GitHub Pages is not enabled: privately hosted Pages requires an eligible Enterprise Cloud organization, while a private repository alone does not make a Pages website private. See [GitHub's access-control requirements](https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/about-privately-published-github-pages-sites).

No executable, solver source, original manual or full project model is required to read it. [CONTRIBUTING.md](CONTRIBUTING.md) explains validation and regeneration. [NOTICE.md](NOTICE.md) records source attribution and redistribution boundaries.
