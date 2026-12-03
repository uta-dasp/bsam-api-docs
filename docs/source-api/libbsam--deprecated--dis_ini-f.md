# `source/libbsam/deprecated/dis_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `9e634f26b23a339298b6e20ef39614c1d19ec5fe06fe82adb950eb2a4a2ff596`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DIS_INI](#routine-dis_ini-51) | `external` | 51 |

<a id="routine-dis_ini-51"></a>
## `DIS_INI`

Source: `source/libbsam/deprecated/dis_ini.f:51` through line 118. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DIS_INI(input_id)
```

**Purpose (source comment):** Get discretization parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_m`, `file_io_m`, `input_m`.

Direct `CALL` targets: `AllocMem1D`, `INP_BLOCK`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
