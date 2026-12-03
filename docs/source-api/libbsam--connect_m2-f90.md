# `source/libbsam/connect_m2.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `52e0a1630f2e3f80da6184f2937c4aec765919f3a7370512382af32a27528d26`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [connect_m2_sheff](#routine-connect_m2_sheff-16) | `external` | 16 |
| [IBN_PEN_DEALL](#routine-ibn_pen_deall-717) | `external` | 717 |

<a id="routine-connect_m2_sheff-16"></a>
## `connect_m2_sheff`

Source: `source/libbsam/connect_m2.f90:16` through line 715. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE connect_m2_sheff(boundary_id,connection,type60)
```

**Purpose (source comment):** Implments previous -2 type connection functionality

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `connection` | `Type(connection_m2) :: connection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `connections_m`, `fe_input`, `fe_module`, `file_io_m`, `iso_c_binding`, `iterload_m`, `sheff_connection_mod`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocArray1D`, `AllocArray2D`, `allocMem2D`, `AllocSMat`, `AllocSMAT`, `AllSparseMat`, `Beq`, `connection_search_setup`, `DeallocMem2D`, `DeAllocMem2D`, `DeallocSMAT`, `DeAllocSMat`, `destruct_state`, `fe_coordint_to_pf_sheff`, `fe_selection_to_coordint`, `set_sheff_debug`, `Sparse_minus`, `Sparse_mult`, `SpMat_transpose`, `SprMat_PLUS_SELECT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ibn_pen_deall-717"></a>
## `IBN_PEN_DEALL`

Source: `source/libbsam/connect_m2.f90:717` through line 757. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_PEN_DEALL(boundary_id)
```

**Purpose (curated from implementation):** Release a boundary penalty system: sparse matrices, constitutive/material/coordinate arrays and conditionally allocated interface damage/fatigue histories.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `Integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary collection ID owning the penalty system storage. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `sparse_matrix_m`.

Direct `CALL` targets: `DeAllocArray1D`, `DeAllocArray2D`, `DeAllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
