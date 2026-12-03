# `source/libbsam/deprecated/lsr_rcc2_NL_adh.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `8cc838768c288d6303117dee5ff4c12a8d8c8c8cd462749bb3c2ccab4eb8d53b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_RCC2_NL_adh](#routine-lsr_rcc2_nl_adh-10) | `external` | 10 |

<a id="routine-lsr_rcc2_nl_adh-10"></a>
## `LSR_RCC2_NL_adh`

Source: `source/libbsam/deprecated/lsr_rcc2_NL_adh.f:10` through line 867. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_RCC2_NL_adh(cluster_id, IDAM,     NM3, pointer,ADJNCY,rig_cl,cluster_therm,     XLS,ADJ,dnod,Gcdnod,     nonlin_adjust, deltaT)
```

**Purpose (source comment):** Set up rigidity matrix [D]_cluster for adhesive cluster

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IDAM` | `INTEGER :: idam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , ixad |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , ixad |
| `pointer` | `INTEGER, INTENT(IN) :: pointer(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER, INTENT(IN) :: ADJNCY(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8), INTENT(OUT) :: rig_cl(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8), INTENT(OUT) :: cluster_therm(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Gcdnod` | `REAL(8), INTENT(IN) :: Gcdnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nonlin_adjust` | `INTEGER :: nonlin_adjust` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `REAL(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `spl_in5_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_DAM`, `CON_TRN2`, `DeallocMem1D`, `DeallocMem2D`, `GEO_DIR`, `GEO_SRF`, `IAP_MATRIX`, `MDL_VAR`, `SPL_IN5n`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
