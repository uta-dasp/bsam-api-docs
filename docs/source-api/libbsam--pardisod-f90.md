# `source/libbsam/pardisoD.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `1a47640558897eb9c19eba25abbb45310c29b4e31aeaa4c0d187713ef761ab71`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [pardiso_i](#routine-pardiso_i-56) | `external` | 56 |

<a id="routine-pardiso_i-56"></a>
## `pardiso_i`

Source: `source/libbsam/pardisoD.f90:56` through line 254. Scope: `external`. Kind: subroutine.

```fortran
subroutine pardiso_i(n_eqn, n_nz, ia, ja, b, a, x, n_rhs,pardiso_control)
```

**Purpose (source comment):** Setup and call the MKL pardiso solver

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_eqn` | `integer :: n_eqn` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of equations in the linear system Ax = b  (A is n_eqn x n_eqn) |
| `n_nz` | `integer :: n_nz` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of entries in the coefficient matrix A |
| `ia` | `integer :: ia(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer for A (size is n_eqn+1) |
| `ja` | `integer :: ja(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index pointer for A (size is n_nz) |
| `b` | `real(8) :: b(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Right-hand side matrix (b is n_eqn x nhrs) |
| `a` | `real(8) :: a(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Value array for A corresponding to entries in @bp{ja} |
| `x` | `real(8) :: x(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Solution matrix (n_eqn x nhrs) |
| `n_rhs` | `integer :: n_rhs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of right-hand side vectors to solve for (typically 1 for us) |
| `pardiso_control` | `integer :: pardiso_control(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Array of flags for the four steps in the pardiso solver |

Direct `USE` dependencies: `file_io_m`, `mkl_service`, `solve_m`.

Direct `CALL` targets: `pardiso`, `TIMING`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
