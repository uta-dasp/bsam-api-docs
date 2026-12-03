# `source/libbsam/deprecated/iap_edg.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `dd24e6e7743e81da3a8ecb32886ab10b8ddb26c905db24652641c2c4fb54e597`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_EDG](#routine-iap_edg-10) | `external` | 10 |

<a id="routine-iap_edg-10"></a>
## `IAP_EDG`

Source: `source/libbsam/deprecated/iap_edg.f:10` through line 190. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_EDG(approx_id, face_id,     nf,ipoint,n_info)
```

**Purpose (source comment):** Provides DOF for edges

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `face_id` | `INTEGER, INTENT(IN) :: face_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nf` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `ipoint` | `INTEGER :: ipoint(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_info` | `INTEGER :: n_info(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `iap_mat_m`.

Direct `CALL` targets: `IAP_MATRIX`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
