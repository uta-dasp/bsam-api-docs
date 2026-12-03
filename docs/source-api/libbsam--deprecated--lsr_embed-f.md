# `source/libbsam/deprecated/lsr_embed.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `8b173bd6206ac189d330d9ee9e75012075ca7de7a60246ee8a3ca727ae9a2c10`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_EMBED](#routine-lsr_embed-13) | `external` | 13 |

<a id="routine-lsr_embed-13"></a>
## `LSR_EMBED`

Source: `source/libbsam/deprecated/lsr_embed.f:13` through line 1196. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_EMBED( cl_env_id, cluster_id,     NM3,fun_int)
```

**Purpose (source comment):** Calculate integrals of shape functions with surface functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cl_env_id` | `INTEGER :: cl_env_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER :: cluster_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fun_int` | `REAL(8) :: fun_int(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `sparse_matrix_m`, `spl_in5_m`, `spl_support_m`, `spl_values_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `AllocSMat`, `DeallocMem1D`, `DeAllocMem1D`, `DEAllocMem2D`, `DeallocMem2D`, `DeAllocSMat`, `GEO_DIR`, `GEO_REV`, `SPL_EXTENSION`, `SPL_IN5n`, `SPL_SUPPORT`, `SpMat_nulRow`, `SpMat_print`, `SpMat_transpose`, `TIMING`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
