# `source/libbsam/deprecated/ibn_rc1.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `5432552ebfbdb2e595b75837b5868b019fc08825fd40323df90d8936e85cdb8e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_RC1](#routine-ibn_rc1-21) | `external` | 21 |
| [IBN_RC2](#routine-ibn_rc2-104) | `external` | 104 |
| [add_fnmtmp_ids](#routine-add_fnmtmp_ids-187) | `external` | 187 |
| [add_fnmtmp_step](#routine-add_fnmtmp_step-210) | `external` | 210 |

<a id="routine-ibn_rc1-21"></a>
## `IBN_RC1`

Source: `source/libbsam/deprecated/ibn_rc1.f:21` through line 86. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_RC1 (boundary_id,iflag,NUW,DNOD)
```

**Purpose (source comment):** Record current results

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Return without writing any output if @bp{iflag} == 3, read in solution vector from the file if @bp{iflag} == 0, else record to file (default) |
| `NUW` | `INTEGER, INTENT(IN) :: NUW` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of equations (# of entries in @bp{DNOD}) |
| `DNOD` | `REAL(8), INTENT(INOUT) :: DNOD(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Solution vector |

Direct `USE` dependencies: `file_io_m`, `sys`.

Direct `CALL` targets: `Pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ibn_rc2-104"></a>
## `IBN_RC2`

Source: `source/libbsam/deprecated/ibn_rc1.f:104` through line 168. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_RC2 (boundary_id,iflag,NUW,XNOD, extension)
```

**Purpose (source comment):** Record current results with an arbitrary extension

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Return without writing any output if @bp{iflag} == 3, read in solution vector from the file if @bp{iflag} == 0, else record to file (default) |
| `NUW` | `INTEGER, INTENT(IN) :: NUW` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of equations (# of entries in @bp{XNOD}?) |
| `XNOD` | `REAL(8), INTENT(INOUT) :: XNOD(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | solution vector? |
| `extension` | `CHARACTER(*) :: extension` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Given file extension |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `WRITECRACK`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-add_fnmtmp_ids-187"></a>
## `add_fnmtmp_ids`

Source: `source/libbsam/deprecated/ibn_rc1.f:187` through line 203. Scope: `external`. Kind: subroutine.

```fortran
subroutine add_fnmtmp_ids (boundary_id, step_id)
```

**Purpose (source comment):** Add extension "_##_###" to fnmtmp file name, where ## is

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `step_id` | `integer, intent(IN) :: step_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

<a id="routine-add_fnmtmp_step-210"></a>
## `add_fnmtmp_step`

Source: `source/libbsam/deprecated/ibn_rc1.f:210` through line 225. Scope: `external`. Kind: subroutine.

```fortran
subroutine add_fnmtmp_step (step_id)
```

**Purpose (source comment):** Add extension "_###" to fnmtmp file name, where  ### is the current step.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `step_id` | `integer, intent(IN) :: step_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.
