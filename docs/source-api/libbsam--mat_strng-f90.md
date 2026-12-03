# `source/libbsam/mat_strng.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `78d118338b3dcbee258cc0f548270ca9d4e84342fb802db6fd2aeb757611e004`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 172 | `type is (stat_param)` |
| 177 | `type is (stat_table_param)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [mat_strng](#routine-mat_strng-75) | `mat_strength` | 75 |

<a id="routine-mat_strng-75"></a>
## `mat_strng`

Source: `source/libbsam/mat_strng.f90:75` through line 630. Scope: `mat_strength`. Kind: subroutine.

```fortran
recursive subroutine mat_strng(material_id, strength, deltaT, moisture, p_idx, fib_vol_fr)
```

**Purpose (curated from implementation):** Construct a criterion-specific packed 40-entry material strength/property vector, applying temperature/moisture/FVF lookups and integration-point statistics.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `material_id` | `integer, intent(in) :: material_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | ID in the legacy material collection, including pointers to new material arrays. (curated from implementation at the stated source location) |
| `strength` | `real(8) :: strength(40)` | `not declared` | `(40)` | required / not marked OPTIONAL | Packed in/out property vector. Incoming slot2 carries integration-point volume for some statistics; output slots depend on material and slot40 transports statistical multiplier. (curated from implementation at the stated source location) |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temperature change; material-specific cure/test temperatures can establish the lookup state. (curated from implementation at the stated source location) |
| `moisture` | `real(8) :: moisture` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Moisture state used for property lookup and swelling-related parameters. (curated from implementation at the stated source location) |
| `p_idx` | `integer, optional :: p_idx` | `not declared` | `scalar / see type` | optional; see declaration | Optional material integration-point index for statistical field lookup. (curated from implementation at the stated source location) |
| `fib_vol_fr` | `real(8), optional :: fib_vol_fr` | `not declared` | `scalar / see type` | optional; see declaration | Optional fiber volume fraction; local working default is0.6 when absent. (curated from implementation at the stated source location) |

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeallocMem1D`, `LGAMA`, `mat_strng`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
