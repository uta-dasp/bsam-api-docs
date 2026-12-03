# `source/libbsam/deprecated/geo_srf.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `9bfbf952e8c30da831d27e263ddfc7e6e286b492e5593ed6065eee0490d26d7b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_SRF](#routine-geo_srf-27) | `external` | 27 |

<a id="routine-geo_srf-27"></a>
## `GEO_SRF`

Source: `source/libbsam/deprecated/geo_srf.f:27` through line 115. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_SRF(geometry_id, nside)
```

**Purpose (source comment):** Calculate surface parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nside` | `INTEGER, INTENT(IN) :: nside` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Given side of the cluster |

Direct `USE` dependencies: `geometry_m`.

Direct `CALL` targets: `GEO_ext`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
