# `source/libbsam/deprecated/iap_mat.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `f930cc7b3f2656d5345e81f2a5bfb7c34656091346444bcefe6f76f2256c3e17`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_MAT](#routine-iap_mat-31) | `iap_mat_m` | 31 |

<a id="routine-iap_mat-31"></a>
## `IAP_MAT`

Source: `source/libbsam/deprecated/iap_mat.f:31` through line 84. Scope: `iap_mat_m`. Kind: subroutine.

```fortran
SUBROUTINE IAP_MAT(approx_id,                   n_info, nfunction, iap_vector)
```

**Purpose (source comment):** Create "iap_vector"

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_info` | `INTEGER :: n_info(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | = (1,0,0,0,0,0,0,0,nfunction,nfunction) (old spline stuff) |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Total # of functions |
| `iap_vector` | `INTEGER, DIMENSION(:), POINTER :: iap_vector` | `not declared` | `(:)` | required / not marked OPTIONAL | (1, 2, ...., nfunction) |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `fe_module`.

Direct `CALL` targets: `AllocMem1D`, `fe_prelim_size`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
