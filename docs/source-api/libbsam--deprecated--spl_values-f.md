# `source/libbsam/deprecated/spl_values.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `f3e7e88fea256a11f298f9352b94a196f841e44d4b80e54f2ed86e89d495993f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_VALUES](#routine-spl_values-41) | `spl_values_m` | 41 |

<a id="routine-spl_values-41"></a>
## `SPL_VALUES`

Source: `source/libbsam/deprecated/spl_values.f:41` through line 90. Scope: `spl_values_m`. Kind: subroutine.

```fortran
SUBROUTINE SPL_VALUES(spline_id,NPO,XPO,                      n_tot, XLS,ADJ,SVAL,SDER)
```

**Purpose (source comment):** Calculate values of spline functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NPO` | `INTEGER, INTENT(IN) :: npo` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of points to compute |
| `XPO` | `REAL(8), INTENT(IN) :: XPO(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Array of points at which to compute the shape function values (of size @bp{NPO}) |
| `n_tot` | `INTEGER :: n_tot` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of total functions for the given spline |
| `XLS` | `INTEGER, DIMENSION(:), POINTER :: xls` | `not declared` | `(:)` | required / not marked OPTIONAL | Let p=1:@bp{NPO} index the points in @bp{XPO}. Then @bp{XLS}(p) holds the starting index for the information pertaining to this point in the next three arrays, with @bp{XLS}(@bp{NPO}+1) storing the index to the next blank space in these arrays (like a RRCU row pointer), and @bp{XLS}(2+@bp{NPO} + p) holds the index of the interval containing this point. |
| `ADJ` | `INTEGER, DIMENSION(:), POINTER :: adj` | `not declared` | `(:)` | required / not marked OPTIONAL | Array which holds the (global) shape function indices for the values being computed (i.e., @bp{SVAL}(i) = value of shape function @bp{ADJ}(i) computed at the point indicated by @bp{XLS}). |
| `SVAL` | `REAL(8), DIMENSION(:), POINTER :: sval` | `not declared` | `(:)` | required / not marked OPTIONAL | Array which holds the values of shape functions evaluated at the given points (v11,v12,...,v1m,v21,v22,...,v2m,..,vn1,vn2,...,vnm) where n=@bp{NPO} and m is the number of shape functions per interval. |
| `SDER` | `REAL(8), DIMENSION(:), POINTER :: sder` | `not declared` | `(:)` | required / not marked OPTIONAL | Array which holds the values of the derivative of the shape functions evaluated at the given points, same order as @bp{SVAL}. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spl_valn_m`, `spline_m`.

Direct `CALL` targets: `SPL_VALn`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
