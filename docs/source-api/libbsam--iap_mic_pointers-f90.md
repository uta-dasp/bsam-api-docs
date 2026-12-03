# `source/libbsam/iap_mic_pointers.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `0068126c10f15ecfcbc49b77c4eddd5e198394dbd8e5e29487555000bb1ad07e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [iap_mic_pointers](#routine-iap_mic_pointers-21) | `iap_mic_pointers_m` | 21 |

<a id="routine-iap_mic_pointers-21"></a>
## `iap_mic_pointers`

Source: `source/libbsam/iap_mic_pointers.f90:21` through line 126. Scope: `iap_mic_pointers_m`. Kind: subroutine.

```fortran
SUBROUTINE iap_mic_pointers(boundary_id,approx_id,previous_elements,Previous_points,               coef_loca, PF_intpoint)
```

**Purpose (source comment):** Set up rigidity matrix [D]_cluster for Cluster

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `approx_id` | `INTEGER :: approx_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `previous_elements` | `INTEGER :: previous_elements` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Previous_points` | `INTEGER :: Previous_points` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `coef_loca` | `INTEGER, DIMENSION(:,:), POINTER :: coef_loca` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PF_intpoint` | `TYPE (Sparse_matrix_t) :: PF_intpoint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `FE_module`, `fe_twins`, `fe_types`, `sparse_matrix_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeAllocMem1d`, `DeAllocMem1D`, `DeAllocMem2D`, `DeAllocMem2d`, `fe_pf_intpoints`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
