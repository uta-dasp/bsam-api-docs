# `source/libbsam/solve_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `9394c9ff8e5c388821952df6b22c69a207ae562989c8fb2dee357504c5534449`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SOLVER_SCHEDULE](#routine-solver_schedule-8) | `external` | 8 |
| [PARSE_OPT](#routine-parse_opt-31) | `external` | 31 |
| [SOLVE_INI_OLD](#routine-solve_ini_old-92) | `external` | 92 |
| [SOLVE_INI](#routine-solve_ini-236) | `external` | 236 |

<a id="routine-solver_schedule-8"></a>
## `SOLVER_SCHEDULE`

Source: `source/libbsam/solve_ini.f90:8` through line 22. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SOLVER_SCHEDULE(schedule_id,iteration, solver_id)
```

**Purpose (source comment):** Creates a shedule of solver calls. The default is

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `schedule_id` | `INTEGER :: schedule_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iteration` | `INTEGER :: iteration` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `solver_id` | `INTEGER :: solver_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-parse_opt-31"></a>
## `PARSE_OPT`

Source: `source/libbsam/solve_ini.f90:31` through line 58. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE PARSE_OPT(buffer, option, value)
```

**Purpose (source comment):** Parses an option line in the format: "option=value" and

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `buffer` | `CHARACTER(LEN=150), INTENT(IN) :: buffer` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `option` | `TYPE(string), INTENT(OUT) :: option` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `value` | `TYPE(string), INTENT(OUT) :: value` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `class_string`, `file_io_m`.

<a id="routine-solve_ini_old-92"></a>
## `SOLVE_INI_OLD`

Source: `source/libbsam/solve_ini.f90:92` through line 182. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SOLVE_INI_OLD()
```

**Purpose (source comment):** Reads the solver parameters in the old format

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `cluster_solver`, `file_io_m`, `mpi_util`, `solve_m`.

Direct `CALL` targets: `init_cluster_pt`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-solve_ini-236"></a>
## `SOLVE_INI`

Source: `source/libbsam/solve_ini.f90:236` through line 516. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SOLVE_INI(input_id)
```

**Purpose (source comment):** Get solver parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `class_string`, `cluster_solver`, `file_io_m`, `input_m`, `mpi_util`, `solve_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `init_cluster_pt`, `inp_block`, `mkl_set_dynamic`, `omp_set_num_threads`, `PARSE_OPT`, `readfileline`, `SOLVE_INI_OLD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
