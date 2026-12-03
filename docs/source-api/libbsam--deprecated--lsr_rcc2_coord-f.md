# `source/libbsam/deprecated/lsr_rcc2_coord.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `a6f0946687671da945f4867047841c37da8d338581a2642d31e72ddb3725f950`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_RCC2_coord](#routine-lsr_rcc2_coord-28) | `external` | 28 |

<a id="routine-lsr_rcc2_coord-28"></a>
## `LSR_RCC2_coord`

Source: `source/libbsam/deprecated/lsr_rcc2_coord.f:28` through line 690. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_RCC2_coord(cluster_id, IDAM,     NM3, pointer,ADJNCY,rig_cl,cluster_therm)
```

**Purpose (source comment):** Created to alter textile meshes

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IDAM` | `INTEGER :: idam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `pointer` | `INTEGER :: pointer(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8), INTENT(OUT) :: rig_cl(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8), INTENT(OUT) :: cluster_therm(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `geometry_m`, `iap_mat_m`, `model_m`, `spl_in5_m`, `spl_values_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_DAM`, `CON_TRN2`, `DeallocMem1D`, `DeAllocMem1D`, `DEAllocMem2D`, `DeallocMem2D`, `GEO_DIR`, `MDL_VAR`, `SPL_IN5n`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
