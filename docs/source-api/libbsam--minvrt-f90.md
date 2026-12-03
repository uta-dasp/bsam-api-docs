# `source/libbsam/minvrt.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `ce01707c353f79b6246231d5b48bb3173b3727a4f42f6d088b37488b4a5c6e04`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MINVRT](#routine-minvrt-11) | `external` | 11 |
| [tri_solve](#routine-tri_solve-77) | `tri_solve_m` | 77 |

<a id="routine-minvrt-11"></a>
## `MINVRT`

Source: `source/libbsam/minvrt.f90:11` through line 63. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MINVRT(A,C,NN)
```

**Purpose (source comment):** Not sure

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `A` | `real(8) :: A(NN, NN)` | `not declared` | `(NN, NN)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `C` | `real(8) :: C(NN,NN)` | `not declared` | `(NN,NN)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NN` | `integer :: NN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-tri_solve-77"></a>
## `tri_solve`

Source: `source/libbsam/minvrt.f90:77` through line 97. Scope: `tri_solve_m`. Kind: subroutine.

```fortran
SUBROUTINE tri_solve(a, d, c, b)
```

**Purpose (curated from implementation):** Attempt in-place tridiagonal elimination/back-substitution. The implementation truncates each elimination multiplier with INT(a(i+1)/d(i)), and reads d/b despite INTENT(OUT), so it is not a reliable general tridiagonal solver as written.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(8), DIMENSION(:), INTENT(IN) :: a` | `IN` | `(:)` | required / not marked OPTIONAL | Lower-diagonal storage; elementa(i+1) is used for rowi+1. (curated from implementation at the stated source location) |
| `d` | `REAL(8), DIMENSION(:), INTENT(OUT) :: d` | `OUT` | `(:)` | required / not marked OPTIONAL | Incoming main diagonal, overwritten during elimination despite output-only declaration. (curated from implementation at the stated source location) |
| `c` | `REAL(8), DIMENSION(:), INTENT(IN) :: c` | `IN` | `(:)` | required / not marked OPTIONAL | Upper-diagonal storage, withc(i) above the diagonal. (curated from implementation at the stated source location) |
| `b` | `REAL(8), DIMENSION(:), INTENT(OUT) :: b` | `OUT` | `(:)` | required / not marked OPTIONAL | Incoming right-hand side, overwritten by solution despite output-only declaration. (curated from implementation at the stated source location) |
