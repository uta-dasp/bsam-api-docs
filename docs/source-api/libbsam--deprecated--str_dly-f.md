# `source/libbsam/deprecated/str_dly.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `07b908f2ccd012a154a23cdeee78f7a40c267662a112577a6e04ca3c7ffc3309`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_DLY](#routine-str_dly-13) | `external` | 13 |

<a id="routine-str_dly-13"></a>
## `STR_DLY`

Source: `source/libbsam/deprecated/str_dly.f:13` through line 90. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_DLY(structure_id)
```

**Purpose (source comment):** Print structure information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `INTEGER, INTENT(IN) :: structure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`, `structure_m`.
