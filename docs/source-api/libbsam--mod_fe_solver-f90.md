# `source/libbsam/mod_fe_solver.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7de85d8df6cea65f818dd151080b4a962cb07364eb7f39a831c29a8bf7cf0a7d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_solve2](#routine-fe_solve2-28) | `fe_solver` | 28 |
| [test_pardiso](#routine-test_pardiso-181) | `fe_solver` | 181 |

<a id="routine-fe_solve2-28"></a>
## `fe_solve2`

Source: `source/libbsam/mod_fe_solver.f90:28` through line 172. Scope: `fe_solver`. Kind: subroutine.

```fortran
subroutine fe_solve2(group)
```

**Purpose (curated from implementation):** Standalone FE-group PARDISO driver: copies group%stiff CSR storage and group%loads, performs symbolic/numeric/solve phases, writes group%disps, and releases solver memory. This testing-oriented helper is not the production IBN_DIS/root_solvers analysis driver.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Group holding an assembled stiffness matrix and compatible load/displacement arrays; disps is overwritten with the linear solution. (curated from implementation at the stated source location) |

Direct `CALL` targets: `pardiso`, `pardisoinit`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-test_pardiso-181"></a>
## `test_pardiso`

Source: `source/libbsam/mod_fe_solver.f90:181` through line 293. Scope: `fe_solver`. Kind: subroutine.

```fortran
subroutine test_pardiso()
```

**Purpose (source comment):** Test the MKL PARDISO solver

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `pardiso`, `pardisoinit`, `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
