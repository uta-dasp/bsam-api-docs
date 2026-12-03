# `source/libbsam/deprecated/geo_100s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `038a2d62f5b1be8afd4357768ba3b49709132012272276f729891bd8127ca357`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_101](#routine-geo_101-17) | `external` | 17 |
| [GEO_102](#routine-geo_102-253) | `external` | 253 |
| [GEO_103](#routine-geo_103-405) | `external` | 405 |
| [GEO_104](#routine-geo_104-482) | `external` | 482 |
| [GEO_105](#routine-geo_105-660) | `external` | 660 |
| [GEO_106](#routine-geo_106-792) | `external` | 792 |

<a id="routine-geo_101-17"></a>
## `GEO_101`

Source: `source/libbsam/deprecated/geo_100s.f:17` through line 244. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_101(geometry_id)
```

**Purpose (source comment):** Create plain-woven geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_102-253"></a>
## `GEO_102`

Source: `source/libbsam/deprecated/geo_100s.f:253` through line 396. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_102(geometry_id)
```

**Purpose (source comment):** Create model woven geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_103-405"></a>
## `GEO_103`

Source: `source/libbsam/deprecated/geo_100s.f:405` through line 472. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_103(geometry_id)
```

**Purpose (source comment):** Create cruciform geometry for model woven laminate

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_104-482"></a>
## `GEO_104`

Source: `source/libbsam/deprecated/geo_100s.f:482` through line 651. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_104(geometry_id)
```

**Purpose (source comment):** Create model woven geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_105-660"></a>
## `GEO_105`

Source: `source/libbsam/deprecated/geo_100s.f:660` through line 783. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_105(geometry_id)
```

**Purpose (source comment):** Create flat model woven geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_106-792"></a>
## `GEO_106`

Source: `source/libbsam/deprecated/geo_100s.f:792` through line 961. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_106(geometry_id)
```

**Purpose (source comment):** Create auxiliary model woven geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
