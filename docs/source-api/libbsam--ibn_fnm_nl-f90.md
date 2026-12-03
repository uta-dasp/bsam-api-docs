# `source/libbsam/ibn_fnm_NL.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `d27cacd1369bcf54f231dae6e400cc52541a624e3aad8226f6f9182368cf7ac4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_FNM_NL](#routine-ibn_fnm_nl-12) | `external` | 12 |

<a id="routine-ibn_fnm_nl-12"></a>
## `IBN_FNM_NL`

Source: `source/libbsam/ibn_fnm_NL.f90:12` through line 167. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_FNM_NL(boundary_id, dnod, node_vector,process_step)
```

**Purpose (source comment):** Create map of stiffness matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_vector` | `REAL(8), INTENT(IN) :: node_vector(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER, INTENT(IN) :: process_step` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `fe_element_library`, `fe_module`, `fe_types`, `file_io_m`, `material_m`, `sparse_matrix_m`.

Direct `CALL` targets: `AllocMem1D`, `DeAllocMem1D`, `fe_build_element_results`, `fe_build_elements`, `fe_special_assemble`, `fe_standardize_elements_orientations`, `IBN_MKRG`, `SMat_extract`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
