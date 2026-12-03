# `source/libbsam/mod_fe_matrix_operations.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `e00a1b025f73aeac667953d4394548192a19086fe0bdaf97243f3c346b23655f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 33 | `type fe_sparse_matrix` |
| 44 | `type fe_sparse_vector` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `fe_sparse_matrix`

Declaration at line 33: `type fe_sparse_matrix`.

| Line | Member declaration | Source comment |
|---|---|---|
| 34 | `integer :: n` | number of rows |
| 35 | `integer :: m` | number of columns |
| 36 | `integer, dimension(:), pointer :: ic` | row pointer |
| 37 | `integer, dimension(:), pointer :: jc` | column index  |
| 38 | `real(8), dimension(:), pointer :: val` | values |
| 39 | `logical ::  alloc` | flag to declare the the matrix has been allocated |
| 40 | `logical ::  sym` | flag to declare that the matrix is stored symmetrically |
| 41 | `logical ::  ordered` | flag to declare the the matrix is ordered (in columns) |

### `fe_sparse_vector`

Declaration at line 44: `type fe_sparse_vector`.

| Line | Member declaration | Source comment |
|---|---|---|
| 45 | `integer :: n` | number of non-zeros |
| 46 | `integer, dimension(:), pointer :: ic` | index pointer |
| 47 | `real(8), dimension(:), pointer :: val` | values |
| 48 | `logical ::  alloc` | flag to declare the the matrix has been allocated |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [AllSparseMat](#routine-allsparsemat-61) | `mod_fe_matrix_operations` | 61 |
| [DeAllSparseMat](#routine-deallsparsemat-91) | `mod_fe_matrix_operations` | 91 |
| [AllSparseVector](#routine-allsparsevector-113) | `mod_fe_matrix_operations` | 113 |
| [DeAllSparseVector](#routine-deallsparsevector-134) | `mod_fe_matrix_operations` | 134 |
| [fe_symbmm](#routine-fe_symbmm-172) | `mod_fe_matrix_operations` | 172 |
| [fe_numbmm](#routine-fe_numbmm-266) | `mod_fe_matrix_operations` | 266 |
| [fe_transp](#routine-fe_transp-341) | `mod_fe_matrix_operations` | 341 |
| [fe_symtrans](#routine-fe_symtrans-424) | `mod_fe_matrix_operations` | 424 |
| [fe_numtrans](#routine-fe_numtrans-486) | `mod_fe_matrix_operations` | 486 |
| [fe_SymAssembly](#routine-fe_symassembly-550) | `mod_fe_matrix_operations` | 550 |
| [fe_NumAssembly](#routine-fe_numassembly-604) | `mod_fe_matrix_operations` | 604 |

<a id="routine-allsparsemat-61"></a>
## `AllSparseMat`

Source: `source/libbsam/mod_fe_matrix_operations.f90:61` through line 82. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine AllSparseMat(mat, nrows, mcols, nnz)
```

**Purpose (source comment):** Allocate memory for a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `mat` | `type(sparse_matrix_t) :: mat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the matrix to be allocated |
| `nrows` | `integer :: nrows` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of rows |
| `mcols` | `integer :: mcols` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of columns |
| `nnz` | `integer :: nnz` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of non-zero terms |

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallsparsemat-91"></a>
## `DeAllSparseMat`

Source: `source/libbsam/mod_fe_matrix_operations.f90:91` through line 104. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine DeAllSparseMat(mat)
```

**Purpose (source comment):** Deallocate memory for a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `mat` | `type(sparse_matrix_t) :: mat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the matrix to be allocated |

Direct `CALL` targets: `DeAllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allsparsevector-113"></a>
## `AllSparseVector`

Source: `source/libbsam/mod_fe_matrix_operations.f90:113` through line 125. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine AllSparseVector(vect, nnz)
```

**Purpose (source comment):** Allocate memory for a sparse vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `vect` | `type(fe_sparse_vector) :: vect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the matrix to be allocated |
| `nnz` | `integer :: nnz` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of non-zero terms |

<a id="routine-deallsparsevector-134"></a>
## `DeAllSparseVector`

Source: `source/libbsam/mod_fe_matrix_operations.f90:134` through line 145. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine DeAllSparseVector(vect)
```

**Purpose (source comment):** Deallocate memory for a sparse vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `vect` | `type(fe_sparse_vector) :: vect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the matrix to be allocated |

<a id="routine-fe_symbmm-172"></a>
## `fe_symbmm`

Source: `source/libbsam/mod_fe_matrix_operations.f90:172` through line 249. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_symbmm(n, m, l, ia, ja, diaga, ib, jb, diagb, ic, jc, diagc, iindex)
```

**Purpose (source comment):** Symbolic sparse matrix multiplication

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `l` | `integer :: l` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diaga` | `integer :: diaga` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ib` | `integer :: ib(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jb` | `integer :: jb(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diagb` | `integer :: diagb` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ic` | `integer :: ic(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jc` | `integer :: jc(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diagc` | `integer :: diagc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iindex` | `integer :: iindex(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_numbmm-266"></a>
## `fe_numbmm`

Source: `source/libbsam/mod_fe_matrix_operations.f90:266` through line 326. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_numbmm(n, m, l,ia, ja, diaga, a,ib, jb, diagb, b, ic, jc, diagc, c, temp)
```

**Purpose (source comment):** Numerical sparse matrix multiplication

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `l` | `integer :: l` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diaga` | `integer :: diaga` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `real(8) :: a(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ib` | `integer :: ib(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jb` | `integer :: jb(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diagb` | `integer :: diagb` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `real(8) :: b(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ic` | `integer :: ic(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jc` | `integer :: jc(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diagc` | `integer :: diagc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `c` | `real(8) :: c(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `temp` | `real(8) :: temp(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_transp-341"></a>
## `fe_transp`

Source: `source/libbsam/mod_fe_matrix_operations.f90:341` through line 413. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_transp(n,m,ia,ja,diaga,a,ib,jb,b,move)
```

**Purpose (source comment):** Transpose a non-symmetric sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of rows in A           (or columns in b) |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of columns in A        (or rows in b) |
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `diaga` | `integer :: diaga` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `real(8) :: a(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ib` | `integer :: ib(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jb` | `integer :: jb(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `real(8) :: b(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `move` | `integer :: move` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_symtrans-424"></a>
## `fe_symtrans`

Source: `source/libbsam/mod_fe_matrix_operations.f90:424` through line 475. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_symtrans(ia,ja,n,m,iat,jat)
```

**Purpose (source comment):** Symbolic transpose of a matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of rows in original matrix |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of columns in original matrix |
| `iat` | `integer :: iat(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jat` | `integer :: jat(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_numtrans-486"></a>
## `fe_numtrans`

Source: `source/libbsam/mod_fe_matrix_operations.f90:486` through line 540. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_numtrans(ia,ja,an,n,m,iat,jat,ant)
```

**Purpose (source comment):** Numeric transpose of a matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `an` | `real(8) :: an(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of rows in original matrix |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of columns in original matrix |
| `iat` | `integer :: iat(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jat` | `integer :: jat(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ant` | `real(8) :: ant(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_symassembly-550"></a>
## `fe_SymAssembly`

Source: `source/libbsam/mod_fe_matrix_operations.f90:550` through line 595. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_SymAssembly(ie,je,iet,jet,n,ia,ja)
```

**Purpose (source comment):** Symbolic assembly of a symmetric stiffness matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ie` | `integer :: ie(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | mesh connectivity matrix [E] |
| `je` | `integer :: je(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iet` | `integer :: iet(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | transpose of [E] |
| `jet` | `integer :: jet(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of degrees of freedom |
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | (on input) flag for Dirichlet nodes |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | (on output) structure of the stiffness matrix in RR(U)U |

<a id="routine-fe_numassembly-604"></a>
## `fe_NumAssembly`

Source: `source/libbsam/mod_fe_matrix_operations.f90:604` through line 670. Scope: `mod_fe_matrix_operations`. Kind: subroutine.

```fortran
subroutine fe_NumAssembly(n,ia,ja,idir,nn,ae,be,jep,ad,an,b)
```

**Purpose (source comment):** Numeric assembly

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the order of [A] |
| `ia` | `integer :: ia(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | structure of the stiffness matrix [A] |
| `ja` | `integer :: ja(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | structure of the stiffness matrix [A] |
| `idir` | `integer :: idir(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | flags for dirichlet boundary conditions |
| `nn` | `integer :: nn` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | order of equations in [A] |
| `ae` | `real(8), dimension(nn*nn) :: ae` | `not declared` | `(nn*nn)` | required / not marked OPTIONAL | element stiffness matrix (in full format) |
| `be` | `real(8), dimension(nn) :: be` | `not declared` | `(nn)` | required / not marked OPTIONAL | element load vector (in full format) |
| `jep` | `integer, dimension(nn) :: jep` | `not declared` | `(nn)` | required / not marked OPTIONAL | reference numbers for the dof associated with this element |
| `ad` | `real(8) :: ad(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `an` | `real(8) :: an(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | numerical values of nonzeros of [A] |
| `b` | `real(8) :: b(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | right-hand vector of system of linear eequations |
