# `source/libbsam/deprecated/mat_stf.f90`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `387c1319260ded1506cab90f6dd5e51da8414299d8c274ad44462114bf0e15a5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MAT_STF](#routine-mat_stf-42) | `mat_stiffness` | 42 |

<a id="routine-mat_stf-42"></a>
## `MAT_STF`

Source: `source/libbsam/deprecated/mat_stf.f90:42` through line 1444. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
subroutine MAT_STF(material_id, failure_id, B, S, e123)
```

**Purpose (curated from implementation):** Historical combined material stiffness/nonmechanical-strain/damage dispatcher, superseded by split current stiffness paths. Its optional e123 path assigns e123 even when absent, so the declared optional contract is not safely honored. Excluded from the active library source glob.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `material_id` | `integer, intent(in) :: material_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Legacy material-array index. (curated from implementation at the stated source location) |
| `failure_id` | `integer, intent(in) :: failure_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Legacy failure-criterion index. (curated from implementation at the stated source location) |
| `B` | `real(8), intent(inout) :: B(:,:)` | `inout` | `(:,:)` | required / not marked OPTIONAL | Local constitutive stiffness matrix, updated in place. (curated from implementation at the stated source location) |
| `S` | `real(8), intent(inout) :: S(:)` | `inout` | `(:)` | required / not marked OPTIONAL | Packed incoming thermal/damage/volume/moisture state, replaced with nonmechanical strain according to the material branch. (curated from implementation at the stated source location) |
| `e123` | `real(8), intent(inout), optional :: e123(:)` | `inout` | `(:)` | optional; see declaration | Optional strain vector carrying/outputting damage information; absence is not safe in the shown implementation. (curated from implementation at the stated source location) |

Direct `CALL` targets: `dspevd`, `FAI_CRT`, `MAT_FAI`, `MAT_STRNG`, `Pause`, `pause`, `usf_val`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
