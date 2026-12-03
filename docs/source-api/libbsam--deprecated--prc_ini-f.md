# `source/libbsam/deprecated/prc_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `402b2e8daed0508ce1895781cf5a5dd7736e525a8a6df9f4617d9d44c937307b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [PRC_INI](#routine-prc_ini-39) | `external` | 39 |

<a id="routine-prc_ini-39"></a>
## `PRC_INI`

Source: `source/libbsam/deprecated/prc_ini.f:39` through line 212. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE PRC_INI(input_id)
```

**Purpose (source comment):** Get process parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `input_m`, `process_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `INP_BLOCK`, `parse_delim`, `PAUSE`, `PRC_CNT`, `str2num`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
