# `source/libbsam/deprecated/geo_600.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `3f57113018fe2e284879f823fd007ca82b90f04fc284c77f564972bc21b91559`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_600](#routine-geo_600-23) | `external` | 23 |
| [GEO_600_SURFACE](#routine-geo_600_surface-159) | `external` | 159 |

<a id="routine-geo_600-23"></a>
## `GEO_600`

Source: `source/libbsam/deprecated/geo_600.f:23` through line 149. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_600(geometry_id)
```

**Purpose (source comment):** Create arbitrary curvilinear, spatial

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `function_m`, `geometry_m`.

Direct `CALL` targets: `GEO_600_SURFACE`, `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_600_surface-159"></a>
## `GEO_600_SURFACE`

Source: `source/libbsam/deprecated/geo_600.f:159` through line 256. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_600_SURFACE(geometry_id, surface, s,                           x,xd )
```

**Purpose (source comment):** PURPOSE: service subroutine 2-D surface based on edge definition in 3-d space

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `surface` | `INTEGER, INTENT(IN) :: surface` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `s` | `REAL(8) :: s(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `x` | `REAL(8) :: x(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | (local, global(3)) |
| `xd` | `REAL(8) :: XD(3,2)` | `not declared` | `(3,2)` | required / not marked OPTIONAL | (local, global(3)) |

Direct `USE` dependencies: `function_m`, `geometry_m`.

Direct `CALL` targets: `USF_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
