# `source/libbsam/timing.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `624e4b971b1f95556a6c589e0b45d53aa0e161015b35d8a7419da21d3a636b43`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [timing](#routine-timing-10) | `external` | 10 |
| [get_date_time](#routine-get_date_time-37) | `external` | 37 |
| [stopwatch](#routine-stopwatch-91) | `time_m` | 91 |
| [format_time](#routine-format_time-167) | `time_m` | 167 |

<a id="routine-timing-10"></a>
## `timing`

Source: `source/libbsam/timing.f90:10` through line 27. Scope: `external`. Kind: subroutine.

```fortran
subroutine timing(runstage)
```

**Purpose (source comment):** Print time record

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `runstage` | `character(*), intent(in) :: runstage` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `get_date_time`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-get_date_time-37"></a>
## `get_date_time`

Source: `source/libbsam/timing.f90:37` through line 47. Scope: `external`. Kind: subroutine.

```fortran
subroutine get_date_time(date, time)
```

**Purpose (source comment):** Get date and time strings for current wall time

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `date` | `character, intent(out) :: date*10` | `out` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `time` | `character, intent(out) :: time*8` | `out` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `date_and_time`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-stopwatch-91"></a>
## `stopwatch`

Source: `source/libbsam/timing.f90:91` through line 157. Scope: `time_m`. Kind: subroutine.

```fortran
subroutine stopwatch(opt, opt_msg, opt_io_unit)
```

**Purpose (source comment):** Use like a stopwatch to determine elapsed time between start,

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `opt` | `character(*), intent(in) :: opt` | `in` | `scalar / see type` | required / not marked OPTIONAL | The stopwatch option is one of the following: - @b 'start' Start the stopwatch, which initializes the start time (and the first lap start time). This option |
| `opt_msg` | `character(*), intent(in), optional :: opt_msg` | `in` | `scalar / see type` | optional; see declaration | An optional message to print alongside the elapsed times. |
| `opt_io_unit` | `integer, intent(in), optional :: opt_io_unit` | `in` | `scalar / see type` | optional; see declaration | The optional file unit which will be used for recording elapsed times. If not present, standard output is assumed. This value will be saved, so you only have to specify it on the first call. |

Direct `USE` dependencies: `iso_fortran_env`.

Direct `CALL` targets: `cpu_time`, `get_date_time`, `system_clock`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-format_time-167"></a>
## `format_time`

Source: `source/libbsam/timing.f90:167` through line 185. Scope: `time_m`. Kind: function.

```fortran
function format_time(time)
```

**Purpose (source comment):** Return a formatted time string for the given time

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `time` | `real :: time` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Given time in seconds |

Return: `format_time`. Declaration: `character(12) :: format_time`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
