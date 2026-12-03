# `source/libbsam/deprecated/geo_800.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `6c0532ca733b09405f7d0bf649a913ecb2949ffa8e82ea88b4f9304dd99f1722`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_800](#routine-geo_800-10) | `external` | 10 |

<a id="routine-geo_800-10"></a>
## `GEO_800`

Source: `source/libbsam/deprecated/geo_800.f:10` through line 107. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_800(geometry_id)
```

**Purpose (source comment):** Hyper geometric volume

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `constants_m`, `function_m`, `geometry_m`, `model_m`.

Direct `CALL` targets: `GEO_INV3`, `SPL_VAL_point`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
