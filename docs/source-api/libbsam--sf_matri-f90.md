# `source/libbsam/sf_matri.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `46254be375cc8fbbf059bc661b03aed441bc3432f2ea2edbbab705b6bd2d2565`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [TRANS](#routine-trans-25) | `external` | 25 |
| [JUNC](#routine-junc-81) | `external` | 81 |
| [juncL](#routine-juncl-127) | `external` | 127 |
| [DSIMQ](#routine-dsimq-225) | `external` | 225 |
| [TRANSU](#routine-transu-322) | `external` | 322 |
| [TRIMLT_NUM](#routine-trimlt_num-391) | `external` | 391 |
| [SYM_V](#routine-sym_v-534) | `external` | 534 |
| [MAT_V](#routine-mat_v-598) | `external` | 598 |
| [A_eq_A_add_B](#routine-a_eq_a_add_b-642) | `external` | 642 |
| [A_PLUS_B_FORM](#routine-a_plus_b_form-691) | `A_PLUS_B_FORM_m` | 691 |
| [DELETE](#routine-delete-779) | `external` | 779 |
| [DETERMINANT](#routine-determinant-836) | `external` | 836 |
| [Blending](#routine-blending-872) | `external` | 872 |
| [v_cross3](#routine-v_cross3-900) | `external` | 900 |

<a id="routine-trans-25"></a>
## `TRANS`

Source: `source/libbsam/sf_matri.f90:25` through line 65. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE TRANS(N,M,IA,JA,IAT,JAT)
```

**Purpose (source comment):** Symbolic transpose of a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of rows of original sparse matrix = 1 + length of IA |
| `M` | `INTEGER :: M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of nonzeros = length of JA |
| `IA` | `INTEGER :: IA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Pointer array to positions in JA that start a new row |
| `JA` | `INTEGER :: JA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Pointer array to the column indices of each nonzero value. Together with IA, this gives the original matrix in RR(C)U format. |
| `IAT` | `INTEGER :: IAT(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Row pointer for the transposed matrix |
| `JAT` | `INTEGER :: JAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index pointer for the transposed matrix. Together with IAT, this gives the transposed matrix in RR(C)O format. |

<a id="routine-junc-81"></a>
## `JUNC`

Source: `source/libbsam/sf_matri.f90:81` through line 114. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE JUNC(N,IA,JA,IAT,JAT,ILST,ND)
```

**Purpose (source comment):** Symbolic row junction of a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of rows |
| `IA` | `INTEGER :: IA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Input row pointer in RR(C)U format |
| `JA` | `INTEGER :: JA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Input column index pointer |
| `IAT` | `INTEGER :: IAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Output row pointer in RR(C)O format |
| `JAT` | `INTEGER :: JAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Output column index pointer |
| `ILST` | `INTEGER :: ILST(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Junction of IL and JL rows: ILST(IL) = JL |
| `ND` | `INTEGER :: ND` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | @laf{Large number to check size against?} ======================================================================= |

<a id="routine-juncl-127"></a>
## `juncL`

Source: `source/libbsam/sf_matri.f90:127` through line 204. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE juncL(N,NFN,IA,JA,IAT,JAT,ILST,JLST,ND)
```

**Purpose (source comment):** Symbolic row junction of a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFN` | `INTEGER :: NFN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IA` | `INTEGER :: IA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JA` | `INTEGER :: JA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IAT` | `INTEGER :: IAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JAT` | `INTEGER :: JAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ILST` | `INTEGER :: ILST(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JLST` | `INTEGER :: JLST(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ND` | `integer :: nd` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`.

Direct `CALL` targets: `AllocMem1D`, `DeAllocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dsimq-225"></a>
## `DSIMQ`

Source: `source/libbsam/sf_matri.f90:225` through line 294. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DSIMQ(A,B,N,ks)
```

**Purpose (source comment):** Solve linear system Ax = B using Gauss elimination with

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `A` | `REAL*8 :: A(N,N)` | `not declared` | `(N,N)` | required / not marked OPTIONAL | The NxN system matrix (changed in subroutine) |
| `B` | `REAL*8 :: B(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | On input, the Nx1 left-hand side vector. On output, the vector of unknowns x. |
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of equations/rows |
| `ks` | `INTEGER :: ks` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Error indicator : \n |

<a id="routine-transu-322"></a>
## `TRANSU`

Source: `source/libbsam/sf_matri.f90:322` through line 367. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE TRANSU(N,M,IA,JA,IAT,JAT,IATNU)
```

**Purpose (source comment):** Symbolic transpose of a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of rows of original sparse matrix = 1 + length of IA |
| `M` | `INTEGER :: M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of nonzeros = length of JA |
| `IA` | `INTEGER :: IA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Pointer array to positions in JA that start a new row |
| `JA` | `INTEGER :: JA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Pointer array to the column indices of each nonzero value. Together with IA, this gives the original matrix in RR(C)U format. |
| `IAT` | `INTEGER :: IAT(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Row pointer for the transposed matrix |
| `JAT` | `INTEGER :: JAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index pointer for the transposed matrix. Together with IAT, this gives the transposed matrix in RR(C)O format. |
| `IATNU` | `INTEGER :: IATNU(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-trimlt_num-391"></a>
## `TRIMLT_NUM`

Source: `source/libbsam/sf_matri.f90:391` through line 512. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE TRIMLT_NUM(N,M,IA,JA,ID,JD,Dval,IAD,JAD,ADAval,DD,IAT,JAT,IPO1,IPO2)
```

**Purpose (source comment):** Numeric multiplication \f$ C*(D+D^T))*C^T \f$

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M` | `INTEGER :: M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IA` | `INTEGER :: IA(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JA` | `INTEGER :: JA(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ID` | `INTEGER :: ID(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JD` | `INTEGER :: JD(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Dval` | `REAL(8) :: Dval(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IAD` | `INTEGER :: IAD(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JAD` | `INTEGER :: JAD(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADAval` | `REAL(8) :: ADAval(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DD` | `REAL(8) :: DD(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IAT` | `INTEGER :: IAT(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JAT` | `INTEGER :: JAT(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPO1` | `INTEGER :: IPO1(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPO2` | `INTEGER :: IPO2(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `DeAllocMem1D`, `TRANS`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sym_v-534"></a>
## `SYM_V`

Source: `source/libbsam/sf_matri.f90:534` through line 577. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SYM_V(n,  ic, jc, val, rhs, vect )
```

**Purpose (source comment):** Multiplication: Symmetric half matrix * vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER, INTENT(IN) :: n` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of rows of symmetric half-matrix A (i.e., only the lower triangular part) |
| `ic` | `INTEGER, INTENT(IN) :: ic(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Row pointer for A |
| `jc` | `INTEGER, INTENT(IN) :: jc(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Column index pointer for A |
| `val` | `REAL(8), INTENT(IN) :: val(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Elements of A corresponding to positions in jc |
| `rhs` | `REAL(8), INTENT(IN) :: rhs(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Right-hand side vector to multiply A by |
| `vect` | `REAL(8), INTENT(OUT) :: vect(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | On output, VECT = VECT + A*RHS |

Direct `USE` dependencies: `solve_m`.

<a id="routine-mat_v-598"></a>
## `MAT_V`

Source: `source/libbsam/sf_matri.f90:598` through line 627. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MAT_V(n, ic, jc, rhs, vect )
```

**Purpose (source comment):** Multiplication: Boolean matrix * vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER, INTENT(IN) :: n` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of rows of boolean matrix A (with nonzeros indicated by the column index jc) |
| `ic` | `INTEGER, INTENT(IN) :: ic(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Row pointer for A |
| `jc` | `INTEGER, INTENT(IN) :: jc(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Column index pointer for A |
| `rhs` | `REAL(8), INTENT(IN) :: rhs(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Right-hand side vector to multiply A by |
| `vect` | `REAL(8), INTENT(OUT) :: vect(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | On output, VECT = VECT + A*RHS |

<a id="routine-a_eq_a_add_b-642"></a>
## `A_eq_A_add_B`

Source: `source/libbsam/sf_matri.f90:642` through line 672. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE A_eq_A_add_B(n, m, aic, ajc, n1, m1,  bic, bjc)
```

**Purpose (source comment):** Sparse matrix add-on

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `INTEGER :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `aic` | `INTEGER :: aic(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ajc` | `INTEGER :: ajc(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n1` | `INTEGER :: n1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m1` | `INTEGER :: m1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bic` | `INTEGER, INTENT(IN) :: bic(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bjc` | `INTEGER, INTENT(IN) :: bjc(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`.

<a id="routine-a_plus_b_form-691"></a>
## `A_PLUS_B_FORM`

Source: `source/libbsam/sf_matri.f90:691` through line 758. Scope: `A_PLUS_B_FORM_m`. Kind: subroutine.

```fortran
SUBROUTINE A_PLUS_B_FORM(n, m, ic, jc, rig, Umat)
```

**Purpose (source comment):** Sparse matrix addition without changing format

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `INTEGER :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ic` | `INTEGER :: ic(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jc` | `INTEGER :: jc(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig` | `REAL(8) :: rig(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Umat` | `TYPE (sparse_matrix_t) :: Umat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `sparse_matrix_m`.

Direct `CALL` targets: `AllocMem1D`, `DeAllocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-delete-779"></a>
## `DELETE`

Source: `source/libbsam/sf_matri.f90:779` through line 816. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DELETE(N,M,IA,JA,IAT,JAT,ILST)
```

**Purpose (source comment):** Deletion of sparse matrix rows

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER, INTENT(IN) :: N` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of rows in the original matrix |
| `M` | `INTEGER, INTENT(OUT) :: M` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Number of rows in the output matrix after deletion |
| `IA` | `INTEGER :: IA(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Row pointer of original matrix in RR(C)U format |
| `JA` | `INTEGER :: JA(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Column index pointer of original matrix in RR(C)U format |
| `IAT` | `INTEGER :: IAT(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Row pointer of ouput matrix |
| `JAT` | `INTEGER :: JAT(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Column index pointer of output matrix ======================================================================= |
| `ILST` | `INTEGER :: ILST(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Boolean array of rows to be deleted, i.e., delete row i if ILST(i) == 1 |

<a id="routine-determinant-836"></a>
## `DETERMINANT`

Source: `source/libbsam/sf_matri.f90:836` through line 859. Scope: `external`. Kind: function.

```fortran
FUNCTION DETERMINANT(XS)
```

**Purpose (source comment):** Deletion of sparse matrix rows

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `XS` | `REAL(8) :: XS(3,3)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `DETERMINANT`. Declaration: `REAL(8) :: DETERMINANT`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-blending-872"></a>
## `Blending`

Source: `source/libbsam/sf_matri.f90:872` through line 892. Scope: `external`. Kind: subroutine.

```fortran
Subroutine Blending( BLEND_VECTOR_DIRECTIONS, norm, norm1)
```

**Purpose (source comment):** Deletion of sparse matrix rows

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `BLEND_VECTOR_DIRECTIONS` | `REAL(8) :: BLEND_VECTOR_DIRECTIONS(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `norm` | `REAL(8) :: norm(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | first vector |
| `norm1` | `REAL(8) :: norm1(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | second vector |

<a id="routine-v_cross3-900"></a>
## `v_cross3`

Source: `source/libbsam/sf_matri.f90:900` through line 911. Scope: `external`. Kind: subroutine.

```fortran
subroutine v_cross3(v,a,b)
```

**Purpose (source comment):** Vector cross product

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `real(8) :: v(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `real(8) :: a(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `real(8) :: b(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
