# `source/unit_tests/libbsam/test_cluster_solver.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `08365b010ae147e46b6b2f8a74caef0b59e07e41fae131c9985247657b53a891`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_cluster_solver](#routine-test_cluster_solver-15) | `external` | 15 |
| [root_setup_and_solve](#routine-root_setup_and_solve-44) | `external` | 44 |

<a id="routine-test_cluster_solver-15"></a>
## `test_cluster_solver`

Source: `source/unit_tests/libbsam/test_cluster_solver.f90:15` through line 134. Scope: `external`. Kind: program.

```fortran
program test_cluster_solver
```

**Purpose (source comment):** Unit test for cluster solver and mpi This test uses the ideas from Intel's example cl_solver_sym_f90.f90 file. on nonroot ranks, with a barrier to wait for root rank to get to the

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `cluster_solver`, `file_io_m`, `iso_fortran_env`, `mpi_util`, `solve_m`.

Direct `CALL` targets: `cluster_i`, `mkl_dcsrsymv`, `mpi_util_start`, `mpi_util_stop`, `non_root_solve_loop`, `root_rank_complete`, `root_setup_and_solve`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-root_setup_and_solve-44"></a>
## `root_setup_and_solve`

Source: `source/unit_tests/libbsam/test_cluster_solver.f90:44` through line 132. Scope: `external`. Kind: subroutine.

```fortran
subroutine root_setup_and_solve()
```

**Purpose (curated from implementation):** Set up a known sparse system on the root rank and exercise the cluster sparse-solver test lifecycle, including initialization, factorization/solve and numerical result checks. This is unit-test support rather than a user input API.

Contained in `test_cluster_solver`; host-associated state may be used.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `cluster_solver`, `file_io_m`, `iso_fortran_env`, `solve_m`.

Direct `CALL` targets: `cluster_i`, `mkl_dcsrsymv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
