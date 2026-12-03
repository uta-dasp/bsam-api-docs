# `source/libbsam/deprecated/iap_nod.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `bfd26a0046ccef05a2b3e113ab65bd46cb09778265b3075ebd7163bdc3e1e88a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_NOD](#routine-iap_nod-31) | `external` | 31 |

<a id="routine-iap_nod-31"></a>
## `IAP_NOD`

Source: `source/libbsam/deprecated/iap_nod.f:31` through line 65. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_NOD(approx_id,     n_info,DNOD)
```

**Purpose (source comment):** Computes the number of degrees of freedom (parametric only).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_info` | `INTEGER :: n_info(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | (2:4) = (@bv{nz}, @bv{n0}, @bv{m20}) |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | (1:@bv{nz}+1) = z-spline endpoints, \n (@bv{nz}+2:@bv{nz}+@bv{n0}+2) = y-spline endpoints, \n (@bv{nz}+@bv{n0}+3:@bv{nz}+@bv{n0}+@bv{m20}+3) = x-spline endpoints |

Direct `USE` dependencies: `approx_m`.

Direct `CALL` targets: `SPL_NOD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
