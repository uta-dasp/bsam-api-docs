# `source/libbsam/deprecated/lsr_Gcrack.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `e1f701c7eadb060de68341b7578532b5cba4508fbda33011b7faebc159326dff`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_Gcrack](#routine-lsr_gcrack-10) | `external` | 10 |

<a id="routine-lsr_gcrack-10"></a>
## `LSR_Gcrack`

Source: `source/libbsam/deprecated/lsr_Gcrack.f:10` through line 802. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_Gcrack(cluster_id,idam,DNOD,deltaT, xls, ADJ, Gcdnod)
```

**Purpose (source comment):** Free discontinuity implementation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idam` | `INTEGER, INTENT(IN) :: idam` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8), DIMENSION(1), INTENT(IN) :: DNOD` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `REAL(8), INTENT(IN) :: deltaT` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xls` | `INTEGER :: XLS(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Gcdnod` | `REAL(8), DIMENSION(1), INTENT(Out) :: GcDNOD` | `Out` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `output_m`, `process_m`, `solvers_m`, `spl_in5_m`, `spl_values_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_DAM`, `CON_FAI`, `CON_TRN2`, `DeallocMem1D`, `DeAllocMem1D`, `GEO_DIR`, `IAP_MATRIX`, `MDL_FCC`, `MDL_VAR`, `SOLVERS`, `SPL_IN5n`, `TIMING`, `TRIMLT_NUM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
