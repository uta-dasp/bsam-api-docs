# `source/libbsam/sys.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `20bc56f110d084e3922ce115cf2d97dffe951044d90ec2a4bce4d05ed1bd5e7b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 73 | `interface pause` |
| 78 | `interface  warn` |
| 83 | `interface error` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [get_compile_info](#routine-get_compile_info-92) | `sys` | 92 |
| [get_hostname](#routine-get_hostname-105) | `sys` | 105 |
| [exists_directory](#routine-exists_directory-124) | `sys` | 124 |
| [exists_file](#routine-exists_file-139) | `sys` | 139 |
| [pause_msg](#routine-pause_msg-151) | `sys` | 151 |
| [pause_int](#routine-pause_int-166) | `sys` | 166 |
| [pause_real](#routine-pause_real-178) | `sys` | 178 |
| [shell_cmd](#routine-shell_cmd-202) | `sys` | 202 |
| [assert](#routine-assert-250) | `sys` | 250 |
| [warn_msg](#routine-warn_msg-263) | `sys` | 263 |
| [warn_cond](#routine-warn_cond-270) | `sys` | 270 |
| [error_msg](#routine-error_msg-279) | `sys` | 279 |
| [error_cond](#routine-error_cond-286) | `sys` | 286 |

<a id="routine-get_compile_info-92"></a>
## `get_compile_info`

Source: `source/libbsam/sys.f90:92` through line 101. Scope: `sys`. Kind: function.

```fortran
character(60) function get_compile_info ()
```

**Purpose (source comment):** Print info about the system and compiler used to build the code.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return: `get_compile_info`. Declaration: `character(60) from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_hostname-105"></a>
## `get_hostname`

Source: `source/libbsam/sys.f90:105` through line 120. Scope: `sys`. Kind: function.

```fortran
character(255) function get_hostname ()
```

**Purpose (source comment):** Get the hostname (computation node name)

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return: `get_hostname`. Declaration: `character(255) from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `ifport`.

<a id="routine-exists_directory-124"></a>
## `exists_directory`

Source: `source/libbsam/sys.f90:124` through line 135. Scope: `sys`. Kind: function.

```fortran
logical function exists_directory (dir)
```

**Purpose (source comment):** Return whether or not the directory exists.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `dir` | `character(*) :: dir` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `exists_directory`. Declaration: `logical from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-exists_file-139"></a>
## `exists_file`

Source: `source/libbsam/sys.f90:139` through line 146. Scope: `sys`. Kind: function.

```fortran
logical function exists_file (filename)
```

**Purpose (source comment):** Return whether or not the file exists.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `filename` | `character(*) :: filename` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `exists_file`. Declaration: `logical from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-pause_msg-151"></a>
## `pause_msg`

Source: `source/libbsam/sys.f90:151` through line 162. Scope: `sys`. Kind: subroutine.

```fortran
subroutine pause_msg (msg)
```

**Purpose (source comment):** Mimic PAUSE statement, which is unavailable in gfortran. This basic routine takes an optional string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `msg` | `character(*), optional :: msg` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-pause_int-166"></a>
## `pause_int`

Source: `source/libbsam/sys.f90:166` through line 174. Scope: `sys`. Kind: subroutine.

```fortran
subroutine pause_int (msg, val)
```

**Purpose (source comment):** This pause takes a string and an integer.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `msg` | `character(*) :: msg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `integer :: val` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-pause_real-178"></a>
## `pause_real`

Source: `source/libbsam/sys.f90:178` through line 186. Scope: `sys`. Kind: subroutine.

```fortran
subroutine pause_real (msg, val)
```

**Purpose (source comment):** This pause takes a string and a real.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `msg` | `character(*) :: msg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `real :: val` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-shell_cmd-202"></a>
## `shell_cmd`

Source: `source/libbsam/sys.f90:202` through line 245. Scope: `sys`. Kind: subroutine.

```fortran
subroutine shell_cmd (cmd, outstat, output)
```

**Purpose (source comment):** Wrapper to execute shell commands and check results. Note that while execute_command_line is the intrinsic (which requires null character char(0) ending of passed strings), it

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cmd` | `character(*) :: cmd` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `outstat` | `integer, optional :: outstat` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `output` | `character(*), optional :: output` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `ifport`.

<a id="routine-assert-250"></a>
## `assert`

Source: `source/libbsam/sys.f90:250` through line 260. Scope: `sys`. Kind: subroutine.

```fortran
subroutine assert(cond, message)
```

**Purpose (source comment):** Like a C++ assert. Aborts with message if condition is false, but only in debug mode. If not debug, assertion isn't executed.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cond` | `logical, intent(in) :: cond` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `message` | `character(*), intent(in) :: message` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-warn_msg-263"></a>
## `warn_msg`

Source: `source/libbsam/sys.f90:263` through line 266. Scope: `sys`. Kind: subroutine.

```fortran
subroutine warn_msg(message)
```

**Purpose (source comment):** Print warning message, but don't stop program execution.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `message` | `character(*), intent(in) :: message` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-warn_cond-270"></a>
## `warn_cond`

Source: `source/libbsam/sys.f90:270` through line 276. Scope: `sys`. Kind: subroutine.

```fortran
subroutine warn_cond(cond, message)
```

**Purpose (source comment):** Print warning message if condition is true, but don't stop program execution.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cond` | `logical, intent(in) :: cond` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `message` | `character(*), intent(in) :: message` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-error_msg-279"></a>
## `error_msg`

Source: `source/libbsam/sys.f90:279` through line 283. Scope: `sys`. Kind: subroutine.

```fortran
subroutine error_msg(message)
```

**Purpose (source comment):** Print error message and stop program execution.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `message` | `character(*), intent(in) :: message` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-error_cond-286"></a>
## `error_cond`

Source: `source/libbsam/sys.f90:286` through line 293. Scope: `sys`. Kind: subroutine.

```fortran
subroutine error_cond(cond, message)
```

**Purpose (source comment):** Print error message if condition is true and stop program execution.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cond` | `logical, intent(in) :: cond` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `message` | `character(*), intent(in) :: message` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
