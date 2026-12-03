# `source/libbsam/nrutil.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `65f9522cc762a5c44810040c9c7619204b0d22f9b45a9b6b7f9fe323830b0217`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 22 | `INTERFACE swap` |
| 29 | `INTERFACE outerprod` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [swap_i](#routine-swap_i-35) | `nrutil` | 35 |
| [swap_r](#routine-swap_r-43) | `nrutil` | 43 |
| [swap_rv](#routine-swap_rv-51) | `nrutil` | 51 |
| [swap_d](#routine-swap_d-61) | `nrutil` | 61 |
| [swap_dv](#routine-swap_dv-71) | `nrutil` | 71 |
| [swap_dm](#routine-swap_dm-79) | `nrutil` | 79 |
| [swap_c](#routine-swap_c-87) | `nrutil` | 87 |
| [swap_cv](#routine-swap_cv-95) | `nrutil` | 95 |
| [swap_cm](#routine-swap_cm-103) | `nrutil` | 103 |
| [swap_z](#routine-swap_z-111) | `nrutil` | 111 |
| [swap_zv](#routine-swap_zv-119) | `nrutil` | 119 |
| [swap_zm](#routine-swap_zm-127) | `nrutil` | 127 |
| [masked_swap_rs](#routine-masked_swap_rs-135) | `nrutil` | 135 |
| [masked_swap_rv](#routine-masked_swap_rv-146) | `nrutil` | 146 |
| [masked_swap_rm](#routine-masked_swap_rm-157) | `nrutil` | 157 |
| [outerprod_r](#routine-outerprod_r-169) | `nrutil` | 169 |
| [outerprod_d](#routine-outerprod_d-175) | `nrutil` | 175 |
| [outerand](#routine-outerand-182) | `nrutil` | 182 |

<a id="routine-swap_i-35"></a>
## `swap_i`

Source: `source/libbsam/nrutil.f90:35` through line 41. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_i(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `INTEGER(int32), INTENT(INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `INTEGER(int32), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_r-43"></a>
## `swap_r`

Source: `source/libbsam/nrutil.f90:43` through line 49. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_r(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(SP), INTENT(INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(SP), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_rv-51"></a>
## `swap_rv`

Source: `source/libbsam/nrutil.f90:51` through line 57. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_rv(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(SP), DIMENSION(:), INTENT(INOUT) :: a` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(SP), DIMENSION(:), INTENT(INOUT) :: b` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_d-61"></a>
## `swap_d`

Source: `source/libbsam/nrutil.f90:61` through line 67. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_d(a,b)
```

**Purpose (source comment):** TJW 11/2004

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(DP), INTENT(INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(DP), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_dv-71"></a>
## `swap_dv`

Source: `source/libbsam/nrutil.f90:71` through line 77. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_dv(a,b)
```

**Purpose (source comment):** TJW 02/2005

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL (DP), DIMENSION(:), INTENT(INOUT) :: a` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL (DP), DIMENSION(:), INTENT(INOUT) :: b` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_dm-79"></a>
## `swap_dm`

Source: `source/libbsam/nrutil.f90:79` through line 85. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_dm(a,b)
```

**Purpose (curated from implementation):** Swap two conformable double-precision matrices using a temporary copy sized from the first operand.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL (DP), DIMENSION(:,:), INTENT(INOUT) :: a` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | First matrix, overwritten by second. (curated from implementation at the stated source location) |
| `b` | `REAL (DP), DIMENSION(:,:), INTENT(INOUT) :: b` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Second matrix, overwritten by first. (curated from implementation at the stated source location) |

<a id="routine-swap_c-87"></a>
## `swap_c`

Source: `source/libbsam/nrutil.f90:87` through line 93. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_c(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `COMPLEX(SPC), INTENT(INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `COMPLEX(SPC), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_cv-95"></a>
## `swap_cv`

Source: `source/libbsam/nrutil.f90:95` through line 101. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_cv(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `COMPLEX(SPC), DIMENSION(:), INTENT(INOUT) :: a` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `COMPLEX(SPC), DIMENSION(:), INTENT(INOUT) :: b` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_cm-103"></a>
## `swap_cm`

Source: `source/libbsam/nrutil.f90:103` through line 109. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_cm(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `COMPLEX(SPC), DIMENSION(:,:), INTENT(INOUT) :: a` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `COMPLEX(SPC), DIMENSION(:,:), INTENT(INOUT) :: b` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_z-111"></a>
## `swap_z`

Source: `source/libbsam/nrutil.f90:111` through line 117. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_z(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `COMPLEX(DPC), INTENT(INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `COMPLEX(DPC), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_zv-119"></a>
## `swap_zv`

Source: `source/libbsam/nrutil.f90:119` through line 125. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_zv(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `COMPLEX(DPC), DIMENSION(:), INTENT(INOUT) :: a` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `COMPLEX(DPC), DIMENSION(:), INTENT(INOUT) :: b` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-swap_zm-127"></a>
## `swap_zm`

Source: `source/libbsam/nrutil.f90:127` through line 133. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE swap_zm(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `COMPLEX(DPC), DIMENSION(:,:), INTENT(INOUT) :: a` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `COMPLEX(DPC), DIMENSION(:,:), INTENT(INOUT) :: b` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-masked_swap_rs-135"></a>
## `masked_swap_rs`

Source: `source/libbsam/nrutil.f90:135` through line 144. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE masked_swap_rs(a,b,mask)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(SP), INTENT(INOUT) :: a` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(SP), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `mask` | `LOGICAL, INTENT(IN) :: mask` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-masked_swap_rv-146"></a>
## `masked_swap_rv`

Source: `source/libbsam/nrutil.f90:146` through line 155. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE masked_swap_rv(a,b,mask)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(SP), DIMENSION(:), INTENT(INOUT) :: a` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(SP), DIMENSION(:), INTENT(INOUT) :: b` | `INOUT` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `mask` | `LOGICAL, DIMENSION(:), INTENT(IN) :: mask` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-masked_swap_rm-157"></a>
## `masked_swap_rm`

Source: `source/libbsam/nrutil.f90:157` through line 166. Scope: `nrutil`. Kind: subroutine.

```fortran
SUBROUTINE masked_swap_rm(a,b,mask)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(SP), DIMENSION(:,:), INTENT(INOUT) :: a` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(SP), DIMENSION(:,:), INTENT(INOUT) :: b` | `INOUT` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `mask` | `LOGICAL, DIMENSION(:,:), INTENT(IN) :: mask` | `IN` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-outerprod_r-169"></a>
## `outerprod_r`

Source: `source/libbsam/nrutil.f90:169` through line 173. Scope: `nrutil`. Kind: function.

```fortran
FUNCTION outerprod_r(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(SP), DIMENSION(:), INTENT(IN) :: a` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(SP), DIMENSION(:), INTENT(IN) :: b` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `outerprod_r`. Declaration: `REAL(SP), DIMENSION(size(a),size(b)) :: outerprod_r`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-outerprod_d-175"></a>
## `outerprod_d`

Source: `source/libbsam/nrutil.f90:175` through line 179. Scope: `nrutil`. Kind: function.

```fortran
FUNCTION outerprod_d(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(DP), DIMENSION(:), INTENT(IN) :: a` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(DP), DIMENSION(:), INTENT(IN) :: b` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `outerprod_d`. Declaration: `REAL(DP), DIMENSION(size(a),size(b)) :: outerprod_d`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-outerand-182"></a>
## `outerand`

Source: `source/libbsam/nrutil.f90:182` through line 186. Scope: `nrutil`. Kind: function.

```fortran
FUNCTION outerand(a,b)
```

**Purpose (source comment):** BL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `LOGICAL, DIMENSION(:), INTENT(IN) :: a` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `LOGICAL, DIMENSION(:), INTENT(IN) :: b` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `outerand`. Declaration: `LOGICAL, DIMENSION(size(a),size(b)) :: outerand`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
