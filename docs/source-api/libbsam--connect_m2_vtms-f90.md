# `source/libbsam/connect_m2_VTMS.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `95c2a95d085714180dac1a5bafabc5fa2e27bfc09ffc437ab9f13aeb5c232ebd`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [connect_m2_VTMS](#routine-connect_m2_vtms-16) | `external` | 16 |
| [connect_m2_VTMS_omp](#routine-connect_m2_vtms_omp-510) | `external` | 510 |

<a id="routine-connect_m2_vtms-16"></a>
## `connect_m2_VTMS`

Source: `source/libbsam/connect_m2_VTMS.f90:16` through line 507. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE connect_m2_VTMS(boundary_id,connection,type60)
```

**Purpose (source comment):** Implments previous -2 type connection functionality

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `connection` | `Type(connection_m2) :: connection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `connections_m`, `fe_module`, `iterload_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocArray1D`, `AllocArray2D`, `allocMem2D`, `AllocSMat`, `AllocSMAT`, `AllSparseMat`, `Beq`, `DeAllocMem2D`, `DeallocMem2D`, `DeAllocSMat`, `DeallocSMAT`, `fe_coordint_to_pf_vtms`, `fe_selection_to_coordint`, `Sparse_minus`, `Sparse_mult`, `SpMat_transpose`, `SprMat_PLUS_SELECT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-connect_m2_vtms_omp-510"></a>
## `connect_m2_VTMS_omp`

Source: `source/libbsam/connect_m2_VTMS.f90:510` through line 1029. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE connect_m2_VTMS_omp(boundary_id,connection,type60)
```

**Purpose (curated from implementation):** Build VTMS master/slave surface connection operators, integration data and boundary penalty-system matrices using parallel point searches and matrix assembly.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary owning accumulated connection/penalty storage. (curated from implementation at the stated source location) |
| `connection` | `Type(connection_m2) :: connection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Master/slave cluster/set and connection-control record. (curated from implementation at the stated source location) |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Legacy run/process flag retained in signature; not referenced in shown OpenMP body. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `connections_m`, `fe_module`, `iterload_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocArray1D`, `AllocArray2D`, `allocMem2D`, `AllocSMat`, `AllocSMAT`, `AllSparseMat`, `Beq`, `DeAllocMem2D`, `DeallocMem2D`, `DeAllocSMat`, `DeallocSMAT`, `fe_coordint_to_pf_vtms`, `fe_selection_to_coordint`, `Sparse_minus`, `Sparse_mult_omp`, `SpMat_transpose`, `SprMat_PLUS_SELECT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
