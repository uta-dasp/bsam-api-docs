# `source/libbsam/deprecated/mdl_fcc.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `41ce9639e72a713d587647256a3c3f1061f4d27c223e4e86e080b1a1e52500ac`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MDL_FCC](#routine-mdl_fcc-50) | `external` | 50 |

<a id="routine-mdl_fcc-50"></a>
## `MDL_FCC`

Source: `source/libbsam/deprecated/mdl_fcc.f:50` through line 206. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MDL_FCC(model_id,     NM3,XADJ,ADJNCY,     XLS,ADJ,     IXAD,IADJ)
```

**Purpose (source comment):** Model connectivity and half connectivity if IXAD= -10

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `model_id` | `INTEGER, INTENT(IN) :: model_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | = 3*nsp_xyz |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer for @laf{connectivity?} matrix |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index for @laf{connectivity?} matrix |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer for the (global) approximation function connectivity matrix |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index for the (global) approximation function connectivity matrix |
| `IXAD` | `INTEGER, INTENT(IN) :: IXAD` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Flag for half connectivity (if == -10) |
| `IADJ` | `INTEGER, INTENT(IN) :: IADJ` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Flag for connectivity of same variable only (if == 10) |

Direct `USE` dependencies: `allocmem_m`, `model_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CHECK`, `DeallocMem1D`, `DeallocMem2D`, `IAP_FUN`, `MDL_VAR`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
