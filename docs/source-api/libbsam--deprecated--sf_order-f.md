# `source/libbsam/deprecated/sf_order.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `66cf2b1d2b13334da835008063982d292885cd4b6dcd9628534779fb9f847738`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [REORDBSAM](#routine-reordbsam-11) | `external` | 11 |
| [DEGREE](#routine-degree-43) | `external` | 43 |
| [FNENV](#routine-fnenv-102) | `external` | 102 |
| [FNROOTBSAM](#routine-fnrootbsam-145) | `external` | 145 |
| [GENRCM](#routine-genrcm-194) | `external` | 194 |
| [RCM](#routine-rcm-225) | `external` | 225 |
| [ROOTLSBSAM](#routine-rootlsbsam-300) | `external` | 300 |
| [TRNSNU](#routine-trnsnu-374) | `external` | 374 |

<a id="routine-reordbsam-11"></a>
## `REORDBSAM`

Source: `source/libbsam/deprecated/sf_order.f:11` through line 34. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE REORDBSAM(NEQU,XADJ,ADJNCY,     PERM,LS,ISIZ1,IBAND1,     IP,ADJ)
```

**Purpose (source comment):** Reordering of the matrix for inversion

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NEQU` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PERM` | `INTEGER :: PERM(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `LS` | `INTEGER :: LS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ISIZ1` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `IBAND1` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `IP` | `INTEGER :: IP(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `FNENV`, `GENRCM`, `INVRSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-degree-43"></a>
## `DEGREE`

Source: `source/libbsam/deprecated/sf_order.f:43` through line 93. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE  DEGREE ( ROOT, XADJ, ADJNCY, MASK,     DEG, CCSIZE, LS )
```

**Purpose (source comment):** Reordering

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ROOT` | `INTEGER :: ROOT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `MASK` | `INTEGER :: MASK(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DEG` | `INTEGER :: DEG(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `CCSIZE` | `INTEGER :: CCSIZE` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `LS` | `INTEGER :: LS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fnenv-102"></a>
## `FNENV`

Source: `source/libbsam/deprecated/sf_order.f:102` through line 135. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FNENV ( NEQNS , XADJ , ADJNCY , PERM , INVP ,     XENV , ENVSZE , BANDW )
```

**Purpose (source comment):** Equation solver (2)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NEQNS` | `INTEGER :: NEQNS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PERM` | `INTEGER :: PERM(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `INVP` | `INTEGER :: INVP(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XENV` | `INTEGER :: XENV(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ENVSZE` | `INTEGER :: ENVSZE` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `BANDW` | `INTEGER :: BANDW` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fnrootbsam-145"></a>
## `FNROOTBSAM`

Source: `source/libbsam/deprecated/sf_order.f:145` through line 185. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FNROOTBSAM(ROOT, XADJ, ADJNCY, MASK, NLVL, XLS, LS )
```

**Purpose (source comment):** Equation solver (3)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ROOT` | `INTEGER :: ROOT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `MASK` | `INTEGER :: MASK(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NLVL` | `INTEGER :: NLVL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `LS` | `INTEGER :: LS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `ROOTLSBSAM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-genrcm-194"></a>
## `GENRCM`

Source: `source/libbsam/deprecated/sf_order.f:194` through line 216. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE  GENRCM ( NEQNS, XADJ, ADJNCY, PERM, MASK, XLS)
```

**Purpose (source comment):** Equation solver (4)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NEQNS` | `INTEGER :: NEQNS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PERM` | `INTEGER :: PERM(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `MASK` | `INTEGER :: MASK(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `FNROOTBSAM`, `RCM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-rcm-225"></a>
## `RCM`

Source: `source/libbsam/deprecated/sf_order.f:225` through line 291. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE  RCM ( ROOT, XADJ, ADJNCY, MASK,     PERM, CCSIZE, DEG )
```

**Purpose (source comment):** Equation solver (5)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ROOT` | `INTEGER :: ROOT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `MASK` | `INTEGER :: MASK(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PERM` | `INTEGER :: PERM(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `CCSIZE` | `INTEGER :: CCSIZE` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DEG` | `INTEGER :: DEG(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `DEGREE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-rootlsbsam-300"></a>
## `ROOTLSBSAM`

Source: `source/libbsam/deprecated/sf_order.f:300` through line 350. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE ROOTLSBSAM(ROOT, XADJ, ADJNCY, MASK, NLVL, XLS, LS )
```

**Purpose (source comment):** Equation solver (5)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ROOT` | `INTEGER :: ROOT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `MASK` | `INTEGER :: MASK(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NLVL` | `INTEGER :: NLVL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `LS` | `INTEGER :: LS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-trnsnu-374"></a>
## `TRNSNU`

Source: `source/libbsam/deprecated/sf_order.f:374` through line 412. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE TRNSNU(N,M,IA,JA,AN,IAT,JAT,ANT)
```

**Purpose (source comment):** Numeric transpose of a sparse matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of rows of original sparse matrix = 1 + length of IA |
| `M` | `INTEGER :: M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | # of nonzeros = length of JA |
| `IA` | `INTEGER :: IA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Pointer array to positions in JA that start a new row |
| `JA` | `INTEGER :: JA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Pointer array to the column indices of each nonzero value. Together with IA, this gives the original matrix in RR(C)U format. |
| `AN` | `REAL*8 :: AN(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Elements of the sparse matrix corresponding to IA and JA indices |
| `IAT` | `INTEGER :: IAT(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Row pointer for the transposed matrix |
| `JAT` | `INTEGER :: JAT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index pointer for the transposed matrix. Together with IAT, this gives the transposed matrix in RR(C)O format. |
| `ANT` | `REAL*8 :: ANT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Elements of the transposed matrix corresponding to IA and JA indices |
