# `source/libbsam/deprecated/str_msh.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `cd287395c81d37d5e50a4dc82e92e4a0ae7fc1eb429e0685639457af09cf01e4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_MSH](#routine-str_msh-11) | `external` | 11 |

<a id="routine-str_msh-11"></a>
## `STR_MSH`

Source: `source/libbsam/deprecated/str_msh.f:11` through line 135. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_MSH(structure_id,plane_id,     DNOD,     ICSS,JCSS,ICCS,JCCS )
```

**Purpose (source comment):** Create structure mesh

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `INTEGER, INTENT(IN) :: structure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `plane_id` | `INTEGER, INTENT(IN) :: plane_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICSS` | `INTEGER :: ICSS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCSS` | `INTEGER :: JCSS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICCS` | `INTEGER :: ICCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCCS` | `INTEGER :: JCCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `global_array_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `AllocMem2D`, `DeallocMem2D`, `SET_MAT`, `SET_MSH`, `STR_ORG`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
