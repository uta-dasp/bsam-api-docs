# `source/libbsam/deprecated/geo_30s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `162368d55df2617147997fe5f58af6d24444ec0871dfd6d9a84092b419df32c4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_31_39](#routine-geo_31_39-52) | `external` | 52 |

<a id="routine-geo_31_39-52"></a>
## `GEO_31_39`

Source: `source/libbsam/deprecated/geo_30s.f:52` through line 444. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_31_39(geometry_id)
```

**Purpose (source comment):** Create arbitrary flat quadrilateral

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
