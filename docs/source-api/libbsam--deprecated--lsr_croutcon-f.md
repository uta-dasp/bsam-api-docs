# `source/libbsam/deprecated/lsr_crOUTcon.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7bb428aa3bc4d536c3850dab07770d8070547d685d7e81c2fc145bdfee7f5d1e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_CROUTcon](#routine-lsr_croutcon-11) | `external` | 11 |

<a id="routine-lsr_croutcon-11"></a>
## `LSR_CROUTcon`

Source: `source/libbsam/deprecated/lsr_crOUTcon.f:11` through line 332. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_CROUTcon(cluster_id, icrack, crack_id,     NM3,fun_int,step_fun)
```

**Purpose (source comment):** Calculate integrals of shape functions with surface functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `icrack` | `INTEGER, INTENT(IN) :: icrack` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `INTEGER, INTENT(IN) :: crack_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NM3` | `INTEGER :: nm3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fun_int` | `REAL(8) :: fun_int(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `step_fun` | `REAL(8) :: step_fun(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `constit_m`, `crack_m`, `file_io_m`, `geometry_m`, `iap_mat_m`, `material_m`, `model_m`, `sparse_matrix_m`, `spl_in5_m`.

Direct `CALL` targets: `AllocSMat`, `DeAllocSMat`, `MDL_VAR`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
