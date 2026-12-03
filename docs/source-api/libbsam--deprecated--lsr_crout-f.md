# `source/libbsam/deprecated/lsr_crOUT.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `daf8ba0985e88bf53936c2fe5f3cede527039c8e26b4653fa9778e9afe062bd0`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_CROUT](#routine-lsr_crout-10) | `external` | 10 |

<a id="routine-lsr_crout-10"></a>
## `LSR_CROUT`

Source: `source/libbsam/deprecated/lsr_crOUT.f:10` through line 329. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_CROUT(cluster_id, crack_id,     NM3,fun_int)
```

**Purpose (source comment):** Calculate integrals of shape functions with surface functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `INTEGER, INTENT(IN) :: crack_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fun_int` | `REAL(8) :: fun_int(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `crack_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `sparse_matrix_m`, `spl_in5_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocSMat`, `IAP_FUN`, `MDL_VAR`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
