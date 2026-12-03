# Input language and execution order

[Documentation home](../../README.md) · [Parser record catalogue](../appendices/parser-records.md)

BSAM exposes a file-based analysis interface. An input deck defines meshes, material assignments, boundary-value problems, loading, damage controls and requested outputs. Its syntax combines top-level blocks, positional numeric records, keyword commands and named-data blocks. It is not a single uniformly case-insensitive grammar.

## Required top-level blocks

The current driver in `bsam20/source/bsam/mainf1.f90:55` calls the following initializers. Each initializer searches for its own top-level block, usually by rewinding the deck. The table records the implemented startup sequence rather than requiring that physical file order.

| Startup order | Header | Required by current initializer? | Initializer | Reference |
|---|---|---|---|---|
| 1 | `INPUT` | Use an explicit type 3 block | `INP_INI` | This page |
| 2 | `SOLVER` | Yes | `SOLVE_INI` | [Solver controls](solver-controls.md) |
| 3 | `UFUNCTIONS` | No | `UFUNCTION_INI` | [Functions and tables](functions-and-tables.md) |
| 4 | `MOISTURE` | No | `MOI_INI` | [Moisture](moisture.md) |
| 5 | `CLUSTERS` | Yes | `IAP_INI` | [Geometry](geometry-and-clusters.md) |
| 6 | `BOUNDARY` | Yes | `IBN_INI` | [Boundary controls](solver-controls.md) |
| 7 | `CONSTITUTIVE` | Yes | `CON_INI` | [Materials](materials.md) |
| 8 | `TABLES` | No | `TABLE_INI` | [Functions and tables](functions-and-tables.md) |
| 9 | `STATISTICAL` | No | `STAT_DIST_INI` | [Functions and tables](functions-and-tables.md) |
| 10 | `MATERIALS` | Yes | `MAT_INI` | [Materials](materials.md) |
| 11 | `FAILURE` | Yes | `FAI_INI` | [Failure](failure-and-cracks.md) |
| 12 | `USER` | No | `USF_INI` | [Functions and tables](functions-and-tables.md) |
| 13 | `CRACK` | No | `CRK_INI` | [Cracks](failure-and-cracks.md) |

Required means `INP_BLOCK(0, ...)` is called; optional means `INP_BLOCK(1, ...)` can return `rfl=-1`. Required blocks can still use neutral/no-damage entries where their own parser permits them. Do not simply omit FAILURE or CONSTITUTIVE because an analysis is linear elastic.

Source: `inp_block.f90:12`, `inp_ini.f90:23`, `solve_ini.f90:285`, `iap_ini.f90:119`, `ibn_ini.f90:111`, `con_ini.f90:50`, `mat_ini.f90:133`, `fai_ini.f90:43` and the optional-block initializers listed above.

## INPUT block

Use:

```text
INPUT
3
END INPUT
```

`INP_INI` scans the first list-directed character field of each record for exact `INPUT`. It reads an integer format selector, then a terminator whose first three characters are `END`. It requires `inpt(1)%type == 3` for the current input route and internally changes that first entry to type 1, the block-search mode.

| Selector | Actual code behavior |
|---|---|
| 0 | Rejected when explicitly provided in an INPUT block. If no INPUT header exists, an old sequential-mode fallback sets type 0 and returns; this is not a validated current-format workflow. |
| 1 | Recognized as old non-sequential input, then rejected by the final requirement for type 3. Older Doxygen examples showing `INPUT / 1 / END` are stale. |
| 2 | Reads `filename`, then integer `unitnum, closing`; these configure alternate output I/O. The filename is prefixed by `out_dir`. The first entry must still be type 3. This is not a mesh include mechanism. |
| 3 | Required current-format first entry. The parser stores it as block mode after validation. |
| Other | Stops with an unsupported-type error. |

The fixed maximum number of INPUT entries is `input_m::inpt_max`; consult the [module source page](../source-api/libbsam--input_m-f90.md). Type-2 output-unit lifecycle uses `INP_BEGIN(input_id)` and `INP_END(input_id)`; `closing=1` closes the alternate unit. Some variable names describe historical input I/O even where the behavior is output routing.

## Headers, keyword case and terminators

`INP_BLOCK` reads a 20-character first field and compares `trim(fl_full) == trim(Block)`. Its previous uppercase conversion is commented out. Consequently, top-level lookup requires the exact uppercase header: `MATERIALS`, not `materials`, `MATERIAL`, or a keyword resembling it. Text after the first field is not part of the lookup comparison.

Within a block, behavior depends on the reader:

- Many FE/BOUNDARY commands pass through `readfileclean`, which normalizes text and tokenizes it. The corresponding command parsers often compare only a prefix such as `*NODE` or `*boun`.
- Named-data readers first collect entire raw lines until a particular terminator; normalization happens afterward. A terminator can therefore remain case-sensitive even when the data becomes lowercase.
- Positional numeric readers use Fortran list-directed `READ`. Record layout, item count, and whether the next line is a keyword all matter.
- `INP_STAR(Block,rfl)` reads a 72-character record, left-adjusts it, finds the exact substring `Block`, and backspaces. It does not advance past an option or independently validate its arguments.

Use the full terminators stated on each reference page. In particular, the named SOLVER parser expects `END SOLVER`; UFUNCTIONS uses `END UFUNCTIONS` and exact lowercase `*end` for individual functions. A bare `END` copied from an old comment example is not interchangeable with these forms.

Leading spaces, comment handling, maximum line lengths and empty-line handling vary by reader. Do not infer a universal comment convention from a single example. Use `**` mesh comments where the FE command reader supports them and keep numeric data free of explanatory trailing fields unless that reader explicitly permits them. The [parser records](../appendices/parser-records.md) identify the exact consuming statement.

## Positional records and indices

A table row described as `a, b, c` means those fields occur in that order in the consuming READ, not that their order can be exchanged. Commas and whitespace work where list-directed input is used; name/value text is parsed by different string routines. An optional star command does not imply its associated numeric record is optional once the command is present.

Fortran arrays and most material/constitutive/failure/cluster references are 1-based. An external mesh node label can differ from the internal storage index; the FE reader maintains mappings. Do not substitute a set name for an integer identifier unless the exact command documents name lookup. Some class names and keyword values are normalized to lowercase; preserve the spelling consistently across definitions and references.

The end of a top-level block and the end of one entry inside it are different concepts. Entry delimiters such as `*end`, positive/zero sentinels, and a transition to the next `*type` are local parser rules. Check the specific chapter rather than appending END indiscriminately.

## Units and tensor conventions

BSAM does not impose a universal SI or US-customary unit system. Choose consistent base force and length units and convert every dimensional input together. The following are dimensional identities, not an assertion that every material selector consumes all these quantities.

| Quantity | Consistent dimension | Example if force = N, length = mm |
|---|---|---|
| Coordinates, displacement, crack size | Length | mm |
| Applied force | Force | N |
| Modulus, stress, strength | Force / length² | N/mm² = MPa |
| Fracture energy per area | Force / length | N/mm |
| Interface penalty stiffness, traction per opening | Force / length³ | N/mm³ |
| Thermal expansion coefficient | 1 / temperature increment | 1/K |
| Poisson ratio, damage fraction, strain | Dimensionless | — |
| Density | Consistent mass / length³ | Must agree with any time/inertia convention used |

Temperature offsets and material cure/test temperature conventions require additional care: some material classes initialize temperatures to `-460` as a sentinel, while thermal strains depend on differences. Do not reinterpret that sentinel as an SI default. Moisture percentage versus fraction must match the material model and converter contract.

Local material axes 1, 2 and 3 typically denote fiber, transverse and thickness directions. Six-component tensor/vector ordering is routine-specific: documented material properties often use `(13,23,12)` shear order, while stress routines and external interfaces may use a different order. Use the called routine's declared mapping; a generic Voigt convention is insufficient evidence.

## Cross-block dependencies

Mesh clusters associate elements/sections with constitutive definitions. Constitutive definitions select material and failure objects. Boundary problems select participating clusters, constraints, loads and connection laws. Functions/tables/distributions are constructed before material initialization in the driver so material property objects can resolve them.

This initialization dependency is the useful reason for a conventional file organization: keep the top-level blocks clearly separated, define related named data consistently, and verify every identifier before solving. File order alone does not repair an invalid material/constitutive reference.

## Error and validation model

Many parser errors call a pause helper and `STOP`; a successful process launch or even an exit code of zero does not establish a completed analysis. Verify the listing, completed load steps, convergence and requested result files. A parsed option may have no runtime dispatch, and a source file may be excluded from the build. [Known differences](../appendices/known-differences.md) records concrete examples.

The documentation marks examples as syntax snippets, source/corpus-backed complete decks, or runtime-verified examples. Read that status before treating an example as a solver regression test.
