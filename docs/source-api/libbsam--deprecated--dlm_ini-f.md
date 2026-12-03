# `source/libbsam/deprecated/dlm_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `e85acbfa57865f99220914a896383296e84aa92715573c104549f296213d585e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DLM_INI](#routine-dlm_ini-18) | `external` | 18 |

<a id="routine-dlm_ini-18"></a>
## `DLM_INI`

Source: `source/libbsam/deprecated/dlm_ini.f:18` through line 111. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DLM_INI(input_id)
```

**Purpose (source comment):** Get delamination parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `delam_m`, `file_io_m`, `input_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `INP_BLOCK`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
