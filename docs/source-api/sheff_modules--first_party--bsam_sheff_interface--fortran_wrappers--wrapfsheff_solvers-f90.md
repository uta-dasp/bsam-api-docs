# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_solvers.f90`

Language: Fortran. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `3b8c750ec94c61a19276a87da4107868f778cae8af201b2bf0b9799feff61ed7`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 19 | `type, bind(C) :: SHE_SHROUD_capsule_data` |
| 25 | `type, bind(C) :: SHE_SHROUD_array` |
| 41 | `interface` |
| 109 | `interface` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `SHE_SHROUD_capsule_data`

Declaration at line 19: `type, bind(C) :: SHE_SHROUD_capsule_data`.

| Line | Member declaration | Source comment |
|---|---|---|
| 20 | `type(C_PTR) :: addr = C_NULL_PTR` | address of C++ memory |
| 21 | `integer(C_INT) :: idtor = 0` | index of destructor |

### `SHE_SHROUD_array`

Declaration at line 25: `type, bind(C) :: SHE_SHROUD_array`.

| Line | Member declaration | Source comment |
|---|---|---|
| 27 | `type(SHE_SHROUD_capsule_data) :: cxx` | Not documented. |
| 29 | `type(C_PTR) :: base_addr = C_NULL_PTR` | Not documented. |
| 31 | `integer(C_INT) :: type` | Not documented. |
| 33 | `integer(C_SIZE_T) :: elem_len = 0_C_SIZE_T` | Not documented. |
| 35 | `integer(C_SIZE_T) :: size = 0_C_SIZE_T` | Not documented. |
| 37 | `integer(C_INT) :: rank = -1` | Not documented. |
| 38 | `integer(C_LONG) :: shape(7) = 0` | Not documented. |

## Fortran interface declarations

These declare external callable contracts, including C interoperability. They are declarations, not additional implementation definitions.

### `c_solve_bufferify` at line 43

```fortran
subroutine c_solve_bufferify(backend, SHT_backend_len, solver,                 SHT_solver_len, pc, SHT_pc_len, rel_tolerance,                 max_iterations, petsc_opts, SHT_petsc_opts_len,                 debug_opts, SHT_debug_opts_len, n_rows,                 csr_row_start_indices, csr_col_indices,                 csr_coefficients, rhs_vector, SHT_solution_vector_cdesc)                 bind(C, name="SHE_solvers_solve_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `backend` | `character(kind=C_CHAR), intent(IN) :: backend(*)` | `IN` |
| `SHT_backend_len` | `integer(C_INT), value, intent(IN) :: SHT_backend_len` | `IN` |
| `solver` | `character(kind=C_CHAR), intent(IN) :: solver(*)` | `IN` |
| `SHT_solver_len` | `integer(C_INT), value, intent(IN) :: SHT_solver_len` | `IN` |
| `pc` | `character(kind=C_CHAR), intent(IN) :: pc(*)` | `IN` |
| `SHT_pc_len` | `integer(C_INT), value, intent(IN) :: SHT_pc_len` | `IN` |
| `rel_tolerance` | `real(C_DOUBLE), intent(IN) :: rel_tolerance` | `IN` |
| `max_iterations` | `integer(C_INT), intent(IN) :: max_iterations` | `IN` |
| `petsc_opts` | `character(kind=C_CHAR), intent(IN) :: petsc_opts(*)` | `IN` |
| `SHT_petsc_opts_len` | `integer(C_INT), value, intent(IN) :: SHT_petsc_opts_len` | `IN` |
| `debug_opts` | `character(kind=C_CHAR), intent(IN) :: debug_opts(*)` | `IN` |
| `SHT_debug_opts_len` | `integer(C_INT), value, intent(IN) :: SHT_debug_opts_len` | `IN` |
| `n_rows` | `integer(C_INT), value, intent(IN) :: n_rows` | `IN` |
| `csr_row_start_indices` | `integer(C_INT), intent(IN) :: csr_row_start_indices` | `IN` |
| `csr_col_indices` | `integer(C_INT), intent(IN) :: csr_col_indices` | `IN` |
| `csr_coefficients` | `real(C_DOUBLE), intent(IN) :: csr_coefficients` | `IN` |
| `rhs_vector` | `real(C_DOUBLE), intent(IN) :: rhs_vector` | `IN` |
| `SHT_solution_vector_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_solution_vector_cdesc` | `OUT` |

### `c_solve_non_root` at line 73

```fortran
subroutine c_solve_non_root(backend, solver, pc, rel_tolerance,                 max_iterations, petsc_opts, debug_opts)                 bind(C, name="SHE_solvers_solve_non_root")
```

| Argument | Declaration | Intent |
|---|---|---|
| `backend` | `character(kind=C_CHAR), intent(IN) :: backend(*)` | `IN` |
| `solver` | `character(kind=C_CHAR), intent(IN) :: solver(*)` | `IN` |
| `pc` | `character(kind=C_CHAR), intent(IN) :: pc(*)` | `IN` |
| `rel_tolerance` | `real(C_DOUBLE), intent(IN) :: rel_tolerance` | `IN` |
| `max_iterations` | `integer(C_INT), intent(IN) :: max_iterations` | `IN` |
| `petsc_opts` | `character(kind=C_CHAR), intent(IN) :: petsc_opts(*)` | `IN` |
| `debug_opts` | `character(kind=C_CHAR), intent(IN) :: debug_opts(*)` | `IN` |

### `c_solve_non_root_bufferify` at line 87

```fortran
subroutine c_solve_non_root_bufferify(backend, SHT_backend_len,                 solver, SHT_solver_len, pc, SHT_pc_len, rel_tolerance,                 max_iterations, petsc_opts, SHT_petsc_opts_len,                 debug_opts, SHT_debug_opts_len)                 bind(C, name="SHE_solvers_solve_non_root_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `backend` | `character(kind=C_CHAR), intent(IN) :: backend(*)` | `IN` |
| `SHT_backend_len` | `integer(C_INT), value, intent(IN) :: SHT_backend_len` | `IN` |
| `solver` | `character(kind=C_CHAR), intent(IN) :: solver(*)` | `IN` |
| `SHT_solver_len` | `integer(C_INT), value, intent(IN) :: SHT_solver_len` | `IN` |
| `pc` | `character(kind=C_CHAR), intent(IN) :: pc(*)` | `IN` |
| `SHT_pc_len` | `integer(C_INT), value, intent(IN) :: SHT_pc_len` | `IN` |
| `rel_tolerance` | `real(C_DOUBLE), intent(IN) :: rel_tolerance` | `IN` |
| `max_iterations` | `integer(C_INT), intent(IN) :: max_iterations` | `IN` |
| `petsc_opts` | `character(kind=C_CHAR), intent(IN) :: petsc_opts(*)` | `IN` |
| `SHT_petsc_opts_len` | `integer(C_INT), value, intent(IN) :: SHT_petsc_opts_len` | `IN` |
| `debug_opts` | `character(kind=C_CHAR), intent(IN) :: debug_opts(*)` | `IN` |
| `SHT_debug_opts_len` | `integer(C_INT), value, intent(IN) :: SHT_debug_opts_len` | `IN` |

### `SHE_SHROUD_copy_array` at line 112

```fortran
subroutine SHE_SHROUD_copy_array(context, c_var, c_var_size)             bind(C, name="SHE_ShroudCopyArray")
```

| Argument | Declaration | Intent |
|---|---|---|
| `context` | `type(SHE_SHROUD_array), intent(IN) :: context` | `IN` |
| `c_var` | `type(C_PTR), intent(IN), value :: c_var` | `IN` |
| `c_var_size` | `integer(C_SIZE_T), value :: c_var_size` | `not declared` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [solve](#routine-solve-127) | `sheff_solvers_mod` | 127 |
| [solve_non_root](#routine-solve_non_root-169) | `sheff_solvers_mod` | 169 |

<a id="routine-solve-127"></a>
## `solve`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_solvers.f90:127` through line 167. Scope: `sheff_solvers_mod`. Kind: subroutine.

```fortran
subroutine solve(backend, solver, pc, rel_tolerance, max_iterations,             petsc_opts, debug_opts, n_rows, csr_row_start_indices,             csr_col_indices, csr_coefficients, rhs_vector,             solution_vector)
```

**Purpose (curated from implementation):** Root-rank SHEFF linear-solver wrapper: send configuration strings and contiguous CSR/RHS buffers to C++, allocate the returned solution vector, and copy/free its temporary C++ storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `character(len=*), intent(IN) :: backend` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Configured linear-algebra backend string interpreted by SHEFF, such as linked MKL/PETSc support. (curated from implementation at the stated source location) |
| `solver` | `character(len=*), intent(IN) :: solver` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Solver name interpreted by the selected backend. (curated from implementation at the stated source location) |
| `pc` | `character(len=*), intent(IN) :: pc` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Preconditioner name interpreted by the backend. (curated from implementation at the stated source location) |
| `rel_tolerance` | `real(C_DOUBLE), intent(IN) :: rel_tolerance` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Dimensionless relative linear-solver tolerance. (curated from implementation at the stated source location) |
| `max_iterations` | `integer(C_INT), intent(IN) :: max_iterations` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Integer iteration limit passed to the backend. (curated from implementation at the stated source location) |
| `petsc_opts` | `character(len=*), intent(IN) :: petsc_opts` | `IN` | `scalar / see type` | required / not marked OPTIONAL | PETSc options string forwarded to the backend parser. (curated from implementation at the stated source location) |
| `debug_opts` | `character(len=*), intent(IN) :: debug_opts` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Debug options string forwarded to the solver implementation. (curated from implementation at the stated source location) |
| `n_rows` | `integer(C_INT), value, intent(IN) :: n_rows` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of linear equations. (curated from implementation at the stated source location) |
| `csr_row_start_indices` | `integer(C_INT), intent(IN) :: csr_row_start_indices` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Address of first element of contiguous one-based row starts, actual length n_rows+1 despite scalar Fortran declaration. (curated from implementation at the stated source location) |
| `csr_col_indices` | `integer(C_INT), intent(IN) :: csr_col_indices` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Address of first element of contiguous stored column indices; actual length is row_start(n_rows+1)-1. (curated from implementation at the stated source location) |
| `csr_coefficients` | `real(C_DOUBLE), intent(IN) :: csr_coefficients` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Address of first contiguous matrix coefficient; same length/order as stored columns. Current MKL path uses symmetric upper storage. (curated from implementation at the stated source location) |
| `rhs_vector` | `real(C_DOUBLE), intent(IN) :: rhs_vector` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Address of first contiguous RHS coefficient, actual length n_rows; wrapper handles one RHS vector. (curated from implementation at the stated source location) |
| `solution_vector` | `real(C_DOUBLE), intent(OUT), allocatable, target :: solution_vector(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | Allocatable Fortran double vector receiving the copied C++ solution and owned by the Fortran caller. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `c_solve_bufferify`, `SHE_SHROUD_copy_array`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-solve_non_root-169"></a>
## `solve_non_root`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_solvers.f90:169` through line 195. Scope: `sheff_solvers_mod`. Kind: subroutine.

```fortran
subroutine solve_non_root(backend, solver, pc, rel_tolerance,             max_iterations, petsc_opts, debug_opts)
```

**Purpose (curated from implementation):** Supply matching non-root rank participation/settings for a SHEFF distributed solve, without root matrix/RHS buffers.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `character(len=*), intent(IN) :: backend` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Backend string matching the root solve. (curated from implementation at the stated source location) |
| `solver` | `character(len=*), intent(IN) :: solver` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Solver name matching root configuration. (curated from implementation at the stated source location) |
| `pc` | `character(len=*), intent(IN) :: pc` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Preconditioner string matching root configuration. (curated from implementation at the stated source location) |
| `rel_tolerance` | `real(C_DOUBLE), intent(IN) :: rel_tolerance` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Relative solver tolerance matching the root call. (curated from implementation at the stated source location) |
| `max_iterations` | `integer(C_INT), intent(IN) :: max_iterations` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Iteration limit matching root configuration. (curated from implementation at the stated source location) |
| `petsc_opts` | `character(len=*), intent(IN) :: petsc_opts` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Backend option string forwarded with explicit character length. (curated from implementation at the stated source location) |
| `debug_opts` | `character(len=*), intent(IN) :: debug_opts` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Debug option string forwarded with explicit character length. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `c_solve_non_root_bufferify`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
