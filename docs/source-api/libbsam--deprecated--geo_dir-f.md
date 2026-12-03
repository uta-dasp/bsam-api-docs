# `source/libbsam/deprecated/geo_dir.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `8be01f86487725234df6909be003858deb857bc9a52a9ac82bcea003baab5bd7`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_DIR](#routine-geo_dir-16) | `external` | 16 |
| [GEO_1](#routine-geo_1-59) | `external` | 59 |

<a id="routine-geo_dir-16"></a>
## `GEO_DIR`

Source: `source/libbsam/deprecated/geo_dir.f:16` through line 38. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_DIR(geometry_id)
```

**Purpose (source comment):** Directory of geometries

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | \n ======================================================================= |

Direct `USE` dependencies: `geometry_m`.

Direct `CALL` targets: `GEO_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-geo_1-59"></a>
## `GEO_1`

Source: `source/libbsam/deprecated/geo_dir.f:59` through line 80. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_1(geometry_id)
```

**Purpose (source comment):** Flat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | \n |

Direct `USE` dependencies: `geometry_m`.

Direct `CALL` targets: `GEO_INV`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
