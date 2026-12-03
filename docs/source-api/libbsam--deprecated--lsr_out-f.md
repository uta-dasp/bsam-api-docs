# `source/libbsam/deprecated/lsr_out.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `ecc7851c489686aa7e486d143f0b5108f4b2c062869f9392f4adc25369ac1930`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_OUT2](#routine-lsr_out2-89) | `external` | 89 |

<a id="routine-lsr_out2-89"></a>
## `LSR_OUT2`

Source: `source/libbsam/deprecated/lsr_out.f:89` through line 1291. Scope: `external`. Kind: subroutine.

```fortran
RECURSIVE SUBROUTINE LSR_OUT2(output_type,cluster_id,ksyst,npoint,     POI,INDEX,DNOD,Gcdnod,temp,     XLS,ADJ,SDER)
```

**Purpose (source comment):** Calculate outputs for clusters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_type` | `INTEGER :: output_type` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ksyst` | `INTEGER, INTENT(IN) :: ksyst` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER :: npoint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of points to evaluate output at |
| `POI` | `REAL(8), INTENT(IN) :: POI(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Vector of points at which to evaluate output |
| `INDEX` | `INTEGER, INTENT(IN) :: index` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8), INTENT(IN) :: DNOD(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Gcdnod` | `REAL(8), INTENT(IN) :: Gcdnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `temp` | `REAL(8), INTENT(IN) :: temp` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SDER` | `REAL(8) :: SDER(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | \n |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `CRACK_m`, `failure_m`, `file_io_m`, `geometry_m`, `global_array_m`, `iap_mat_m`, `material_m`, `matinv_m`, `model_m`, `oxd_m`, `process_m`, `spl_values_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `CON_DAM`, `CON_FAI`, `CON_IDE`, `CON_TRN2`, `CRK_SPC`, `DeallocMem1D`, `DeAllocMem1D`, `GEO_ext`, `GEO_POL`, `GEO_REV`, `GEO_SRF`, `IAP_MATRIX`, `LSR_OUT2`, `matinv`, `MDL_VAR`, `OXD_CONSTITUTIVE`, `OXD_IDE`, `SPL_VALUES`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
