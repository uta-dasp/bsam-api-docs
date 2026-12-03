# `source/libbsam/deprecated/lsr_vol.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `2468b56cf2889008fbc53c249ff01796d519c05b505da78350f105be6b754ad7`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_VOL](#routine-lsr_vol-65) | `external` | 65 |

<a id="routine-lsr_vol-65"></a>
## `LSR_VOL`

Source: `source/libbsam/deprecated/lsr_vol.f:65` through line 1405. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_VOL(output_id,cluster_id,idam,DNOD,deltaT)
```

**Purpose (source comment):** Calculates volume integrals of output quantities for parametric clusters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER, INTENT(IN) :: output_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idam` | `INTEGER, INTENT(IN) :: idam` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8), DIMENSION(1), INTENT(IN) :: DNOD` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `REAL(8), INTENT(IN) :: deltaT` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `crack_m`, `failure_m`, `file_io_m`, `geometry_m`, `global_array_m`, `iap_mat_m`, `material_m`, `matinv_m`, `model_m`, `output_m`, `oxd_m`, `process_m`, `sparse_matrix_m`, `spl_in5_m`, `spl_values_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_DAM`, `CON_FAI`, `CON_IDE`, `CON_STAT`, `CON_TRN2`, `CRK_SPC`, `DeallocMem1D`, `DeAllocMem1D`, `DeAllocMem2D`, `GEO_DIR`, `IAP_MATRIX`, `matinv`, `MDL_VAR`, `OXD_CONSTITUTIVE`, `OXD_IDE`, `SPL_IN5n`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
