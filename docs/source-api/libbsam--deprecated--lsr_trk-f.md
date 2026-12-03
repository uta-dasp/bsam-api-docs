# `source/libbsam/deprecated/lsr_trk.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `8cc69772e984618ec0e7714f17187bb73c1a5845ffa4ecf989e76fbdf20e032c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_TRK2](#routine-lsr_trk2-10) | `external` | 10 |

<a id="routine-lsr_trk2-10"></a>
## `LSR_TRK2`

Source: `source/libbsam/deprecated/lsr_trk.f:10` through line 629. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_TRK2(output_id,cluster_id,nside,IDAM,DNOD,TEMP)
```

**Purpose (source comment):** Generate outputs for option 2 (surface tractions and average displacements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER, INTENT(IN) :: output_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nside` | `Implicit typing specification: IMPLICIT REAL*8(A,W,D,X,Y,R,F,E,T)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `IDAM` | `Implicit typing specification: IMPLICIT REAL*8(A,W,D,X,Y,R,F,E,T)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `TEMP` | `Implicit typing specification: IMPLICIT REAL*8(A,W,D,X,Y,R,F,E,T)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `file_io_m`, `geometry_m`, `global_array_m`, `iap_mat_m`, `material_m`, `matinv_m`, `model_m`, `output_m`, `oxd_m`, `spl_in5_m`, `spl_values_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CON_DAM`, `CON_IDE`, `CON_TRN2`, `DeallocMem1D`, `DeAllocMem1D`, `GEO_SRF`, `IAP_MATRIX`, `matinv`, `MDL_VAR`, `OXD_IDE`, `SPL_IN5n`, `SPL_VALUES`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
