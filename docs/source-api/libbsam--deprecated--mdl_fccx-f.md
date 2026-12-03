# `source/libbsam/deprecated/mdl_fccx.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7c533ade0dcc29b96366deacc1f407fea614f264b17a35800104f56c2eaa2c0b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MDL_FCCX](#routine-mdl_fccx-24) | `mdl_fccx_m` | 24 |

<a id="routine-mdl_fccx-24"></a>
## `MDL_FCCX`

Source: `source/libbsam/deprecated/mdl_fccx.f:24` through line 224. Scope: `mdl_fccx_m`. Kind: subroutine.

```fortran
SUBROUTINE MDL_FCCX(model_id, model_jd, List,     NM3,nm3_1,XADJ,ADJNCY,     XLS,ADJ,     Lconnect,     Uconnect)
```

**Purpose (source comment):** Model connectivity, contact problem

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `model_id` | `INTEGER, INTENT(IN) :: model_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `model_jd` | `INTEGER, INTENT(IN) :: model_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `List` | `INTEGER, INTENT(IN) :: List(2)` | `IN` | `(2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER, INTENT(OUT) :: nm3` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nm3_1` | `INTEGER, INTENT(OUT) :: nm3_1` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Lconnect` | `TYPE (sparse_matrix_t) :: Lconnect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Uconnect` | `TYPE (sparse_matrix_t) :: Uconnect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `model_m`, `sparse_matrix_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `AllocSMat`, `CHECK`, `DeallocMem1D`, `DeallocMem2D`, `IAP_FUNX`, `MDL_FCC`, `MDL_SLE`, `MDL_VAR`, `SMat_Assign`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
