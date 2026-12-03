# `source/libbsam/sprmat.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `56cfabd7246164314247ce42f0a710457bb51af59960de5c8c041648be938602`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 50 | `TYPE sparse_matrix_t` |
| 66 | `INTERFACE ASSIGNMENT(=)` |
| 70 | `INTERFACE OPERATOR(+)` |
| 74 | `INTERFACE OPERATOR(-)` |
| 78 | `INTERFACE OPERATOR(*)` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `sparse_matrix_t`

Declaration at line 50: `TYPE sparse_matrix_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 51 | `INTEGER :: n` | numner of rows |
| 52 | `INTEGER :: m` | number of collumns |
| 53 | `LOGICAL :: alloc` | Not documented. |
| 58 | `INTEGER, allocatable :: ic(:)` | row pointer |
| 59 | `INTEGER, allocatable :: jc(:)` | row index |
| 60 | `REAL(8), allocatable :: val(:)` | values |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [AllocSMat](#routine-allocsmat-93) | `sparse_matrix_m` | 93 |
| [DeAllocSMat](#routine-deallocsmat-137) | `sparse_matrix_m` | 137 |
| [SMat_Assign](#routine-smat_assign-179) | `sparse_matrix_m` | 179 |
| [SMat_extract](#routine-smat_extract-212) | `sparse_matrix_m` | 212 |
| [SMat_ext_half](#routine-smat_ext_half-244) | `sparse_matrix_m` | 244 |
| [SMat_extract_select](#routine-smat_extract_select-289) | `sparse_matrix_m` | 289 |
| [Beq](#routine-beq-334) | `sparse_matrix_m` | 334 |
| [SprMat_PLUS_SELECT](#routine-sprmat_plus_select-369) | `sparse_matrix_m` | 369 |
| [CeApB](#routine-ceapb-503) | `sparse_matrix_m` | 503 |
| [CeAmB](#routine-ceamb-631) | `sparse_matrix_m` | 631 |
| [ADD_ON_SPRS](#routine-add_on_sprs-758) | `sparse_matrix_m` | 758 |
| [CeAnB](#routine-ceanb-814) | `sparse_matrix_m` | 814 |
| [CeAB](#routine-ceab-852) | `sparse_matrix_m` | 852 |
| [SmTR_t_vector](#routine-smtr_t_vector-1001) | `sparse_matrix_m` | 1001 |
| [Sm_t_vector](#routine-sm_t_vector-1040) | `sparse_matrix_m` | 1040 |
| [SpMat_transpose](#routine-spmat_transpose-1086) | `sparse_matrix_m` | 1086 |
| [SpMat_IO](#routine-spmat_io-1158) | `sparse_matrix_m` | 1158 |
| [SpMat_print](#routine-spmat_print-1209) | `sparse_matrix_m` | 1209 |
| [SpMat_nulRow](#routine-spmat_nulrow-1235) | `sparse_matrix_m` | 1235 |
| [Sparse_plus](#routine-sparse_plus-1271) | `sparse_matrix_m` | 1271 |
| [Sparse_minus](#routine-sparse_minus-1398) | `sparse_matrix_m` | 1398 |
| [Sparse_mult](#routine-sparse_mult-1524) | `sparse_matrix_m` | 1524 |
| [Sparse_mult_omp](#routine-sparse_mult_omp-1674) | `sparse_matrix_m` | 1674 |

<a id="routine-allocsmat-93"></a>
## `AllocSMat`

Source: `source/libbsam/sprmat.f90:93` through line 128. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocSMat(a,n,m, ncoeff,name)
```

**Purpose (source comment):** Allocate memory for a (n x m) sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `TYPE( sparse_matrix_t), INTENT (INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `INTEGER, INTENT(IN) :: n` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `INTEGER, INTENT(IN) :: m` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncoeff` | `INTEGER, INTENT(IN) :: ncoeff` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`.

<a id="routine-deallocsmat-137"></a>
## `DeAllocSMat`

Source: `source/libbsam/sprmat.f90:137` through line 162. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE DeAllocSMat(a,name)
```

**Purpose (source comment):** Deallocate a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `TYPE( sparse_matrix_t) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`.

<a id="routine-smat_assign-179"></a>
## `SMat_Assign`

Source: `source/libbsam/sprmat.f90:179` through line 203. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE SMat_Assign(n, m, ic, jc, val, a, name)
```

**Purpose (source comment):** Take components and assign them to a sparse_matrix_t object

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER, INTENT(IN) :: n` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of rows |
| `m` | `INTEGER, INTENT(IN) :: m` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of columns |
| `ic` | `INTEGER :: ic(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer array |
| `jc` | `INTEGER :: jc(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index pointer array |
| `val` | `REAL(8) :: val(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Array of nonzero values |
| `a` | `TYPE( sparse_matrix_t), INTENT (INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Sparse matrix |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Identifier string for the matrix |

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-smat_extract-212"></a>
## `SMat_extract`

Source: `source/libbsam/sprmat.f90:212` through line 232. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE SMat_extract(n, m, ic, jc, val, a)
```

**Purpose (source comment):** Take a sparse_matrix_t object and extract its components

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER, INTENT(OUT) :: n` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `INTEGER, INTENT(OUT) :: m` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ic` | `INTEGER :: ic(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jc` | `INTEGER :: jc(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `REAL(8) :: val(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE( sparse_matrix_t), INTENT (IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-smat_ext_half-244"></a>
## `SMat_ext_half`

Source: `source/libbsam/sprmat.f90:244` through line 278. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE SMat_ext_half(flag, n, m, ic, jc, val, a)
```

**Purpose (source comment):** Take a sparse_matrix_t object and extract its upper or lower

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `flag` | `INTEGER :: flag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `INTEGER, INTENT(OUT) :: n` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `INTEGER, INTENT(OUT) :: m` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ic` | `INTEGER :: ic(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jc` | `INTEGER :: jc(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `REAL(8) :: val(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE( sparse_matrix_t), INTENT (IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-smat_extract_select-289"></a>
## `SMat_extract_select`

Source: `source/libbsam/sprmat.f90:289` through line 324. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE SMat_extract_select(n, m, ic, jc, val, selection, a)
```

**Purpose (source comment):** Take a sparse_matrix_t object and extract its components

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `INTEGER, INTENT(OUT) :: n` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `m` | `INTEGER, INTENT(OUT) :: m` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ic` | `INTEGER, DIMENSION(:), INTENT(OUT) :: ic` | `OUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jc` | `INTEGER, DIMENSION(:), INTENT(OUT) :: jc` | `OUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `REAL(8), DIMENSION(:), INTENT(OUT) :: val` | `OUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `selection` | `INTEGER, INTENT(IN) :: selection(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE( sparse_matrix_t), INTENT (IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-beq-334"></a>
## `Beq`

Source: `source/libbsam/sprmat.f90:334` through line 359. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE Beq(b,a)
```

**Purpose (source comment):** sp mat = sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `b` | `TYPE (sparse_matrix_t), INTENT(out) :: b` | `out` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE (sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sprmat_plus_select-369"></a>
## `SprMat_PLUS_SELECT`

Source: `source/libbsam/sprmat.f90:369` through line 493. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE SprMat_PLUS_SELECT(CeApB_R,a,b)
```

**Purpose (source comment):** sp mat + sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `CeApB_R` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: CeApB_R` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ceapb-503"></a>
## `CeApB`

Source: `source/libbsam/sprmat.f90:503` through line 621. Scope: `sparse_matrix_m`. Kind: function.

```fortran
FUNCTION CeApB(b,a)
```

**Purpose (source comment):** sp mat + sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `b` | `TYPE (sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE (sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `CeApB`. Declaration: `TYPE (sparse_matrix_t) :: CeApB`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ceamb-631"></a>
## `CeAmB`

Source: `source/libbsam/sprmat.f90:631` through line 748. Scope: `sparse_matrix_m`. Kind: function.

```fortran
FUNCTION CeAmB(a,b)
```

**Purpose (source comment):** sp mat - sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `CeAmB`. Declaration: `TYPE (sparse_matrix_t) :: CeAmB`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-add_on_sprs-758"></a>
## `ADD_ON_SPRS`

Source: `source/libbsam/sprmat.f90:758` through line 803. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  ADD_ON_SPRS(col_shift, a,b,c)
```

**Purpose (source comment):** Sparse matrix add-on

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `col_shift` | `INTEGER, INTENT(IN) :: col_shift` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `c` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: c` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ceanb-814"></a>
## `CeAnB`

Source: `source/libbsam/sprmat.f90:814` through line 842. Scope: `sparse_matrix_m`. Kind: function.

```fortran
FUNCTION CeAnB(b,a)
```

**Purpose (source comment):** num * sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `b` | `REAL(8), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE (sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `CeAnB`. Declaration: `TYPE (sparse_matrix_t) :: CeAnB`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `allocmem_m`.

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-ceab-852"></a>
## `CeAB`

Source: `source/libbsam/sprmat.f90:852` through line 991. Scope: `sparse_matrix_m`. Kind: function.

```fortran
FUNCTION CeAB(a,b)
```

**Purpose (source comment):** sp mat * sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `TYPE (sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE (sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `CeAB`. Declaration: `TYPE (sparse_matrix_t) :: CeAB`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `DEAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-smtr_t_vector-1001"></a>
## `SmTR_t_vector`

Source: `source/libbsam/sprmat.f90:1001` through line 1030. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  SmTR_t_vector(SmTR_times_vector,a,b)
```

**Purpose (source comment):** (sp mat)Transpose * vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `SmTR_times_vector` | `REAL(8) :: SmTR_times_vector(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(8) :: b(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-sm_t_vector-1040"></a>
## `Sm_t_vector`

Source: `source/libbsam/sprmat.f90:1040` through line 1077. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  Sm_t_vector(Sm_times_vector,a,b)
```

**Purpose (source comment):** sp mat * vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Sm_times_vector` | `REAL(8) :: Sm_times_vector(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(8) :: b(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-spmat_transpose-1086"></a>
## `SpMat_transpose`

Source: `source/libbsam/sprmat.f90:1086` through line 1142. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  SpMat_transpose(a,aT,name)
```

**Purpose (source comment):** Sparse matrix transpose

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `aT` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: aT` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`.

Direct `CALL` targets: `AllocMem1D`, `deAllocMem1D`, `SMat_Assign`, `SMat_extract`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-spmat_io-1158"></a>
## `SpMat_IO`

Source: `source/libbsam/sprmat.f90:1158` through line 1200. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  SpMat_IO(iunit,mode, a,name)
```

**Purpose (source comment):** Provides sparse matrix I/O

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iunit` | `INTEGER :: iunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `mode` | `INTEGER :: mode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `name` | `CHARACTER(*),INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-spmat_print-1209"></a>
## `SpMat_print`

Source: `source/libbsam/sprmat.f90:1209` through line 1224. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  SpMat_print(iunit,a,name)
```

**Purpose (source comment):** Print a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iunit` | `INTEGER :: iunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `name` | `CHARACTER(*),INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-spmat_nulrow-1235"></a>
## `SpMat_nulRow`

Source: `source/libbsam/sprmat.f90:1235` through line 1261. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE  SpMat_nulRow(a,b,name)
```

**Purpose (source comment):** Results in an oversized b-matrix equal to the size allocation of the 'a' matrix.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(out) :: b` | `out` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `name` | `CHARACTER(*),INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocSMat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sparse_plus-1271"></a>
## `Sparse_plus`

Source: `source/libbsam/sprmat.f90:1271` through line 1388. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE Sparse_plus(Ce,b,a)
```

**Purpose (source comment):** sp mat + sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Ce` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: Ce` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sparse_minus-1398"></a>
## `Sparse_minus`

Source: `source/libbsam/sprmat.f90:1398` through line 1514. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE Sparse_minus(Ce,b,a)
```

**Purpose (source comment):** sp mat - sp mat. Ce=B-A

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Ce` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: Ce` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sparse_mult-1524"></a>
## `Sparse_mult`

Source: `source/libbsam/sprmat.f90:1524` through line 1670. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE Sparse_mult(Ce,a,b)
```

**Purpose (source comment):** sp mat * sp mat

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Ce` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: Ce` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `DEAllocMem1D`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sparse_mult_omp-1674"></a>
## `Sparse_mult_omp`

Source: `source/libbsam/sprmat.f90:1674` through line 1846. Scope: `sparse_matrix_m`. Kind: subroutine.

```fortran
SUBROUTINE Sparse_mult_omp(Ce,a,b)
```

**Purpose (curated from implementation):** Construct sparse product Ce=A*B using OpenMP row passes and sorted columns. Numeric workspace SVAL_private is declared INTEGER and receives double products, truncating fractional values before output; this implementation is not a reliable general real sparse product.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Ce` | `TYPE ( sparse_matrix_t), INTENT(OUT) :: Ce` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Allocated result compressed-row sparse matrix. (curated from implementation at the stated source location) |
| `a` | `TYPE ( sparse_matrix_t), INTENT(IN) :: a` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Left sparse factor. (curated from implementation at the stated source location) |
| `b` | `TYPE ( sparse_matrix_t), INTENT(IN) :: b` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Right sparse factor; A column count must equal B row count. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `IFPORT`.

Direct `CALL` targets: `AllocSMat`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
