# `source/libbsam/deprecated/geo_70s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `46778871baaead6e037a380d5785e56303fc66d38bf3f42344cef694cb0dc35c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_72_79](#routine-geo_72_79-24) | `external` | 24 |

<a id="routine-geo_72_79-24"></a>
## `GEO_72_79`

Source: `source/libbsam/deprecated/geo_70s.f:24` through line 114. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_72_79(geometry_id)
```

**Purpose (source comment):** Create annular sectors

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
