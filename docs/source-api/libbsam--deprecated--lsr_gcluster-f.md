# `source/libbsam/deprecated/lsr_Gcluster.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `dc9b2babc740b5c2f8d1ae3885fef02be823e9e363b858ddabea3af74035d6ca`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_Gcluster](#routine-lsr_gcluster-10) | `external` | 10 |

<a id="routine-lsr_gcluster-10"></a>
## `LSR_Gcluster`

Source: `source/libbsam/deprecated/lsr_Gcluster.f:10` through line 630. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_Gcluster(cluster_id, idam,deltaT,        NM3, pointer,ADJNCY,        Gmatrix,Gload,        XLS,ADJ,dnod)
```

**Purpose (source comment):** Free discontinuity implementation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idam` | `INTEGER, INTENT(IN) :: idam` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `REAL(8), INTENT(IN) :: DeltaT` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `pointer` | `INTEGER :: pointer(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: adjncy(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Gmatrix` | `REAL(8) :: Gmatrix(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Gload` | `REAL(8) :: GLoad(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), DIMENSION(1), INTENT(IN) :: DNOD` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `output_m`, `process_m`, `spl_in5_m`, `spl_values_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_DAM`, `CON_FAI`, `CON_TRN2`, `DeallocMem1D`, `GEO_DIR`, `IAP_MATRIX`, `MDL_FCC`, `MDL_VAR`, `SPL_IN5n`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
