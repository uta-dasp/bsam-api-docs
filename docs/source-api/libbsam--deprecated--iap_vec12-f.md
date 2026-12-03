# `source/libbsam/deprecated/iap_vec12.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `f4d64df96096dc79c0d1399e2f40b177ee87abb50107e958c833ed348d229bdd`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_VEC12](#routine-iap_vec12-20) | `iap_vec12_m` | 20 |

<a id="routine-iap_vec12-20"></a>
## `IAP_VEC12`

Source: `source/libbsam/deprecated/iap_vec12.f:20` through line 187. Scope: `iap_vec12_m`. Kind: subroutine.

```fortran
SUBROUTINE IAP_VEC12(approx_id,                     n_info, nfunction, iap_vector)
```

**Purpose (source comment):** Creates "iap_vector"

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_info` | `INTEGER :: n_info(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iap_vector` | `INTEGER, DIMENSION(:), POINTER :: iap_vector` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
