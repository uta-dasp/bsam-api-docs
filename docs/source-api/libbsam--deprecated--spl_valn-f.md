# `source/libbsam/deprecated/spl_valn.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `df12569ed8dfb47afa39f603a586add7b8aef31841268d25670dd6446cf4e670`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_VALn](#routine-spl_valn-57) | `spl_valn_m` | 57 |

<a id="routine-spl_valn-57"></a>
## `SPL_VALn`

Source: `source/libbsam/deprecated/spl_valn.f:57` through line 205. Scope: `spl_valn_m`. Kind: subroutine.

```fortran
SUBROUTINE SPL_VALn(spline_id,NPO,XPO,                    n_tot, XLS,ADJ,SVAL,SDER)
```

**Purpose (curated from implementation):** Evaluate historical spline basis values and derivatives at input points, allocate compressed point-to-function index/value arrays, and record interval information. Calls SPL_IDE and discretization helpers; excluded from the active library source glob.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Spline definition index. (curated from implementation at the stated source location) |
| `NPO` | `INTEGER, INTENT(IN) :: npo` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of evaluation points. (curated from implementation at the stated source location) |
| `XPO` | `REAL(8), INTENT(IN) :: XPO(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Point-coordinate array; legacy declaration exposes its first entry and caller supplies the full point data. (curated from implementation at the stated source location) |
| `n_tot` | `INTEGER :: n_tot` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Total basis-function count returned by SPL_IDE. (curated from implementation at the stated source location) |
| `XLS` | `INTEGER, DIMENSION(:), POINTER :: xls` | `not declared` | `(:)` | required / not marked OPTIONAL | Point record offsets and interval metadata, allocated here. (curated from implementation at the stated source location) |
| `ADJ` | `INTEGER, DIMENSION(:), POINTER :: adj` | `not declared` | `(:)` | required / not marked OPTIONAL | Basis-function indices aligned with SVAL/SDER entries, allocated here. (curated from implementation at the stated source location) |
| `SVAL` | `REAL(8), DIMENSION(:), POINTER :: sval` | `not declared` | `(:)` | required / not marked OPTIONAL | Basis function values, allocated here. (curated from implementation at the stated source location) |
| `SDER` | `REAL(8), DIMENSION(:), POINTER :: sder` | `not declared` | `(:)` | required / not marked OPTIONAL | Corresponding basis derivatives, allocated here. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `DISCRET`, `QUAT`, `QUAT_Z`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
