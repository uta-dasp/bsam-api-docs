# `source/libbsam/ibn_pen_fatigue_2D.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `cd0c9459809d32dc3162bee1383f95b92045683e947fd2678b00f0e96a1adedc`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_PEN_FATIGUE_2D](#routine-ibn_pen_fatigue_2d-20) | `external` | 20 |

<a id="routine-ibn_pen_fatigue_2d-20"></a>
## `IBN_PEN_FATIGUE_2D`

Source: `source/libbsam/ibn_pen_fatigue_2D.f90:20` through line 789. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_PEN_FATIGUE_2D(boundary_id,            dnod,            nonlin_adjust,           process_step, update)
```

**Purpose (source comment):** Fatigue damage

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nonlin_adjust` | `INTEGER :: nonlin_adjust` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `update` | `LOGICAL :: update` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `Constit_m`, `failure_m`, `file_io_m`, `iterload_m`, `process_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `ALLOCMEM1D`, `ALLOCMEM2D`, `CON_FAI`, `deAllocMem1D`, `deALLOCMEM1D`, `deALLOCMEM2D`, `Pause`, `Sm_t_vector`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
