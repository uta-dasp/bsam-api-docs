# `source/libbsam/ibn_MIC_fatigue_2D.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `bcb51428388b0c04bb498dac56723e661475365949cdd2f2fc5dea3e4273225d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_MIC_fatigue_2D](#routine-ibn_mic_fatigue_2d-16) | `external` | 16 |

<a id="routine-ibn_mic_fatigue_2d-16"></a>
## `IBN_MIC_fatigue_2D`

Source: `source/libbsam/ibn_MIC_fatigue_2D.f90:16` through line 684. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_MIC_fatigue_2D(boundary_id,DNOD,nonlin_adjust,process_step, update)
```

**Purpose (source comment):** Decohesive surface contact for MIC for fatigue loading

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8), INTENT(IN) :: DNOD(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nonlin_adjust` | `INTEGER :: nonlin_adjust` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ======================================================================= |
| `update` | `logical :: update` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `Constit_m`, `failure_m`, `file_io_m`, `global_array_m`, `iterload_m`, `process_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `ALLOCMEM1D`, `ALLOCMEM2D`, `CON_FAI`, `deALLOCMEM1D`, `deALLOCMEM2D`, `Pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
