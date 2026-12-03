# `source/libbsam/deprecated/geo_800_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `019ebd337d74d96272a3269f5caf8e1b6132dd1607881801400794ba698aa1b0`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_800_ini](#routine-geo_800_ini-11) | `external` | 11 |

<a id="routine-geo_800_ini-11"></a>
## `GEO_800_ini`

Source: `source/libbsam/deprecated/geo_800_ini.f:11` through line 59. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_800_ini(geometry_id)
```

**Purpose (source comment):** Hyper geometric volume

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geometry_id` | `INTEGER, INTENT(IN) :: geometry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `constants_m`, `function_m`, `geometry_m`, `model_m`, `SPL_VAL_INI_m`.

Direct `CALL` targets: `IAP_MATRIX`, `SPL_VAL_INI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
