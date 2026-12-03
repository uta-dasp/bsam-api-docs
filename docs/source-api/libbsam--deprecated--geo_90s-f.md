# `source/libbsam/deprecated/geo_90s.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `83813841456247248cb8588c34f635129d214dbbab1db2112f4e9e476253fb27`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_91](#routine-geo_91-10) | `external` | 10 |
| [GEO_92](#routine-geo_92-84) | `external` | 84 |
| [GEO_93](#routine-geo_93-143) | `external` | 143 |

<a id="routine-geo_91-10"></a>
## `GEO_91`

Source: `source/libbsam/deprecated/geo_90s.f:10` through line 74. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_91(geometry_id)
```

**Purpose (source comment):** Create cruciform geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_92-84"></a>
## `GEO_92`

Source: `source/libbsam/deprecated/geo_90s.f:84` through line 133. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_92(geometry_id)
```

**Purpose (source comment):** Create cruciform geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_93-143"></a>
## `GEO_93`

Source: `source/libbsam/deprecated/geo_90s.f:143` through line 192. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_93(geometry_id)
```

**Purpose (source comment):** Create cruciform geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.

Direct `CALL` targets: `GEO_INV`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
