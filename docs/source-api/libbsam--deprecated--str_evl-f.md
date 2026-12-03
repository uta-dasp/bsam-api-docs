# `source/libbsam/deprecated/str_evl.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `2190e280d754bd398c18cd21dc97bcdbc430c18c2c96eac4c2a2072c41ffb020`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_EVL](#routine-str_evl-13) | `external` | 13 |

<a id="routine-str_evl-13"></a>
## `STR_EVL`

Source: `source/libbsam/deprecated/str_evl.f:13` through line 87. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_EVL(FCOF,ifail_new,NFUN,run_option)
```

**Purpose (source comment):** Print damage modes and failure coefficients

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `FCOF` | `REAL(8), INTENT(INOUT) :: FCOF(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifail_new` | `INTEGER, INTENT(IN) :: ifail_new(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFUN` | `INTEGER, INTENT(IN) :: NFUN` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `run_option` | `INTEGER, INTENT(IN) :: run_option` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
