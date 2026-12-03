# `source/libbsam/deprecated/ibn_penalty_connection.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7b6d510db45d97377aeb0a73ffda74ba3a64916f79e6ca879f42ee545bc22589`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ibn_penalty_connection](#routine-ibn_penalty_connection-45) | `ibn_penalty_connection_m` | 45 |

<a id="routine-ibn_penalty_connection-45"></a>
## `ibn_penalty_connection`

Source: `source/libbsam/deprecated/ibn_penalty_connection.f:45` through line 777. Scope: `ibn_penalty_connection_m`. Kind: subroutine.

```fortran
SUBROUTINE ibn_penalty_connection(set_id, list,     NF, IPOINT,     IPO1,     ATERM)
```

**Purpose (source comment):** Find cluster_id and model_id from first or second cluster in SET

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `set_id` | `INTEGER, INTENT(IN) :: set_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `list` | `INTEGER :: list(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Vector: (1st or 2nd CLUSTER ID, 300, 1 (typically), side # for this cluster) |
| `NF` | `INTEGER :: nf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of Total # of functions (nsp_xyz) @laf{I think} |
| `IPOINT` | `INTEGER :: IPOINT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | (Returned from @ref lsr_sll_m::lsr_sll), then piecewise added to mkr_fn(which_cluster)-1 |
| `IPO1` | `INTEGER :: IPO1(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | (Returned from @ref lsr_sll_m::lsr_sll) |
| `ATERM` | `REAL(8) :: ATERM(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | ATERM(1:3) = X_orig(1:3,first_cluster), ATERM(4)= 0 |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `global_array_m`, `set_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `ADD_ON_SPRS`, `AllocMem1D`, `AllocMem2D`, `AllocSMat`, `Beq`, `DeAllocMem1D`, `DeAllocMem2D`, `DeAllocSMat`, `LSR_SLL`, `LSR_SLL_point`, `Pause`, `SET_IDE`, `Sparse_minus`, `Sparse_mult`, `SpMat_transpose`, `SprMat_PLUS_SELECT`, `Timing`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
