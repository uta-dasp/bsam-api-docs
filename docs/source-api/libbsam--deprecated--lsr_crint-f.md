# `source/libbsam/deprecated/lsr_crint.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `29e0cf3e36fa8cf441e9fce79c5b3c9056a391bd40c8f88cb5d7abc0c8ec9aec`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_CRINT](#routine-lsr_crint-10) | `external` | 10 |

<a id="routine-lsr_crint-10"></a>
## `LSR_CRINT`

Source: `source/libbsam/deprecated/lsr_crint.f:10` through line 646. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_CRINT(cluster_id, icrack, crack_id, IDAM, X00,     NM3,fun_int)
```

**Purpose (source comment):** Calculate integrals of shape functions with surface functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `icrack` | `INTEGER, INTENT(IN) :: icrack` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `INTEGER, INTENT(IN) :: crack_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IDAM` | `INTEGER :: idam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `X00` | `REAL(8) :: X00(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fun_int` | `REAL(8) :: fun_int(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `crack_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `spl_in5_m`, `spl_support_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CRK_SPC`, `DeallocMem1D`, `DeallocMem2D`, `GEO_DIR`, `MDL_VAR`, `SPL_IN5n`, `SPL_support`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
