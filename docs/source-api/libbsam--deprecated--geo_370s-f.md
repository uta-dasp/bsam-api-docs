# `source/libbsam/deprecated/geo_370s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `93689c333fd81badb3c6051f475c6ead6c31cb505c080d4cd58a1da722fa097c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_370s](#routine-geo_370s-24) | `external` | 24 |

<a id="routine-geo_370s-24"></a>
## `GEO_370s`

Source: `source/libbsam/deprecated/geo_370s.f:24` through line 65. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_370s(geometry_id)
```

**Purpose (source comment):** Create annular sectors

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_200s`, `GEO_270s`, `GEO_72_79`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
