# `source/libbsam/deprecated/lsr_out_T2.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `adeb544766efbf09c051502072591301c81405f87ed1e5863f1c27a82bac51c3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_out_T2](#routine-lsr_out_t2-11) | `external` | 11 |

<a id="routine-lsr_out_t2-11"></a>
## `LSR_out_T2`

Source: `source/libbsam/deprecated/lsr_out_T2.f:11` through line 782. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_out_T2(cluster_id, IDAM, dnod, npoint, POI, cluster_local, side_origins, XLS,ADJ,HWE)
```

**Purpose (source comment):** Set up rigidity matrix [D]_cluster for T2 clusters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IDAM` | `INTEGER :: idam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER, INTENT(IN) :: npoint` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `POI` | `REAL(8) :: POI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ,A0A |
| `cluster_local` | `INTEGER :: cluster_local(6,2)` | `not declared` | `(6,2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `side_origins` | `REAL(8) :: side_origins(6,3)` | `not declared` | `(6,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER, INTENT(INOUT) :: XLS(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER, INTENT(INOUT) :: ADJ(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `HWE` | `REAL(8), INTENT(IN) :: HWe(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `geometry_m`, `global_array_m`, `iap_mat_m`, `model_m`, `solvers_m`, `sparse_matrix_m`, `spl_in5_m`, `spl_values_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `AllocSMat`, `DeallocMem1D`, `DEAllocMem1D`, `DeAllocMem1D`, `DeallocMem2D`, `DeAllocSMat`, `GEO_DIR`, `GEO_SRF`, `MDL_VAR`, `SMat_ext_half`, `SOLVERS`, `Sparse_mult`, `SPL_IN5n`, `SPL_VALUES`, `SpMat_transpose`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
