# `source/libbsam/ufunction.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `a6590fb9de7a8601c09bc70a7ee82484e847f2599ed0c7e07148f3f0fbcc56a6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 14 | `type ufunction` |
| 28 | `generic :: assignment(=) => setup_ufunction_from_block` |
| 29 | `procedure :: setup_ufunction_from_block` |
| 33 | `generic :: get => get_uf_val` |
| 34 | `procedure :: get_uf_val` |
| 36 | `generic :: inv_get => get_uf_arg_from_der` |
| 37 | `procedure :: get_uf_arg_from_der` |
| 39 | `generic :: get_knots => get_uf_knots` |
| 40 | `procedure :: get_uf_knots` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `ufunction`

Declaration at line 14: `type ufunction`.

| Line | Member declaration | Source comment |
|---|---|---|
| 16 | `type(string) :: name` | Not documented. |
| 19 | `real(8), allocatable :: udata(:,:)` | Not documented. |
| 22 | `real(8), allocatable :: coeff(:,:)` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [setup_ufunction_from_block](#routine-setup_ufunction_from_block-46) | `class_ufunction` | 46 |
| [get_uf_val](#routine-get_uf_val-102) | `class_ufunction` | 102 |
| [get_uf_Knots](#routine-get_uf_knots-114) | `class_ufunction` | 114 |
| [get_uf_arg_from_der](#routine-get_uf_arg_from_der-133) | `class_ufunction` | 133 |
| [SPL_INTERPOLATION](#routine-spl_interpolation-157) | `class_ufunction` | 157 |
| [SPL_VAL](#routine-spl_val-281) | `class_ufunction` | 281 |
| [SPL_ARG_FOR_DERIV](#routine-spl_arg_for_deriv-349) | `class_ufunction` | 349 |

<a id="routine-setup_ufunction_from_block-46"></a>
## `setup_ufunction_from_block`

Source: `source/libbsam/ufunction.f90:46` through line 99. Scope: `class_ufunction`. Kind: subroutine.

```fortran
subroutine setup_ufunction_from_block(self, ufblock)
```

**Purpose (curated from implementation):** Clean a named UFUNCTIONS sub-block, extract its simple name and knots, and construct cubic coefficients for a two-column dataset.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class (ufunction) , intent (inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Named function object being initialized. (curated from implementation at the stated source location) |
| `ufblock` | `type (string_list), intent(in) :: ufblock` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list sub-block with name, optional leading * lines, knots and final*end. (curated from implementation at the stated source location) |

Direct `CALL` targets: `data_block%clean`, `SPL_INTERPOLATION`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-get_uf_val-102"></a>
## `get_uf_val`

Source: `source/libbsam/ufunction.f90:102` through line 112. Scope: `class_ufunction`. Kind: function.

```fortran
function get_uf_val(self, arg) result(val)
```

**Purpose (curated from implementation):** Return named cubic-spline value and first derivative, using SPL_VAL range handling.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(ufunction), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized named function object. (curated from implementation at the stated source location) |
| `arg` | `real(8), optional :: arg` | `not declared` | `scalar / see type` | optional; see declaration | Scalar argument; declared optional but must be supplied by this implementation. (curated from implementation at the stated source location) |

Return: `val`. Declaration: `real(8) :: val(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `SPL_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-get_uf_knots-114"></a>
## `get_uf_Knots`

Source: `source/libbsam/ufunction.f90:114` through line 130. Scope: `class_ufunction`. Kind: function.

```fortran
function get_uf_Knots(self, xy_data, dim) result(knots)
```

**Purpose (curated from implementation):** Expose a named function two-column knot array and return its row count.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(ufunction), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized named function object. (curated from implementation at the stated source location) |
| `xy_data` | `real(8), allocatable :: xy_data(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Caller output array receiving knot data; allocated inside when dim&lt;=0. (curated from implementation at the stated source location) |
| `dim` | `integer,intent(in) :: dim` | `in` | `scalar / see type` | required / not marked OPTIONAL | Nonpositive requests allocation; positive assumes output already allocated. (curated from implementation at the stated source location) |

Return: `knots`. Declaration: `Integer :: knots`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_uf_arg_from_der-133"></a>
## `get_uf_arg_from_der`

Source: `source/libbsam/ufunction.f90:133` through line 145. Scope: `class_ufunction`. Kind: function.

```fortran
function get_uf_arg_from_der(self, ph0, s1122, S12) result(val)
```

**Purpose (curated from implementation):** Solve the specialized nonlinear-shear inverse relation and return argument, value and derivative.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(ufunction), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized nonlinear shear spline. (curated from implementation at the stated source location) |
| `ph0` | `real(8), intent(in) :: ph0` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initial misalignment angle parameter in the equilibrium relation. (curated from implementation at the stated source location) |
| `s1122` | `real(8), intent(in) :: s1122` | `in` | `scalar / see type` | required / not marked OPTIONAL | Stress-difference coefficient multiplying angular/shear displacement in the inverse relation. (curated from implementation at the stated source location) |
| `S12` | `real(8), intent(in) :: S12` | `in` | `scalar / see type` | required / not marked OPTIONAL | In-plane shear stress term in the inverse relation. (curated from implementation at the stated source location) |

Return: `val`. Declaration: `real(8) :: val(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `SPL_ARG_FOR_DERIV`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-spl_interpolation-157"></a>
## `SPL_INTERPOLATION`

Source: `source/libbsam/ufunction.f90:157` through line 265. Scope: `class_ufunction`. Kind: subroutine.

```fortran
SUBROUTINE SPL_INTERPOLATION(num_int, xy_dat, coeff )
```

**Purpose (curated from implementation):** Construct cubic spline interpolation coefficients from scalar knots.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `num_int` | `INTEGER :: num_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of knot intervals, one fewer than knot count. (curated from implementation at the stated source location) |
| `xy_dat` | `REAL(8), DIMENSION(:,:), INTENT(IN) :: xy_dat` | `IN` | `(:,:)` | required / not marked OPTIONAL | Two-column knot array of argument and function value. (curated from implementation at the stated source location) |
| `coeff` | `real(8) :: coeff(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Returned per-interval cubic polynomial coefficients. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`.

Direct `CALL` targets: `AllocMem1D`, `DEAllocMem1D`, `PAUSE`, `tri_solve`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-spl_val-281"></a>
## `SPL_VAL`

Source: `source/libbsam/ufunction.f90:281` through line 333. Scope: `class_ufunction`. Kind: subroutine.

```fortran
SUBROUTINE SPL_VAL( user_func_pt, num_int, xy_data, coeff, vals)
```

**Purpose (curated from implementation):** Evaluate named cubic spline value and first derivative, with endpoint-tangent extension logic.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_pt` | `REAL(8), INTENT(IN) :: user_func_pt` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Real argument at which to evaluate. (curated from implementation at the stated source location) |
| `num_int` | `INTEGER :: num_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of intervals between knots. (curated from implementation at the stated source location) |
| `xy_data` | `real(8) :: xy_data(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Stored two-column knot data. (curated from implementation at the stated source location) |
| `coeff` | `real(8) :: coeff(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Per-interval cubic polynomial coefficients. (curated from implementation at the stated source location) |
| `vals` | `REAL(8), INTENT(OUT) :: Vals(2)` | `OUT` | `(2)` | required / not marked OPTIONAL | Returned pair(value, first derivative). (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `r_func_dir`, `r_func_val`.

<a id="routine-spl_arg_for_deriv-349"></a>
## `SPL_ARG_FOR_DERIV`

Source: `source/libbsam/ufunction.f90:349` through line 460. Scope: `class_ufunction`. Kind: subroutine.

```fortran
SUBROUTINE SPL_ARG_FOR_DERIV( ph0, s1122, S12, arg, val, deriv, num_int, xy_data, coeff)
```

**Purpose (curated from implementation):** Find the first spline interval satisfying a nonlinear shear value/tangent relation and solve it iteratively.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ph0` | `REAL(8), INTENT(IN) :: ph0` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Initial misalignment parameter. (curated from implementation at the stated source location) |
| `s1122` | `REAL(8), INTENT(IN) :: s1122` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Stress-difference coefficient in the linear side of the inverse relation. (curated from implementation at the stated source location) |
| `S12` | `REAL(8), INTENT(IN) :: S12` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Additive in-plane shear stress. (curated from implementation at the stated source location) |
| `arg` | `REAL(8), INTENT(OUT) :: arg` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Returned argument. (curated from implementation at the stated source location) |
| `val` | `REAL(8), INTENT(INOUT) :: val` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Returned function value/work variable. (curated from implementation at the stated source location) |
| `deriv` | `REAL(8), INTENT(INOUT) :: deriv` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Returned tangent/work value. (curated from implementation at the stated source location) |
| `num_int` | `INTEGER :: num_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of spline intervals. (curated from implementation at the stated source location) |
| `xy_data` | `real(8) :: xy_data(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Two-column knot data. (curated from implementation at the stated source location) |
| `coeff` | `real(8) :: coeff(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Cubic spline coefficients. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`.
