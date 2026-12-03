# `source/libbsam/deprecated/geo_80s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `bd5b61d5389ca3ca232052fafb77efe73ecc9452112aabeb274c85ac51406137`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_81](#routine-geo_81-10) | `external` | 10 |
| [GEO_82](#routine-geo_82-93) | `external` | 93 |
| [GEO_83](#routine-geo_83-180) | `external` | 180 |
| [GEO_84](#routine-geo_84-245) | `external` | 245 |

<a id="routine-geo_81-10"></a>
## `GEO_81`

Source: `source/libbsam/deprecated/geo_80s.f:10` through line 84. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_81(geometry_id)
```

**Purpose (source comment):** Create slanted geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_82-93"></a>
## `GEO_82`

Source: `source/libbsam/deprecated/geo_80s.f:93` through line 171. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_82(geometry_id)
```

**Purpose (source comment):** Create trapezoidal geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_83-180"></a>
## `GEO_83`

Source: `source/libbsam/deprecated/geo_80s.f:180` through line 236. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_83(geometry_id)
```

**Purpose (source comment):** Create slanted geometry on xz-plane

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_84-245"></a>
## `GEO_84`

Source: `source/libbsam/deprecated/geo_80s.f:245` through line 325. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_84(geometry_id)
```

**Purpose (source comment):** Create trapezoidal geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
