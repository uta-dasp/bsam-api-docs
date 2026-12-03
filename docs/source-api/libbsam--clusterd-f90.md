# `source/libbsam/clusterD.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `b688e88f9cd2dce038a840e0ec0f48b721b1fa3368a28737e4ac113e468555a0`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init_cluster_pt](#routine-init_cluster_pt-31) | `cluster_solver` | 31 |
| [cluster_i](#routine-cluster_i-93) | `cluster_solver` | 93 |
| [non_root_cluster_i](#routine-non_root_cluster_i-263) | `cluster_solver` | 263 |
| [non_root_solve_loop](#routine-non_root_solve_loop-382) | `cluster_solver` | 382 |
| [init_cluster_pt](#routine-init_cluster_pt-519) | `cluster_solver` | 519 |
| [cluster_i](#routine-cluster_i-522) | `cluster_solver` | 522 |
| [non_root_cluster_i](#routine-non_root_cluster_i-531) | `cluster_solver` | 531 |
| [non_root_solve_loop](#routine-non_root_solve_loop-535) | `cluster_solver` | 535 |

<a id="routine-init_cluster_pt-31"></a>
## `init_cluster_pt`

Source: `source/libbsam/clusterD.f90:31` through line 40. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine init_cluster_pt()
```

**Purpose (source comment):** Initialize cluster_sparse_solver internal data structure array. This should be done on all ranks before the first call to the cluster solver, and should never be called a second time.

No explicit dummy arguments. Module/host state and file I/O can still be used.

<a id="routine-cluster_i-93"></a>
## `cluster_i`

Source: `source/libbsam/clusterD.f90:93` through line 259. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine cluster_i(n_eqn, n_coeffs, ia, ja, b, a, x, n_rhs, cluster_control)
```

**Purpose (curated from implementation):** With MPI, configure and execute selected phases of the MKL distributed sparse direct solver on root with matching non-root participation; serial fallback is an empty routine and does not produce a solution.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_eqn` | `integer :: n_eqn` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of equations, square matrix dimension. (curated from implementation at the stated source location) |
| `n_coeffs` | `integer :: n_coeffs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of stored matrix coefficients. (curated from implementation at the stated source location) |
| `ia` | `integer :: ia(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Compressed-row offsets. (curated from implementation at the stated source location) |
| `ja` | `integer :: ja(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Column indices of stored matrix entries. (curated from implementation at the stated source location) |
| `b` | `real(kind=dp) :: b(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Right-hand side storage for n_eqn*n_rhs values. (curated from implementation at the stated source location) |
| `a` | `real(kind=dp) :: a(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Stored sparse matrix coefficients. (curated from implementation at the stated source location) |
| `x` | `real(kind=dp) :: x(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Returned solution storage for n_eqn*n_rhs values in MPI implementation. (curated from implementation at the stated source location) |
| `n_rhs` | `integer :: n_rhs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of right-hand sides. (curated from implementation at the stated source location) |
| `cluster_control` | `integer :: cluster_control(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Four integer phase/control flags interpreted by the MPI implementation. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `file_io_m`, `iso_fortran_env`, `mkl_cluster_sparse_solver`, `mpi`, `solve_m`.

Direct `CALL` targets: `cluster_sparse_solver`, `mpi_barrier`, `mpi_bcast`, `MPI_Comm_rank`, `TIMING`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-non_root_cluster_i-263"></a>
## `non_root_cluster_i`

Source: `source/libbsam/clusterD.f90:263` through line 374. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine non_root_cluster_i(cluster_control)
```

**Purpose (curated from implementation):** Participate in a matching root-directed cluster sparse solver phase in MPI builds; empty serial fallback performs no solve.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_control` | `integer :: cluster_control(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Four integer flags communicating the selected solver phases. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `iso_fortran_env`, `mpi`.

Direct `CALL` targets: `cluster_sparse_solver`, `mpi_barrier`, `mpi_bcast`, `MPI_Comm_rank`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-non_root_solve_loop-382"></a>
## `non_root_solve_loop`

Source: `source/libbsam/clusterD.f90:382` through line 507. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine non_root_solve_loop()
```

**Purpose (curated from implementation):** Wait/participate in root-directed MPI cluster-solver work until completion; serial fallback is empty.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `iso_fortran_env`, `mpi`.

Direct `CALL` targets: `cluster_sparse_solver`, `mpi_barrier`, `mpi_bcast`, `MPI_Comm_rank`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_cluster_pt-519"></a>
## `init_cluster_pt`

Source: `source/libbsam/clusterD.f90:519` through line 520. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine init_cluster_pt ()
```

**Purpose (inferred):** Initialize cluster pt (name-based interpretation; inspect implementation for physical meaning).

No explicit dummy arguments. Module/host state and file I/O can still be used.

<a id="routine-cluster_i-522"></a>
## `cluster_i`

Source: `source/libbsam/clusterD.f90:522` through line 529. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine cluster_i(n_eqn, n_coeffs, ia, ja, b, a, x, n_rhs, cluster_control)
```

**Purpose (curated from implementation):** With MPI, configure and execute selected phases of the MKL distributed sparse direct solver on root with matching non-root participation; serial fallback is an empty routine and does not produce a solution.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_eqn` | `integer :: n_eqn` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of equations, square matrix dimension. (curated from implementation at the stated source location) |
| `n_coeffs` | `integer :: n_coeffs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of stored matrix coefficients. (curated from implementation at the stated source location) |
| `ia` | `integer :: ia(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Compressed-row offsets. (curated from implementation at the stated source location) |
| `ja` | `integer :: ja(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Column indices of stored matrix entries. (curated from implementation at the stated source location) |
| `b` | `real(8) :: b(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Right-hand side storage for n_eqn*n_rhs values. (curated from implementation at the stated source location) |
| `a` | `real(8) :: a(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Stored sparse matrix coefficients. (curated from implementation at the stated source location) |
| `x` | `real(8) :: x(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Returned solution storage for n_eqn*n_rhs values in MPI implementation. (curated from implementation at the stated source location) |
| `n_rhs` | `integer :: n_rhs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of right-hand sides. (curated from implementation at the stated source location) |
| `cluster_control` | `integer :: cluster_control(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Four integer phase/control flags interpreted by the MPI implementation. (curated from implementation at the stated source location) |

<a id="routine-non_root_cluster_i-531"></a>
## `non_root_cluster_i`

Source: `source/libbsam/clusterD.f90:531` through line 533. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine non_root_cluster_i(cluster_control)
```

**Purpose (curated from implementation):** Participate in a matching root-directed cluster sparse solver phase in MPI builds; empty serial fallback performs no solve.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_control` | `integer :: cluster_control(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Four integer flags communicating the selected solver phases. (curated from implementation at the stated source location) |

<a id="routine-non_root_solve_loop-535"></a>
## `non_root_solve_loop`

Source: `source/libbsam/clusterD.f90:535` through line 536. Scope: `cluster_solver`. Kind: subroutine.

```fortran
subroutine non_root_solve_loop()
```

**Purpose (curated from implementation):** Wait/participate in root-directed MPI cluster-solver work until completion; serial fallback is empty.

No explicit dummy arguments. Module/host state and file I/O can still be used.
