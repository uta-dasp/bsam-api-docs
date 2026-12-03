# `source/libbsam/ibn_Bconditions.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `c3f8531b84db5d0fd92326423498d8acd0b32bf3a6cc492cd85c6ee6fc90a8ed`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_Bconditions](#routine-ibn_bconditions-11) | `external` | 11 |

<a id="routine-ibn_bconditions-11"></a>
## `IBN_Bconditions`

Source: `source/libbsam/ibn_Bconditions.f90:11` through line 177. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_Bconditions(boundary_id)
```

**Purpose (source comment):** Modyfies boundary condition matrix for Dirichlet B.c.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `cracK_m`, `fe_element_library`, `FE_module`, `FE_twins`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `DELETE`, `fe_selection_to_doflist`, `TRANS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
