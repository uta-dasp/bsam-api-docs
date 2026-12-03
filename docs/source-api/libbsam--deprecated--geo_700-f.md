# `source/libbsam/deprecated/geo_700.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `a5606a841232003a1fe6316a83f2fc54b9219721461d534b516ab20d756726b4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_700](#routine-geo_700-24) | `external` | 24 |
| [GEO_700_SURFACE](#routine-geo_700_surface-159) | `external` | 159 |

<a id="routine-geo_700-24"></a>
## `GEO_700`

Source: `source/libbsam/deprecated/geo_700.f:24` through line 150. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_700(geometry_id)
```

**Purpose (source comment):** Create arbitrary curvilinear, spatial

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `function_m`, `geometry_m`.

Direct `CALL` targets: `GEO_700_SURFACE`, `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_700_surface-159"></a>
## `GEO_700_SURFACE`

Source: `source/libbsam/deprecated/geo_700.f:159` through line 258. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_700_SURFACE(geometry_id, surface, s,                           x,xd )
```

**Purpose (source comment):** Create arbitrary curvilinear, spatial

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `surface` | `INTEGER, INTENT(IN) :: surface` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `s` | `REAL(8) :: s(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `x` | `REAL(8) :: x(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | (local, global(3)) |
| `xd` | `REAL(8) :: XD(3,2)` | `not declared` | `(3,2)` | required / not marked OPTIONAL | (local, global(3)) |

Direct `USE` dependencies: `function_m`, `geometry_m`.

Direct `CALL` targets: `USF_VAL3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
