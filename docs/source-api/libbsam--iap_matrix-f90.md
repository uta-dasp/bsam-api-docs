# `source/libbsam/iap_matrix.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `786747eed5c0b7c8601574e0d3d9a29ee7095843c2759bd3d544358ce11c2bc3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_MATRIX](#routine-iap_matrix-32) | `external` | 32 |

<a id="routine-iap_matrix-32"></a>
## `IAP_MATRIX`

Source: `source/libbsam/iap_matrix.f90:32` through line 79. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_MATRIX(approx_id)
```

**Purpose (source comment):** Creates "iap_matr" - approximation function matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `crack_m`, `fe_module`, `FE_twins`, `sparse_matrix_m`.
