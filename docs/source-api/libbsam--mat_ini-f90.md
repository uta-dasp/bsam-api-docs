# `source/libbsam/mat_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `a75244e861ff0f07544aa84c220949ea2b9bfc07579954de1e3600edb5813759`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MAT_INI](#routine-mat_ini-62) | `external` | 62 |

<a id="routine-mat_ini-62"></a>
## `MAT_INI`

Source: `source/libbsam/mat_ini.f90:62` through line 2042. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MAT_INI(input_id)
```

**Purpose (curated from implementation):** Read MATERIALS entries, associate legacy IDs with numeric or polymorphic material data, and initialize bulk/interface/plastic arrays. Named tables/distributions/functions must already exist.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Index of the input/I/O configuration controlling collection lookup and input unit. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `class_string`, `fe_types`, `fe_utilities`, `file_io_m`, `input_m`, `material_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocDouble3D`, `AllocMem1D`, `AllocMem2D`, `DeAllocMem1d`, `DeAllocMem1D`, `DeAllocMem2D`, `FIND_VALUE`, `imat_block%append`, `imats`, `INP_BLOCK`, `ipmat_block%append`, `ipmats`, `LGAMA`, `mat_block%append`, `mats`, `parse_delim`, `pause`, `PAUSE`, `readfileclean`, `str2num`, `SYSTEM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
