# `source/libbsam/mat_fai.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `12ef71f2323812e7f945108685e44a162c2d805aaa510a8808e29d832fd35a0b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [mat_fai](#routine-mat_fai-50) | `mat_failure` | 50 |

<a id="routine-mat_fai-50"></a>
## `mat_fai`

Source: `source/libbsam/mat_fai.f90:50` through line 277. Scope: `mat_failure`. Kind: subroutine.

```fortran
recursive subroutine mat_fai(material_id, failure_id, s123, e123, fai, fai_norm, statistical_weight, deltaT, moisture, fiber_volume, tau,D_tang)
```

**Purpose (curated from implementation):** Evaluate a material-associated criterion after constructing its packed properties; heterogeneous/interpolated materials can recurse over phases or endpoint materials.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `material_id` | `integer, intent(in) :: material_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Material collection ID. (curated from implementation at the stated source location) |
| `failure_id` | `integer, intent(in) :: failure_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Criterion collection ID; must resolve before FAI_CRT indexes its definition. (curated from implementation at the stated source location) |
| `s123` | `real(8), intent(in) :: s123(:)` | `in` | `(:)` | required / not marked OPTIONAL | Material-frame stress/traction working vector. (curated from implementation at the stated source location) |
| `e123` | `real(8), intent(in) :: e123(:)` | `in` | `(:)` | required / not marked OPTIONAL | Material-frame strain/separation working vector. (curated from implementation at the stated source location) |
| `fai` | `real(8), intent(out) :: fai(40)` | `out` | `(40)` | required / not marked OPTIONAL | Packed 40-entry index/state vector; implementation reads incoming point ID/volume from slots19/20 despite output declaration. (curated from implementation at the stated source location) |
| `fai_norm` | `real(8) :: fai_norm(3,2)` | `not declared` | `(3,2)` | required / not marked OPTIONAL | Two material-frame crack-normal vectors, array shape3x2. (curated from implementation at the stated source location) |
| `statistical_weight` | `real(8), optional :: statistical_weight` | `not declared` | `scalar / see type` | optional; see declaration | Optional multiplicative statistical weight result/work value. (curated from implementation at the stated source location) |
| `deltaT` | `real(8), optional :: deltaT` | `not declared` | `scalar / see type` | optional; see declaration | Optional temperature difference supplied to material properties; implementation attempts a zero fallback. (curated from implementation at the stated source location) |
| `moisture` | `real(8), optional :: moisture` | `not declared` | `scalar / see type` | optional; see declaration | Optional moisture supplied to material properties; implementation attempts a zero fallback. (curated from implementation at the stated source location) |
| `fiber_volume` | `real(8), optional :: fiber_volume` | `not declared` | `scalar / see type` | optional; see declaration | Optional fiber volume fraction passed to property lookup. (curated from implementation at the stated source location) |
| `tau` | `real(8), optional :: tau(3)` | `not declared` | `(3)` | optional; see declaration | Optional three-component traction work/result array for specialized cohesive laws. (curated from implementation at the stated source location) |
| `D_tang` | `real(8), optional :: D_tang(3,3)` | `not declared` | `(3,3)` | optional; see declaration | Optional3x3 transformation/tangent work array used by specialized cohesive laws. (curated from implementation at the stated source location) |

Direct `CALL` targets: `AllocMem1D`, `FAI_CRT`, `MAT_FAI`, `MAT_STRNG`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
