# `source/libbsam/deprecated/sf_dine.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `22b713d34e625cda5afd4aa4a8032a1b60bc05aa5cad7005cde71d871cc8cc2a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [KUB](#routine-kub-14) | `external` | 14 |
| [KVA](#routine-kva-87) | `external` | 87 |
| [K11](#routine-k11-171) | `external` | 171 |
| [INTRECC](#routine-intrecc-202) | `external` | 202 |
| [MATIND](#routine-matind-274) | `external` | 274 |
| [HIGORD](#routine-higord-289) | `external` | 289 |
| [QUAT8](#routine-quat8-338) | `external` | 338 |
| [QUAT7](#routine-quat7-371) | `external` | 371 |
| [QUAT6](#routine-quat6-404) | `external` | 404 |
| [QUAT5](#routine-quat5-437) | `external` | 437 |
| [QUAT4](#routine-quat4-470) | `external` | 470 |
| [QUAT3](#routine-quat3-503) | `external` | 503 |
| [QUAT_Z](#routine-quat_z-525) | `external` | 525 |
| [QUAT](#routine-quat-582) | `external` | 582 |

<a id="routine-kub-14"></a>
## `KUB`

Source: `source/libbsam/deprecated/sf_dine.f:14` through line 79. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE KUB(I,B,DL,M20)
```

**Purpose (source comment):** Longitudinal Coordinate

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `I` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(4,4)` | `not declared` | `(4,4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(M20)` | `not declared` | `(M20)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `KVA`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-kva-87"></a>
## `KVA`

Source: `source/libbsam/deprecated/sf_dine.f:87` through line 142. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE KVA(I,B,DL,M20)
```

**Purpose (source comment):** Quadratic spline coefficients

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `I` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(3,3)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(M20)` | `not declared` | `(M20)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `K11`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-k11-171"></a>
## `K11`

Source: `source/libbsam/deprecated/sf_dine.f:171` through line 193. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE K11(I,A,DL,M20)
```

**Purpose (source comment):** Create the local linear B-spline functions for a single interval/node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `I` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | @laf{Function/interval index?} |
| `A` | `REAL*8 :: A(2,2)` | `not declared` | `(2,2)` | required / not marked OPTIONAL | Array of spline coefficients \n A (1, 1:2) holds the coefficients for the right-hand spline of the current interval, beginning with the constant term \n A (2, 1:2) holds the coefficients for the left-hand spline of the next interval, beginning with the constant term |
| `DL` | `REAL*8 :: DL(M20)` | `not declared` | `(M20)` | required / not marked OPTIONAL | Discretization array of interval lengths |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | # of intervals ======================================================================= |

<a id="routine-intrecc-202"></a>
## `INTRECC`

Source: `source/libbsam/deprecated/sf_dine.f:202` through line 264. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INTRECC(NORD, I1S, B,  DXZ, M20,     BI )
```

**Purpose (source comment):** Integration routine for the RECC PROC.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `Implicit typing specification: IMPLICIT REAL*8(A)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `Implicit typing specification: IMPLICIT REAL*8(A)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DXZ` | `REAL*8 :: DXZ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `Implicit typing specification: IMPLICIT REAL*8(A)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `BI` | `REAL*8 :: BI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-matind-274"></a>
## `MATIND`

Source: `source/libbsam/deprecated/sf_dine.f:274` through line 279. Scope: `external`. Kind: function.

```fortran
FUNCTION MATIND(I,J,N)
```

**Purpose (source comment):** @laf{matrix index? in matrix of global spline coeffs? see U11 in @ref spl_valn_m::spl_valn}

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `I` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `J` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `N` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Return: `MATIND`. Declaration: `INTEGER by default implicit typing (not an explicit declaration)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-higord-289"></a>
## `HIGORD`

Source: `source/libbsam/deprecated/sf_dine.f:289` through line 329. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE HIGORD( NEWORD, I1S, B, BI_PREV, BI,M20)
```

**Purpose (source comment):** Reccurent procedure: higher order spline

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NEWORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `BI_PREV` | `REAL*8 :: BI_PREV(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `BI` | `REAL*8 :: BI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

<a id="routine-quat8-338"></a>
## `QUAT8`

Source: `source/libbsam/deprecated/sf_dine.f:338` through line 362. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT8(NORD, I1S, B, DL, M20)
```

**Purpose (source comment):** Create an arbitrary (6) order spline

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `HIGORD`, `INTRECC`, `QUAT7`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat7-371"></a>
## `QUAT7`

Source: `source/libbsam/deprecated/sf_dine.f:371` through line 395. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT7(NORD, I1S, B, DL, M20)
```

**Purpose (source comment):** Create an arbitrary (6) order spline

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `HIGORD`, `INTRECC`, `QUAT6`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat6-404"></a>
## `QUAT6`

Source: `source/libbsam/deprecated/sf_dine.f:404` through line 428. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT6(NORD, I1S, B, DL, M20)
```

**Purpose (source comment):** Create an arbitrary (6) order spline

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `HIGORD`, `INTRECC`, `QUAT5`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat5-437"></a>
## `QUAT5`

Source: `source/libbsam/deprecated/sf_dine.f:437` through line 461. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT5(NORD, I1S, B, DL, M20)
```

**Purpose (source comment):** Create an arbitrary (4) order spline

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `HIGORD`, `INTRECC`, `QUAT4`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat4-470"></a>
## `QUAT4`

Source: `source/libbsam/deprecated/sf_dine.f:470` through line 494. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT4(NORD, I1S, B, DL, M20)
```

**Purpose (source comment):** Create an arbitrary (4) order spline

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `HIGORD`, `INTRECC`, `QUAT3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat3-503"></a>
## `QUAT3`

Source: `source/libbsam/deprecated/sf_dine.f:503` through line 516. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT3(NORD, I1S, B, DL, M20)
```

**Purpose (curated from implementation):** Clear the cubic spline coefficient array and, for an admitted basis index, call KUB(I1S-3,...) to obtain cubic interval coefficients. Historical spline path excluded from the current libbsam source glob.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Coefficient matrix extent/order control. (curated from implementation at the stated source location) |
| `I1S` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Basis-function index; zero or values greater than M20+NORD return zero coefficients. (curated from implementation at the stated source location) |
| `B` | `REAL*8 :: B(NORD,NORD)` | `not declared` | `(NORD,NORD)` | required / not marked OPTIONAL | Coefficient matrix cleared then filled through KUB. (curated from implementation at the stated source location) |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Interval/spacing data passed to KUB. (curated from implementation at the stated source location) |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Interval-count/basis-range control passed to KUB. (curated from implementation at the stated source location) |

Direct `CALL` targets: `KUB`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat_z-525"></a>
## `QUAT_Z`

Source: `source/libbsam/deprecated/sf_dine.f:525` through line 564. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT_Z(NORD,I,NIN,B,DH,NI,NLAY)
```

**Purpose (source comment):** Arbitrary spline diffect

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `I` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `NIN` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `B` | `REAL*8 :: B(121)` | `not declared` | `(121)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DH` | `REAL*8 :: DH(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NI` | `INTEGER :: NI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NLAY` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `CALL` targets: `QUAT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quat-582"></a>
## `QUAT`

Source: `source/libbsam/deprecated/sf_dine.f:582` through line 596. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE QUAT(NORD,I1,B,DL,M20)
```

**Purpose (source comment):** Used to avoid recursive calls

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NORD` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Order/degree of spline |
| `I1` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | @laf{Function/interval index?} |
| `B` | `REAL*8 :: B(121)` | `not declared` | `(121)` | required / not marked OPTIONAL | Array of spline coefficients |
| `DL` | `REAL*8 :: DL(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Array of discretization intervals and endpoints |
| `M20` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | # of intervals ======================================================================= |

Direct `CALL` targets: `K11`, `KUB`, `KVA`, `QUAT4`, `QUAT5`, `QUAT6`, `QUAT7`, `QUAT8`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
