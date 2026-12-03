# `source/libbsam/con_fai.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `b9b689ea37ba2bafd134ec96013845be889b2e513a247637dbd8c9ce212ec14a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_FAI](#routine-con_fai-33) | `external` | 33 |

<a id="routine-con_fai-33"></a>
## `CON_FAI`

Source: `source/libbsam/con_fai.f90:33` through line 188. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_FAI(iflag,constit_id,S123, e123,FAI,statistical_weight,deltaT,moisture, fai_norm, fiber_volume, tau,d_tang)
```

**Purpose (curated from implementation):** Resolve material/failure IDs through a constitutive definition, evaluate its criterion, and rotate returned crack normals into global coordinates.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Evaluation control: -1 skips fresh MAT_FAI evaluation; other paths use supplied constitutive state. Some CDM paths interpret -2 specially. (curated from implementation at the stated source location) |
| `constit_id` | `INTEGER, INTENT(IN) :: constit_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Constitutive collection ID. (curated from implementation at the stated source location) |
| `S123` | `REAL(8), INTENT(IN) :: S123(6)` | `IN` | `(6)` | required / not marked OPTIONAL | Six stress components in material coordinates. (curated from implementation at the stated source location) |
| `e123` | `REAL(8), INTENT(IN) :: e123(6)` | `IN` | `(6)` | required / not marked OPTIONAL | Six strain/separation working components. (curated from implementation at the stated source location) |
| `FAI` | `REAL(8), INTENT(OUT) :: FAI(40)` | `OUT` | `(40)` | required / not marked OPTIONAL | Packed40-entry failure index/state vector. (curated from implementation at the stated source location) |
| `statistical_weight` | `REAL(8), INTENT(OUT) :: statistical_weight` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Multiplicative statistical weight, initialized to1. (curated from implementation at the stated source location) |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temperature difference for material property evaluation. (curated from implementation at the stated source location) |
| `moisture` | `real(8) :: moisture` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Moisture state for material property evaluation. (curated from implementation at the stated source location) |
| `fai_norm` | `real(8) :: fai_norm(3,2)` | `not declared` | `(3,2)` | required / not marked OPTIONAL | 3x2 crack-normal array transformed to global coordinates. (curated from implementation at the stated source location) |
| `fiber_volume` | `real(8), optional :: fiber_volume` | `not declared` | `scalar / see type` | optional; see declaration | Optional fiber volume fraction for lookup. (curated from implementation at the stated source location) |
| `tau` | `real(8), optional :: tau(3)` | `not declared` | `(3)` | optional; see declaration | Optional specialized three-component cohesive traction array. (curated from implementation at the stated source location) |
| `d_tang` | `real(8), optional :: d_tang(3,3)` | `not declared` | `(3,3)` | optional; see declaration | Optional specialized3x3 transformation/tangent array. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `constants_m`, `constit_m`, `failure_m`, `mat_failure`, `material_m`, `process_m`.

Direct `CALL` targets: `MAT_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
