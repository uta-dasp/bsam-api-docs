# `source/libbsam/deprecated/mat_fai.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `f747ee183758904ea533c0dca993f4866bebcff079c5ea5f46652bb8ebdccf54`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MAT_FAI](#routine-mat_fai-41) | `MAT_FAI_m` | 41 |

<a id="routine-mat_fai-41"></a>
## `MAT_FAI`

Source: `source/libbsam/deprecated/mat_fai.f:41` through line 380. Scope: `MAT_FAI_m`. Kind: subroutine.

```fortran
RECURSIVE SUBROUTINE MAT_FAI(material_id, failure_id, s123, e123,     fai, statistical_weight, deltaT, moisture)
```

**Purpose (curated from implementation):** Evaluate a material-associated criterion after constructing its packed properties; heterogeneous/interpolated materials can recurse over phases or endpoint materials.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `material_id` | `INTEGER, INTENT(IN) :: material_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Material collection ID. (curated from implementation at the stated source location) |
| `failure_id` | `INTEGER, INTENT(IN) :: failure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Criterion collection ID; must resolve before FAI_CRT indexes its definition. (curated from implementation at the stated source location) |
| `s123` | `REAL(8), INTENT(IN) :: s123(6)` | `IN` | `(6)` | required / not marked OPTIONAL | Material-frame stress/traction working vector. (curated from implementation at the stated source location) |
| `e123` | `REAL(8), INTENT(IN) :: e123(6)` | `IN` | `(6)` | required / not marked OPTIONAL | Material-frame strain/separation working vector. (curated from implementation at the stated source location) |
| `fai` | `REAL(8), INTENT(OUT) :: FAI(20)` | `OUT` | `(20)` | required / not marked OPTIONAL | Packed 40-entry index/state vector; implementation reads incoming point ID/volume from slots19/20 despite output declaration. (curated from implementation at the stated source location) |
| `statistical_weight` | `REAL(8), optional :: statistical_weight` | `not declared` | `scalar / see type` | optional; see declaration | Optional multiplicative statistical weight result/work value. (curated from implementation at the stated source location) |
| `deltaT` | `real(8), optional :: deltaT` | `not declared` | `scalar / see type` | optional; see declaration | Optional temperature difference supplied to material properties; implementation attempts a zero fallback. (curated from implementation at the stated source location) |
| `moisture` | `real(8), optional :: moisture` | `not declared` | `scalar / see type` | optional; see declaration | Optional moisture supplied to material properties; implementation attempts a zero fallback. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `failure_m`, `file_io_m`, `material_m`, `process_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `FAI_CRT`, `MAT_FAI`, `MAT_STF`, `MAT_STRNG`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
