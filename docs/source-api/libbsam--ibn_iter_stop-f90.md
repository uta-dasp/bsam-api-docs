# `source/libbsam/ibn_iter_stop.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `2828ad890ccc9440a3bd76a355d623b84977641ed6e23fda3c31c9d482589ed5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_iter_stop](#routine-ibn_iter_stop-11) | `external` | 11 |

<a id="routine-ibn_iter_stop-11"></a>
## `IBN_iter_stop`

Source: `source/libbsam/ibn_iter_stop.f90:11` through line 39. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_iter_stop(iflag,Exit_flag)
```

**Purpose (source comment):** Record the exit_flag

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iflag` | `INTEGER :: iflag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Exit_flag` | `INTEGER :: exit_flag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.
