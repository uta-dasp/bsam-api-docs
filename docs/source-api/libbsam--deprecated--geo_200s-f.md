# `source/libbsam/deprecated/geo_200s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `0157077f6744f3925416c41b9a119d7e64d830942ce43d4b9bc1f676fc9292d6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_200s](#routine-geo_200s-23) | `external` | 23 |

<a id="routine-geo_200s-23"></a>
## `GEO_200s`

Source: `source/libbsam/deprecated/geo_200s.f:23` through line 199. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_200s(geometry_id)
```

**Purpose (source comment):** Create trapezoidal geometries

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
