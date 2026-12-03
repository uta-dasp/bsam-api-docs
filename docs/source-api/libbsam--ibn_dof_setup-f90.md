# `source/libbsam/ibn_dof_setup.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `2b9362fd94f5090f39a0a0c3688944c3fd837e6b2739bd85d22671cb878131b3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_dof_setup](#routine-ibn_dof_setup-52) | `external` | 52 |

<a id="routine-ibn_dof_setup-52"></a>
## `IBN_dof_setup`

Source: `source/libbsam/ibn_dof_setup.f90:52` through line 235. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_dof_setup(boundary_id)
```

**Purpose (source comment):** Creates boundary condition matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `cracK_m`, `fe_element_library`, `FE_module`, `FE_twins`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `Allocmem1D`, `DEAllocmem1D`, `fe_check_crack`, `fe_check_twins`, `fe_check_twins_s`, `fe_check_twins_s_1`, `fe_create_twins`, `fe_map_dof`, `fe_map_dof_s`, `IAP_MATRIX`, `IBN_MKRS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
