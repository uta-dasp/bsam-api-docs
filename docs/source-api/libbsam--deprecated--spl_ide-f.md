# `source/libbsam/deprecated/spl_ide.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `d5fb0f9f8107759547bef7e2d5ffa3c0c72812f673a6759f7e7b3f3520dc351f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_IDE](#routine-spl_ide-32) | `spl_ide_m` | 32 |

<a id="routine-spl_ide-32"></a>
## `SPL_IDE`

Source: `source/libbsam/deprecated/spl_ide.f:32` through line 76. Scope: `spl_ide_m`. Kind: subroutine.

```fortran
SUBROUTINE SPL_IDE(spline_id,     order, nbsp, ninterval, nfunction, nfbeg)
```

**Purpose (source comment):** Identify spline function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Current SPLINE ID |
| `order` | `INTEGER, INTENT(OUT) :: order` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Order of the spline: e.g., 3 for cubic B-spline/p-element |
| `nbsp` | `INTEGER, INTENT(OUT) :: nbsp` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Toggle 1 for B-spline, 0 for p-element (or constant) |
| `ninterval` | `INTEGER, INTENT(OUT) :: ninterval` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of intervals, determined by the DISCRET ID (1 for constant) |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of functions: \n = 1, for constant spline \n = ninterval + order, for B-spline \n |
| `nfbeg` | `INTEGER, DIMENSION(:), POINTER :: nfbeg` | `not declared` | `(:)` | required / not marked OPTIONAL | First function in interval # i: \n = (1, 2,..., ninterval), for B-spline \n = (1, 1+order, 1+2*order,..., 1+(ninterval-1)*order), for p-element |

Direct `USE` dependencies: `allocmem_m`, `discret_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
