# `source/libbsam/module_alloc.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `e3937ab0a4dc81be3e534652b34e344625e5783ea90354e402d14ad3ddc8a44f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 18 | `TYPE input_type_t` |
| 41 | `INTERFACE AllocMem1D` |
| 49 | `INTERFACE AllocMem2D` |
| 55 | `INTERFACE AllocMem3D` |
| 59 | `INTERFACE AllocArray1D` |
| 64 | `INTERFACE AllocArray2D` |
| 68 | `INTERFACE DeallocMem1D` |
| 76 | `INTERFACE DeallocMem2D` |
| 82 | `INTERFACE DeallocMem3D` |
| 86 | `INTERFACE DeallocArray1D` |
| 91 | `INTERFACE DeallocArray2D` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `input_type_t`

Declaration at line 18: `TYPE input_type_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 19 | `INTEGER :: type` | Not documented. |
| 20 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 21 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 22 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 23 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 24 | `CHARACTER(LEN=80) :: name` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [AllocDouble1D](#routine-allocdouble1d-98) | `allocmem_m` | 98 |
| [ArrayDouble1D](#routine-arraydouble1d-116) | `allocmem_m` | 116 |
| [AllocCharact1D](#routine-alloccharact1d-135) | `allocmem_m` | 135 |
| [AllocInteger1D](#routine-allocinteger1d-156) | `allocmem_m` | 156 |
| [ArrayInteger1D](#routine-arrayinteger1d-174) | `allocmem_m` | 174 |
| [AllocLOGICAL1D](#routine-alloclogical1d-192) | `allocmem_m` | 192 |
| [AllocPointer1D](#routine-allocpointer1d-211) | `allocmem_m` | 211 |
| [AllocDouble2D](#routine-allocdouble2d-233) | `allocmem_m` | 233 |
| [ArrayDouble2D](#routine-arraydouble2d-251) | `allocmem_m` | 251 |
| [AllocInteger2D](#routine-allocinteger2d-270) | `allocmem_m` | 270 |
| [AllocCharact2D](#routine-alloccharact2d-290) | `allocmem_m` | 290 |
| [AllocDouble3D](#routine-allocdouble3d-309) | `allocmem_m` | 309 |
| [DeallocDouble1D](#routine-deallocdouble1d-329) | `allocmem_m` | 329 |
| [DeArrayDouble1D](#routine-dearraydouble1d-345) | `allocmem_m` | 345 |
| [DeallocInteger1D](#routine-deallocinteger1d-362) | `allocmem_m` | 362 |
| [DeArrayInteger1D](#routine-dearrayinteger1d-379) | `allocmem_m` | 379 |
| [DeallocCharact1D](#routine-dealloccharact1d-397) | `allocmem_m` | 397 |
| [DeallocLOGICAL1D](#routine-dealloclogical1d-416) | `allocmem_m` | 416 |
| [DeallocPointer1D](#routine-deallocpointer1d-435) | `allocmem_m` | 435 |
| [DeallocDouble2D](#routine-deallocdouble2d-456) | `allocmem_m` | 456 |
| [DeArrayDouble2D](#routine-dearraydouble2d-473) | `allocmem_m` | 473 |
| [DeallocInteger2D](#routine-deallocinteger2d-492) | `allocmem_m` | 492 |
| [DeallocCharact2D](#routine-dealloccharact2d-511) | `allocmem_m` | 511 |
| [DeallocDouble3D](#routine-deallocdouble3d-529) | `allocmem_m` | 529 |

<a id="routine-allocdouble1d-98"></a>
## `AllocDouble1D`

Source: `source/libbsam/module_alloc.f90:98` through line 114. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocDouble1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-arraydouble1d-116"></a>
## `ArrayDouble1D`

Source: `source/libbsam/module_alloc.f90:116` through line 133. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE ArrayDouble1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized. This variant first deallocates an already allocated array, discarding prior values.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:), allocatable :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-alloccharact1d-135"></a>
## `AllocCharact1D`

Source: `source/libbsam/module_alloc.f90:135` through line 153. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocCharact1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `Character(*), DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocinteger1d-156"></a>
## `AllocInteger1D`

Source: `source/libbsam/module_alloc.f90:156` through line 172. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocInteger1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `INTEGER, DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-arrayinteger1d-174"></a>
## `ArrayInteger1D`

Source: `source/libbsam/module_alloc.f90:174` through line 190. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE ArrayInteger1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `INTEGER, DIMENSION(:), allocatable :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-alloclogical1d-192"></a>
## `AllocLOGICAL1D`

Source: `source/libbsam/module_alloc.f90:192` through line 208. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocLOGICAL1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `LOGICAL, DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocpointer1d-211"></a>
## `AllocPointer1D`

Source: `source/libbsam/module_alloc.f90:211` through line 229. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocPointer1D(arr,narr,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized. Storage contains input_type_t records; nested pointer components are not individually allocated here.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `TYPE(input_type_t), DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr` | `INTEGER, INTENT(IN) :: narr` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `input_type_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocdouble2d-233"></a>
## `AllocDouble2D`

Source: `source/libbsam/module_alloc.f90:233` through line 249. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocDouble2D(arr,narr1,narr2,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:,:), POINTER :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr1` | `INTEGER, INTENT(IN) :: narr1` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `narr2` | `INTEGER, INTENT(IN) :: narr2` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-arraydouble2d-251"></a>
## `ArrayDouble2D`

Source: `source/libbsam/module_alloc.f90:251` through line 267. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE ArrayDouble2D(arr,narr1,narr2,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:,:), allocatable :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr1` | `INTEGER, INTENT(IN) :: narr1` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `narr2` | `INTEGER, INTENT(IN) :: narr2` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocinteger2d-270"></a>
## `AllocInteger2D`

Source: `source/libbsam/module_alloc.f90:270` through line 286. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocInteger2D(arr,narr1,narr2,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `INTEGER, DIMENSION(:,:), POINTER :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr1` | `INTEGER, INTENT(IN) :: narr1` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `narr2` | `INTEGER, INTENT(IN) :: narr2` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-alloccharact2d-290"></a>
## `AllocCharact2D`

Source: `source/libbsam/module_alloc.f90:290` through line 306. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocCharact2D(arr,narr1,narr2,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `Character(80), DIMENSION(:,:),allocatable :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr1` | `INTEGER, INTENT(IN) :: narr1` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `narr2` | `INTEGER, INTENT(IN) :: narr2` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocdouble3d-309"></a>
## `AllocDouble3D`

Source: `source/libbsam/module_alloc.f90:309` through line 325. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE AllocDouble3D(arr,narr1,narr2,narr3,name)
```

**Purpose (curated from implementation):** Allocate the declared array shape with STAT checking; on failure print its label, pause and stop. Element values are not initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:,:,:), POINTER :: arr` | `not declared` | `(:,:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `narr1` | `INTEGER, INTENT(IN) :: narr1` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `narr2` | `INTEGER, INTENT(IN) :: narr2` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `narr3` | `INTEGER, INTENT(IN) :: narr3` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Requested array extent in the indicated dimension. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallocdouble1d-329"></a>
## `DeallocDouble1D`

Source: `source/libbsam/module_alloc.f90:329` through line 343. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocDouble1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dearraydouble1d-345"></a>
## `DeArrayDouble1D`

Source: `source/libbsam/module_alloc.f90:345` through line 359. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeArrayDouble1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:), allocatable :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallocinteger1d-362"></a>
## `DeallocInteger1D`

Source: `source/libbsam/module_alloc.f90:362` through line 377. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocInteger1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `INTEGER, DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dearrayinteger1d-379"></a>
## `DeArrayInteger1D`

Source: `source/libbsam/module_alloc.f90:379` through line 394. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeArrayInteger1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `INTEGER, DIMENSION(:), allocatable :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dealloccharact1d-397"></a>
## `DeallocCharact1D`

Source: `source/libbsam/module_alloc.f90:397` through line 412. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocCharact1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `CHARACTER(*), DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dealloclogical1d-416"></a>
## `DeallocLOGICAL1D`

Source: `source/libbsam/module_alloc.f90:416` through line 431. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocLOGICAL1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `LOGICAL, DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallocpointer1d-435"></a>
## `DeallocPointer1D`

Source: `source/libbsam/module_alloc.f90:435` through line 452. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocPointer1D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `TYPE(input_type_t), DIMENSION(:), POINTER :: arr` | `not declared` | `(:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `input_type_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallocdouble2d-456"></a>
## `DeallocDouble2D`

Source: `source/libbsam/module_alloc.f90:456` through line 471. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocDouble2D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:,:), POINTER :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dearraydouble2d-473"></a>
## `DeArrayDouble2D`

Source: `source/libbsam/module_alloc.f90:473` through line 488. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeArrayDouble2D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:,:), allocatable :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallocinteger2d-492"></a>
## `DeallocInteger2D`

Source: `source/libbsam/module_alloc.f90:492` through line 507. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocInteger2D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `INTEGER, DIMENSION(:,:), POINTER :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dealloccharact2d-511"></a>
## `DeallocCharact2D`

Source: `source/libbsam/module_alloc.f90:511` through line 526. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocCharact2D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `CHARACTER(80), DIMENSION(:,:),allocatable :: arr` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deallocdouble3d-529"></a>
## `DeallocDouble3D`

Source: `source/libbsam/module_alloc.f90:529` through line 544. Scope: `allocmem_m`. Kind: subroutine.

```fortran
SUBROUTINE DeallocDouble3D(arr,name)
```

**Purpose (curated from implementation):** Deallocate the declared array storage with STAT checking; on failure print its label, pause and stop. This is not an idempotent free operation on arbitrary unallocated storage.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `REAL(8), DIMENSION(:,:,:), POINTER :: arr` | `not declared` | `(:,:,:)` | required / not marked OPTIONAL | Destination array storage to allocate or deallocate; values are not initialized. (curated from implementation at the stated source location) |
| `name` | `CHARACTER(*), INTENT(IN) :: name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Diagnostic array label printed on allocation/deallocation failure. (curated from implementation at the stated source location) |

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
