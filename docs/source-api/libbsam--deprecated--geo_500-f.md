# `source/libbsam/deprecated/geo_500.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `db1a91e82e1028790047d68687e4445d7c641eef8686328ce0e9cc23078eeefb`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_500](#routine-geo_500-23) | `external` | 23 |

<a id="routine-geo_500-23"></a>
## `GEO_500`

Source: `source/libbsam/deprecated/geo_500.f:23` through line 133. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_500(geometry_id)
```

**Purpose (source comment):** Create arbitrary curvilinear, flat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `function_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`, `USF_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
