# `source/libbsam/deprecated/ibn_pen_fatigue_cycles.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `dc21b3075aff0639c06fa33c9e0eb591a75cc85ec49104ba10b9ae3d9dd29ea4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_PEN_FATIGUE_cycles](#routine-ibn_pen_fatigue_cycles-21) | `external` | 21 |

<a id="routine-ibn_pen_fatigue_cycles-21"></a>
## `IBN_PEN_FATIGUE_cycles`

Source: `source/libbsam/deprecated/ibn_pen_fatigue_cycles.f:21` through line 740. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_PEN_FATIGUE_cycles(boundary_id,dnod, process_step)
```

**Purpose (source comment):** Fatigue damage

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `Constit_m`, `failure_m`, `file_io_m`, `global_array_m`, `iterload_m`, `process_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `ALLOCMEM1D`, `ALLOCMEM2D`, `CON_FAI`, `deAllocMem1D`, `deALLOCMEM1D`, `deALLOCMEM2D`, `Pause`, `Sm_t_vector`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
