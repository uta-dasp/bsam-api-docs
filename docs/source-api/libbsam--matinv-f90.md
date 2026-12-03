# `source/libbsam/matinv.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `2f3a3cce39a38562c5197390a580b2bb3fe80bd98ee0072f26777eb65696534b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [matinv](#routine-matinv-23) | `matinv_m` | 23 |

<a id="routine-matinv-23"></a>
## `matinv`

Source: `source/libbsam/matinv.f90:23` through line 77. Scope: `matinv_m`. Kind: subroutine.

```fortran
SUBROUTINE matinv(a)
```

**Purpose (source comment):** Matrix inverse ?

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(DP), DIMENSION(:,:), INTENT(INOUT) :: a` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `iso_fortran_env`, `nrutil`, `sys`.

Direct `CALL` targets: `error`, `swap`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
