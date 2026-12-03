# `source/libbsam/deprecated/lam_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `4dfeeb2d5ec545816dc126fa084a5cb1232889abe6f51b666f23dd250054ab47`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LAM_INI](#routine-lam_ini-15) | `external` | 15 |

<a id="routine-lam_ini-15"></a>
## `LAM_INI`

Source: `source/libbsam/deprecated/lam_ini.f:15` through line 253. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LAM_INI(input_id)
```

**Purpose (source comment):** Get laminate parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `input_m`, `laminate_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeallocMem2D`, `INP_BLOCK`, `LAM_GEN`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
