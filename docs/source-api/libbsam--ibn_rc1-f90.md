# `source/libbsam/ibn_rc1.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `12b25799088466268c8721920cf9b32ce77856a2ad6ceff91d007d7bd8099eed`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_RC1](#routine-ibn_rc1-24) | `write_rc1_m` | 24 |
| [IBN_RC2](#routine-ibn_rc2-172) | `write_rc1_m` | 172 |
| [add_fnmtmp_ids](#routine-add_fnmtmp_ids-274) | `write_rc1_m` | 274 |
| [add_fnmtmp_step](#routine-add_fnmtmp_step-297) | `write_rc1_m` | 297 |

<a id="routine-ibn_rc1-24"></a>
## `IBN_RC1`

Source: `source/libbsam/ibn_rc1.f90:24` through line 154. Scope: `write_rc1_m`. Kind: subroutine.

```fortran
SUBROUTINE IBN_RC1 (boundary_id,step_id,iflag,NUW,DNOD,pressure, unit)
```

**Purpose (curated from implementation):** Read or write step-named direct-access binary solution and sparsified pressure records; iflag 3 returns without file I/O.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Boundary ID contributing its name when multiple boundaries exist. (curated from implementation at the stated source location) |
| `step_id` | `INTEGER, INTENT(IN) :: step_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Step counter embedded in filename. (curated from implementation at the stated source location) |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | 0 reads checkpoint;3 returns; other values write checkpoint. (curated from implementation at the stated source location) |
| `NUW` | `INTEGER, INTENT(IN) :: NUW` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of equation entries available in solution/pressure buffers. (curated from implementation at the stated source location) |
| `DNOD` | `REAL(8), INTENT(INOUT) :: DNOD(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Solution/displacement buffer with at least NUW entries despite dummy shape(1). (curated from implementation at the stated source location) |
| `pressure` | `REAL(8), INTENT(INOUT) :: pressure(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Pressure buffer with at least NUW entries; write records only entries above 1e-12 magnitude. (curated from implementation at the stated source location) |
| `unit` | `integer, optional :: unit` | `not declared` | `scalar / see type` | optional; see declaration | Optional Fortran I/O unit, default 20; direct record length is 8. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `boundary_m`, `file_io_m`, `sys`.

Direct `CALL` targets: `Pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ibn_rc2-172"></a>
## `IBN_RC2`

Source: `source/libbsam/ibn_rc1.f90:172` through line 255. Scope: `write_rc1_m`. Kind: subroutine.

```fortran
SUBROUTINE IBN_RC2 (boundary_id,step_id,iflag,NUW,XNOD, extension, unit)
```

**Purpose (source comment):** Record current results with an arbitrary extension

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `step_id` | `INTEGER, INTENT(IN) :: step_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Return without writing any output if @bp{iflag} == 3, read in solution vector from the file if @bp{iflag} == 0, else record to file (default) |
| `NUW` | `INTEGER, INTENT(IN) :: NUW` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of equations (# of entries in @bp{XNOD}?) |
| `XNOD` | `REAL(8), INTENT(INOUT) :: XNOD(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | solution vector? |
| `extension` | `CHARACTER(*) :: extension` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Given file extension |
| `unit` | `integer, optional :: unit` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `file_io_m`.

<a id="routine-add_fnmtmp_ids-274"></a>
## `add_fnmtmp_ids`

Source: `source/libbsam/ibn_rc1.f90:274` through line 290. Scope: `write_rc1_m`. Kind: subroutine.

```fortran
subroutine add_fnmtmp_ids (boundary_id, step_id)
```

**Purpose (source comment):** Add extension "_##_###" to fnmtmp file name, where ## is

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `step_id` | `integer, intent(IN) :: step_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

<a id="routine-add_fnmtmp_step-297"></a>
## `add_fnmtmp_step`

Source: `source/libbsam/ibn_rc1.f90:297` through line 319. Scope: `write_rc1_m`. Kind: subroutine.

```fortran
subroutine add_fnmtmp_step (boundary_id,step_id)
```

**Purpose (source comment):** Add extension "_###" to fnmtmp file name, where  ### is the current step.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `step_id` | `integer, intent(IN) :: step_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `file_io_m`.
