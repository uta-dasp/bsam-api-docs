# `source/libbsam/deprecated/lsr_rcc2_T3v.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `5e8eaf5aa1343ffa1a52cf5e374c2ea15e28bd31845e143e9aa59e390aa32b77`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_RCC2_T3v](#routine-lsr_rcc2_t3v-31) | `external` | 31 |

<a id="routine-lsr_rcc2_t3v-31"></a>
## `LSR_RCC2_T3v`

Source: `source/libbsam/deprecated/lsr_rcc2_T3v.f:31` through line 998. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_RCC2_T3v(cluster_id,dnod, charact_fun_coeff,                     contact_adjustment,     cluster_local, side_origins ,     NM3, pointer,ADJNCY,rig_cl,cluster_therm,     XLS,ADJ)
```

**Purpose (source comment):** Set up rigidity matrix [D]_cluster for Tv clusters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8) :: dnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `charact_fun_coeff` | `REAL(8) :: charact_fun_coeff(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `contact_adjustment` | `INTEGER :: contact_adjustment` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_local` | `INTEGER :: cluster_local(6,2)` | `not declared` | `(6,2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `side_origins` | `REAL(8) :: side_origins(6,3)` | `not declared` | `(6,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `pointer` | `INTEGER, INTENT(IN) :: pointer(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER, INTENT(IN) :: ADJNCY(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8), INTENT(OUT) :: rig_cl(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8), INTENT(OUT) :: cluster_therm(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER, INTENT(INOUT) :: XLS(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER, INTENT(INOUT) :: ADJ(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `geometry_m`, `global_array_m`, `iap_mat_m`, `model_m`, `solvers_m`, `spl_in5_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_FAI`, `CON_INTERFACE`, `DeallocMem1D`, `DEAllocMem1D`, `DeAllocMem1D`, `DeallocMem2D`, `GEO_SRF`, `MAT_V`, `MDL_VAR`, `SOLVERS`, `SPL_IN5n`, `TIMING`, `TRIMLT_NUM_PEN3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
