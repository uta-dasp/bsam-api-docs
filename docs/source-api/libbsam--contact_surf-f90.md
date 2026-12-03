# `source/libbsam/contact_surf.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7b7afea2f5621219e4d410d57b1057ed557a0762ad3075ee94b389cdc74eb827`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [contact_surf_sheff](#routine-contact_surf_sheff-10) | `external` | 10 |

<a id="routine-contact_surf_sheff-10"></a>
## `contact_surf_sheff`

Source: `source/libbsam/contact_surf.f90:10` through line 732. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE contact_surf_sheff(boundary_id,connection,type60)
```

**Purpose (source comment):** Implments surface to surface contact functionality

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `connection` | `Type(connection_surface) :: connection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `connections_m`, `fe_input`, `fe_module`, `file_io_m`, `iso_c_binding`, `iterload_m`, `sheff_connection_mod`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `add_on_sprs`, `AllocArray1D`, `AllocArray2D`, `allocMem2D`, `allocsmat`, `AllocSMat`, `AllocSMAT`, `Beq`, `beq`, `connection_search_setup`, `DeAllocArray1D`, `DeallocMem2D`, `DeAllocMem2D`, `DeallocSMAT`, `DeAllocSMat`, `destruct_state`, `fe_coordint_to_pf_sheff`, `fe_selection_to_coordint`, `set_sheff_debug`, `Sparse_minus`, `Sparse_mult`, `SpMat_transpose`, `SprMat_PLUS_SELECT`, `update_def_elements`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
