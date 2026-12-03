# `source/libbsam/transformation_matrices.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `0a86a159ac4f6e6a1ac173d5aff7413cd66421d4e7a18d559b2ff58442abd445`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [trans_mat](#routine-trans_mat-17) | `trans_utils` | 17 |

<a id="routine-trans_mat-17"></a>
## `trans_mat`

Source: `source/libbsam/transformation_matrices.f90:17` through line 74. Scope: `trans_utils`. Kind: function.

```fortran
function trans_mat(axis, angle_in, dims) result(t)
```

**Purpose (curated from implementation):** Construct an allocated rotation matrix that rotates basis vectors, the transpose of the corresponding change-of-basis matrix.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `axis` | `integer, intent(in) :: axis` | `in` | `scalar / see type` | required / not marked OPTIONAL | Integer coordinate axis about which to rotate. (curated from implementation at the stated source location) |
| `angle_in` | `real(8), intent(in) :: angle_in` | `in` | `scalar / see type` | required / not marked OPTIONAL | Rotation angle in degrees, converted internally to radians. (curated from implementation at the stated source location) |
| `dims` | `integer, intent(in) :: dims` | `in` | `scalar / see type` | required / not marked OPTIONAL | Dimension of the allocated square matrix; selected rotation cases require an appropriate dimension. (curated from implementation at the stated source location) |

Return: `t`. Declaration: `real(8), allocatable :: t(:,:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
