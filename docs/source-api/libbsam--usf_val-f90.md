# `source/libbsam/usf_val.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `cd15099d45a005fab49a0977c3853f57a6ba4021c093863caa6318d215735ab1`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [USF_VAL](#routine-usf_val-10) | `external` | 10 |
| [USF_VAL3](#routine-usf_val3-120) | `external` | 120 |

<a id="routine-usf_val-10"></a>
## `USF_VAL`

Source: `source/libbsam/usf_val.f90:10` through line 111. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE USF_VAL(user_func_id, user_func_pt,user_func_val, user_func_dir)
```

**Purpose (curated from implementation):** Evaluate a numbered scalar user function and its first derivative; historical data splines clamp and may modify the supplied argument.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_id` | `INTEGER, INTENT(IN) :: user_func_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | One-based index in historical USER function array. (curated from implementation at the stated source location) |
| `user_func_pt` | `REAL(8) :: user_func_pt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Scalar function argument; may be overwritten by endpoint clamping. (curated from implementation at the stated source location) |
| `user_func_val` | `REAL(8), INTENT(OUT) :: user_func_val` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Returned scalar function value. (curated from implementation at the stated source location) |
| `user_func_dir` | `REAL(8), INTENT(OUT) :: user_func_dir` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Returned derivative with respect to argument. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `function_m`, `r_func_dir`, `r_func_pt`, `r_func_val`, `spline_fit_m`, `sys`.

Direct `CALL` targets: `PAUSE`, `USF_SPL_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-usf_val3-120"></a>
## `USF_VAL3`

Source: `source/libbsam/usf_val.f90:120` through line 168. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE USF_VAL3(user_func_id, user_func_pt,user_func_val, user_func_dir)
```

**Purpose (curated from implementation):** Evaluate a numbered vector space-curve spline, with endpoint clamping.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_id` | `INTEGER, INTENT(IN) :: user_func_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Numbered space-curve function ID, initialized through type201. (curated from implementation at the stated source location) |
| `user_func_pt` | `REAL(8) :: user_func_pt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Curve parameter, may be overwritten by clamping. (curated from implementation at the stated source location) |
| `user_func_val` | `REAL(8), INTENT(OUT) :: user_func_val(3)` | `OUT` | `(3)` | required / not marked OPTIONAL | Returned three coordinate/function values. (curated from implementation at the stated source location) |
| `user_func_dir` | `REAL(8), INTENT(OUT) :: user_func_dir(3)` | `OUT` | `(3)` | required / not marked OPTIONAL | Returned three derivatives with respect to parameter. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `function_m`, `r_func_dir`, `r_func_pt`, `r_func_val`, `spline_fit_m`.

Direct `CALL` targets: `USF_SPL_VAL3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
