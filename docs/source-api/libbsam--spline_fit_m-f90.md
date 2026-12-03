# `source/libbsam/spline_fit_m.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `577d941872356861b8bad7af8cf97dff7e605e298bd45c337adeba13fddd3ace`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 15 | `TYPE input_func_t` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `input_func_t`

Declaration at line 15: `TYPE input_func_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 16 | `INTEGER :: type` | Not documented. |
| 17 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 18 | `REAL(8),DIMENSION(:), POINTER :: x_pts, y_pts,y1_pts,y2_pts,y3_pts` | Not documented. |
| 19 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 20 | `REAL(8), DIMENSION(:), POINTER :: rang` | Not documented. |
| 21 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 22 | `TYPE(sparse_matrix_t) :: sp_matrix` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [USF_SPL_INT](#routine-usf_spl_int-102) | `spline_fit_m` | 102 |
| [USF_SPL_VAL](#routine-usf_spl_val-213) | `spline_fit_m` | 213 |
| [USF_SPL_VAL3](#routine-usf_spl_val3-259) | `spline_fit_m` | 259 |

<a id="routine-usf_spl_int-102"></a>
## `USF_SPL_INT`

Source: `source/libbsam/spline_fit_m.f90:102` through line 196. Scope: `spline_fit_m`. Kind: subroutine.

```fortran
SUBROUTINE USF_SPL_INT(x_dat, y_dat, shift)
```

**Purpose (source comment):** Calculate spline coefficients for a user function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `x_dat` | `REAL(8), DIMENSION(:), INTENT(IN) :: x_dat` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `y_dat` | `REAL(8), DIMENSION(:), INTENT(IN) :: y_dat` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shift` | `INTEGER :: shift` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocMem1D`, `DEAllocMem1D`, `PAUSE`, `tri_solve`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-usf_spl_val-213"></a>
## `USF_SPL_VAL`

Source: `source/libbsam/spline_fit_m.f90:213` through line 250. Scope: `spline_fit_m`. Kind: subroutine.

```fortran
SUBROUTINE USF_SPL_VAL(user_func_id, user_func_pt,user_func_val, user_func_dir)
```

**Purpose (source comment):** Return value and derivative of a user function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_id` | `INTEGER, INTENT(IN) :: user_func_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `user_func_pt` | `REAL(8), INTENT(IN) :: user_func_pt` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `user_func_val` | `REAL(8), INTENT(OUT) :: user_func_val` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `user_func_dir` | `REAL(8), INTENT(OUT) :: user_func_dir` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `r_func_dir`, `r_func_dir2`, `r_func_val`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-usf_spl_val3-259"></a>
## `USF_SPL_VAL3`

Source: `source/libbsam/spline_fit_m.f90:259` through line 296. Scope: `spline_fit_m`. Kind: subroutine.

```fortran
SUBROUTINE USF_SPL_VAL3(user_func_id, user_func_pt, user_func_val, user_func_dir)
```

**Purpose (source comment):** Curve

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_id` | `INTEGER, INTENT(IN) :: user_func_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `user_func_pt` | `REAL(8), INTENT(IN) :: user_func_pt` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `user_func_val` | `REAL(8), INTENT(OUT) :: user_func_val(3)` | `OUT` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `user_func_dir` | `REAL(8), INTENT(OUT) :: user_func_dir(3)` | `OUT` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `r_func_dir`, `r_func_dir2`, `r_func_val`.
