# `source/libbsam/ibn_mkrs.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `59c50fead776624db28b5e34ecf785e0b80aa2c6931de495b4473ce9668bf0af`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_MKRS](#routine-ibn_mkrs-25) | `external` | 25 |

<a id="routine-ibn_mkrs-25"></a>
## `IBN_MKRS`

Source: `source/libbsam/ibn_mkrs.f90:25` through line 47. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_MKRS(boundary_id, first_function,nequations)
```

**Purpose (curated from implementation):** Offset existing boundary function row markers by first_function-1 and set the trailing marker to total equation count.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER , INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Boundary owning the existing marker array. (curated from implementation at the stated source location) |
| `first_function` | `INTEGER , INTENT(IN) :: first_function` | `IN` | `scalar / see type` | required / not marked OPTIONAL | First global function/equation offset. (curated from implementation at the stated source location) |
| `nequations` | `INTEGER , INTENT(IN) :: nequations` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Total global equations stored as the final marker. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`.
