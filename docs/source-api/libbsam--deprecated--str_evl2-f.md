# `source/libbsam/deprecated/str_evl2.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7f69a7c609a91261a7578cf5f0c540e5c5a81b3e21c3da3ca62b097ba66ea9bf`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_EVL2](#routine-str_evl2-13) | `external` | 13 |

<a id="routine-str_evl2-13"></a>
## `STR_EVL2`

Source: `source/libbsam/deprecated/str_evl2.f:13` through line 105. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_EVL2(istep, ncluster, numelSum)
```

**Purpose (source comment):** Print damage modes and failure coefficients

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `istep` | `INTEGER, INTENT(IN) :: istep` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncluster` | `INTEGER, INTENT(IN) :: ncluster` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numelSum` | `INTEGER, INTENT(IN) :: numelSum` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `damage_m`, `file_io_m`.

Direct `CALL` targets: `AllocMem2D`, `DeallocMem2D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
