# `source/libbsam/deprecated/spl_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `0dfa177a0670526a4fd4495e0a9621dec4c030fe8df97b68d888b1c892dca1cc`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_INI](#routine-spl_ini-43) | `external` | 43 |

<a id="routine-spl_ini-43"></a>
## `SPL_INI`

Source: `source/libbsam/deprecated/spl_ini.f:43` through line 120. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_INI(input_id)
```

**Purpose (source comment):** Get spline parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `input_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `INP_BLOCK`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
