# `source/libbsam/deprecated/lsr_out_T3c.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `00ba7711a9d9a1439bf031b6c50cbdd81736d43f89c90062ada2414a94fe84c5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_out_T3c](#routine-lsr_out_t3c-22) | `external` | 22 |

<a id="routine-lsr_out_t3c-22"></a>
## `LSR_out_T3c`

Source: `source/libbsam/deprecated/lsr_out_T3c.f:22` through line 521. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_out_T3c(cluster_id, IDAM, dnod,      npoint, POI,     cluster_local, side_origins,     XLS,ADJ)
```

**Purpose (source comment):** Set up rigidity matrix [D]_cluster for T3 geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IDAM` | `INTEGER :: idam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8) :: dnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER, INTENT(IN) :: npoint` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `POI` | `REAL(8) :: POI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ,A0A |
| `cluster_local` | `INTEGER :: cluster_local(6,2)` | `not declared` | `(6,2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `side_origins` | `REAL(8) :: side_origins(6,3)` | `not declared` | `(6,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER, INTENT(INOUT) :: XLS(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER, INTENT(INOUT) :: ADJ(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `geometry_m`, `global_array_m`, `iap_mat_m`, `model_m`, `spl_in5_m`, `spl_values_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_FAI`, `CON_INTERFACE`, `DeallocMem1D`, `DeallocMem2D`, `GEO_SRF`, `MDL_VAR`, `SPL_VALUES`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
