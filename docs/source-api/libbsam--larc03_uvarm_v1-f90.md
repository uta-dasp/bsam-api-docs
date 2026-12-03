# `source/libbsam/LaRC03_UVARM_v1.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `32ab2c924744a7ba34f3907cabc301411ec34bb2cff5b6a4ad60ae1c75a1c1c3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LARK_MAIN](#routine-lark_main-60) | `external` | 60 |
| [LaRC03](#routine-larc03-171) | `external` | 171 |
| [FLaRC03](#routine-flarc03-257) | `external` | 257 |
| [ROTATE_PHI](#routine-rotate_phi-296) | `external` | 296 |
| [FMcCAULEY](#routine-fmccauley-343) | `external` | 343 |
| [dmkname](#routine-dmkname-367) | `external` | 367 |

<a id="routine-lark_main-60"></a>
## `LARK_MAIN`

Source: `source/libbsam/LaRC03_UVARM_v1.f90:60` through line 161. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LARK_MAIN()
```

**Purpose (source comment):** A main driver for testing LaRC03

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `larc03`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-larc03-171"></a>
## `LaRC03`

Source: `source/libbsam/LaRC03_UVARM_v1.f90:171` through line 247. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LaRC03(S11,S22,S12,XT,XC,YT,YC,SL,SL_IS,ST,G,G12,ETA_L,ETA_T,FI)
```

**Purpose (source comment):** LaRC03 failure criteria

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `S11` | `DOUBLE PRECISION :: S11` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S22` | `DOUBLE PRECISION :: S22` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S12` | `DOUBLE PRECISION :: S12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XT` | `DOUBLE PRECISION :: XT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XC` | `DOUBLE PRECISION :: XC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `YT` | `DOUBLE PRECISION :: YT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `YC` | `DOUBLE PRECISION :: YC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SL` | `DOUBLE PRECISION :: SL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SL_IS` | `DOUBLE PRECISION :: SL_IS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ST` | `DOUBLE PRECISION :: ST` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `G` | `DOUBLE PRECISION :: G` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `G12` | `DOUBLE PRECISION :: G12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ETA_L` | `DOUBLE PRECISION :: ETA_L` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ETA_T` | `DOUBLE PRECISION :: ETA_T` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FI` | `DOUBLE PRECISION :: FI(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `ROTATE_PHI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-flarc03-257"></a>
## `FLaRC03`

Source: `source/libbsam/LaRC03_UVARM_v1.f90:257` through line 286. Scope: `external`. Kind: function.

```fortran
FUNCTION FLaRC03(S22,S12,ETAL,ETAT,SL_IS,ST,PI)
```

**Purpose (source comment):** Matrix compression failure criterion (LaRC03)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `S22` | `DOUBLE PRECISION :: S22` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S12` | `DOUBLE PRECISION :: S12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ETAL` | `DOUBLE PRECISION :: ETAL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ETAT` | `DOUBLE PRECISION :: ETAT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SL_IS` | `DOUBLE PRECISION :: SL_IS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ST` | `DOUBLE PRECISION :: ST` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PI` | `DOUBLE PRECISION :: PI` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `FLaRC03`. Declaration: `REAL*8 :: FLaRC03`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-rotate_phi-296"></a>
## `ROTATE_PHI`

Source: `source/libbsam/LaRC03_UVARM_v1.f90:296` through line 334. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE ROTATE_PHI(SL,XC,ETAL,S11,S22,S12,S11T,S22T,S12T,G12)
```

**Purpose (source comment):** Rotation of stresses to the misalignment coordinate frame

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `SL` | `DOUBLE PRECISION :: SL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XC` | `DOUBLE PRECISION :: XC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ETAL` | `DOUBLE PRECISION :: ETAL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S11` | `DOUBLE PRECISION :: S11` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S22` | `DOUBLE PRECISION :: S22` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S12` | `DOUBLE PRECISION :: S12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S11T` | `DOUBLE PRECISION :: S11T` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S22T` | `DOUBLE PRECISION :: S22T` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S12T` | `DOUBLE PRECISION :: S12T` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `G12` | `DOUBLE PRECISION :: G12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fmccauley-343"></a>
## `FMcCAULEY`

Source: `source/libbsam/LaRC03_UVARM_v1.f90:343` through line 358. Scope: `external`. Kind: function.

```fortran
FUNCTION FMcCAULEY(X)
```

**Purpose (source comment):** McCauley operator

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `X` | `DOUBLE PRECISION :: X` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `FMcCAULEY`. Declaration: `REAL*8 :: FMcCAULEY`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-dmkname-367"></a>
## `dmkname`

Source: `source/libbsam/LaRC03_UVARM_v1.f90:367` through line 407. Scope: `external`. Kind: function.

```fortran
character*(*) function dmkname(fname,dname,exten)
```

**Purpose (source comment):** Compose a filename directory/jobname.exten

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `fname` | `character*(*) :: fname` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dname` | `character*(*) :: dname` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `exten` | `character*(*) :: exten` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `dmkname`. Declaration: `character*(*) from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
