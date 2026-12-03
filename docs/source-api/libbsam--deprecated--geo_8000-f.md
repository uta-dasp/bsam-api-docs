# `source/libbsam/deprecated/geo_8000.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `296a1d8f763ad575f0750fa6473c2a7d36a8375b4432e3fba131a096276bdc40`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_8000](#routine-geo_8000-15) | `external` | 15 |

<a id="routine-geo_8000-15"></a>
## `GEO_8000`

Source: `source/libbsam/deprecated/geo_8000.f:15` through line 46. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_8000(geometry_id)
```

**Purpose (source comment):** Create derivative surface geometries

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_SRF`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
