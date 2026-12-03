# `source/libbsam/ibn_pen_hist_out.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `c95d6e4cae4b3cfef36deaded7f5495590b2cd7f7d5e2274c7c649f2a0b72447`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_PEN_his_out](#routine-ibn_pen_his_out-10) | `external` | 10 |

<a id="routine-ibn_pen_his_out-10"></a>
## `IBN_PEN_his_out`

Source: `source/libbsam/ibn_pen_hist_out.f90:10` through line 156. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_PEN_his_out(boundary_id,process_step)
```

**Purpose (source comment):** Creates nodal values of interface (delamination) damage variable

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `sparse_matrix_m`, `sys`, `write_rc1_m`.

Direct `CALL` targets: `ALLOCMEM1D`, `deAllocMem1D`, `deALLOCMEM1D`, `IBN_RC2`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
