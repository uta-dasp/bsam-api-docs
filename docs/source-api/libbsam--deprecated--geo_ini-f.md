# `source/libbsam/deprecated/geo_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `3584805984efb8dfbf28bace9e2058ab14883aab527190bb7f2ea2a3d5c3dba5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_INI](#routine-geo_ini-72) | `external` | 72 |

<a id="routine-geo_ini-72"></a>
## `GEO_INI`

Source: `source/libbsam/deprecated/geo_ini.f:72` through line 146. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_INI(input_id)
```

**Purpose (source comment):** Get geometry parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `geometry_m`, `input_m`.

Direct `CALL` targets: `AllocMem2D`, `INP_BLOCK`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
