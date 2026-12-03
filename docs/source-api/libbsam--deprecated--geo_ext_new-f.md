# `source/libbsam/deprecated/geo_ext_new.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `1d2327c03f7148025523840fb26f55c64aa9ee8658e46657d79cc5c0ed82d43d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_EXT](#routine-geo_ext-44) | `external` | 44 |

<a id="routine-geo_ext-44"></a>
## `GEO_EXT`

Source: `source/libbsam/deprecated/geo_ext_new.f:44` through line 223. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_EXT(geometry_id)
```

**Purpose (source comment):** Extend geometry definition beyond cluster.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `geometry_m`.

Direct `CALL` targets: `GEO_DIR`, `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
