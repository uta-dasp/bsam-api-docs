# `source/libbsam/deprecated/mat_strng.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `03758e56ab5f022a214908728f5c5f661233e367474f59a9090c913d3db9a743`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MAT_STRNG](#routine-mat_strng-57) | `external` | 57 |

<a id="routine-mat_strng-57"></a>
## `MAT_STRNG`

Source: `source/libbsam/deprecated/mat_strng.f:57` through line 657. Scope: `external`. Kind: subroutine.

```fortran
RECURSIVE SUBROUTINE MAT_STRNG(material_id,                              strength ,deltaT, moisture )
```

**Purpose (curated from implementation):** Construct a criterion-specific packed 40-entry material strength/property vector, applying temperature/moisture/FVF lookups and integration-point statistics.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `material_id` | `INTEGER, INTENT(IN) :: material_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | ID in the legacy material collection, including pointers to new material arrays. (curated from implementation at the stated source location) |
| `strength` | `REAL(8) :: strength(40)` | `not declared` | `(40)` | required / not marked OPTIONAL | Packed in/out property vector. Incoming slot2 carries integration-point volume for some statistics; output slots depend on material and slot40 transports statistical multiplier. (curated from implementation at the stated source location) |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temperature change; material-specific cure/test temperatures can establish the lookup state. (curated from implementation at the stated source location) |
| `moisture` | `real(8) :: moisture` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Moisture state used for property lookup and swelling-related parameters. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `class_material`, `failure_m`, `fe_element_library`, `fe_input`, `FE_module`, `fe_topology`, `fe_types`, `fe_utilities`, `file_io_m`, `material_m`, `mkl_vsl`, `mkl_vsl_type`, `mod_collection`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `calculate_geometric_properties`, `DeallocMem1D`, `LGAMA`, `MAT_STRNG`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
