# `source/libbsam/deprecated/spl_in5n.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `cd6211d6c5022feb355d3a3517766f70172a3b24c3439b1016d368f6efd499d6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_IN5n](#routine-spl_in5n-70) | `spl_in5_m` | 70 |

<a id="routine-spl_in5n-70"></a>
## `SPL_IN5n`

Source: `source/libbsam/deprecated/spl_in5n.f:70` through line 362. Scope: `spl_in5_m`. Kind: subroutine.

```fortran
SUBROUTINE SPL_IN5n(spline_id,     NTtotal,ninterval, NP,XLS,ADJ,SVAL,SDER,HWE,XPO,     node_flag)
```

**Purpose (source comment):** Gauss integration

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NTtotal` | `INTEGER :: NTtotal` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | = @bv{NT}*@bv{subintervals}, # of quadrature points per interval |
| `ninterval` | `INTEGER :: ninterval` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of discretization intervals |
| `NP` | `INTEGER :: np` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | = @bv{NT}*@bp{ninterval}*@bv{subintervals}, total # of quadrature points |
| `XLS` | `INTEGER, DIMENSION(:), POINTER :: XLS` | `not declared` | `(:)` | required / not marked OPTIONAL | Let p=1:@bp{NP} index the points in @bp{XPO}. Then @bp{XLS}(p) holds the starting index for the information pertaining to this point in the next three arrays, with @bp{XLS}(@bp{NP}+1) storing the index to the next blank space in these arrays (like a RRCU row pointer), and @bp{XLS}(2+@bp{NP} + p) holds the index of the interval containing this point. |
| `ADJ` | `INTEGER, DIMENSION(:), POINTER :: ADJ` | `not declared` | `(:)` | required / not marked OPTIONAL | Array which holds the (global) shape function indices for the values being computed (i.e., @bp{SVAL}(i) = value of shape function @bp{ADJ}(i) computed at the point indicated by @bp{XLS}). |
| `SVAL` | `REAL(8), DIMENSION(:), POINTER :: SVAL` | `not declared` | `(:)` | required / not marked OPTIONAL | Array which holds the values of shape functions evaluated at the given points (v11,v12,...,v1m,v21,v22,...,v2m,..,vn1,vn2,...,vnm) where n=@bp{NP} and m is the number of shape functions per interval. |
| `SDER` | `REAL(8), DIMENSION(:), POINTER :: SDER` | `not declared` | `(:)` | required / not marked OPTIONAL | Array which holds the values of the derivative of the shape functions evaluated at the given points, same order as @bp{SVAL}. |
| `HWE` | `REAL(8), DIMENSION(:), POINTER :: HWE` | `not declared` | `(:)` | required / not marked OPTIONAL | Stores quadrature weights over each interval: (W11, ..., W1n, W21, ..., W2n, ..., Wm1, ..., Wmn), where n is @bp{NP} and m is @bv{ninterval}*@bv{subintervals}. |
| `XPO` | `REAL(8), DIMENSION(:), POINTER :: XPO` | `not declared` | `(:)` | required / not marked OPTIONAL | Stores quadrature points over each interval: (P11, ..., P1n, P21, ..., Pmn) |
| `node_flag` | `INTEGER,  OPTIONAL :: node_flag` | `not declared` | `scalar / see type` | optional; see declaration | (optional) @laf{Defines number of subintervals (between 1:32)\, or send -1 if no subintervals\, and 0 for nodal integration?} |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spl_values_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `DISCRET`, `SPL_IDE`, `SPL_VALUES`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
