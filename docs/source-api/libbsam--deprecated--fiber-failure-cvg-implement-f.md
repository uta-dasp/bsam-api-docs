# `source/libbsam/deprecated/Fiber-failure-CVG-implement.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `659a6f05b5c856f86d1e9bbca5116907b5d7c7aa4af76de38251e7e2fab940af`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MATPROP3D](#routine-matprop3d-112) | `external` | 112 |
| [FINDSTEN](#routine-findsten-180) | `external` | 180 |
| [STIFFTENSOR](#routine-stifftensor-204) | `external` | 204 |
| [FAILURE](#routine-failure-256) | `external` | 256 |

<a id="routine-matprop3d-112"></a>
## `MATPROP3D`

Source: `source/libbsam/deprecated/Fiber-failure-CVG-implement.f:112` through line 171. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MATPROP3D(E1,                     XT,XTO,                     GXT,GXTO,                     CELENT,THIC,                     FXT,FGT)
```

**Purpose (source comment):** Reads material properties from input deck

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `E1` | `REAL(8) :: E1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XT` | `REAL(8) :: XT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XTO` | `REAL(8) :: XTO` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `GXT` | `REAL(8) :: GXT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `GXTO` | `REAL(8) :: GXTO` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `CELENT` | `REAL(8) :: CELENT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `THIC` | `REAL(8) :: THIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FXT` | `REAL(8) :: FXT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FGT` | `REAL(8) :: FGT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-findsten-180"></a>
## `FINDSTEN`

Source: `source/libbsam/deprecated/Fiber-failure-CVG-implement.f:180` through line 195. Scope: `external`. Kind: function.

```fortran
FUNCTION FINDSTEN(X,INnn)
```

**Purpose (source comment):** Strength Reduction

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `X` | `REAL(8) :: X` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `INnn` | `INTEGER :: Innn` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `FINDSTEN`. Declaration: `REAL(8) :: FINDSTEN`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-stifftensor-204"></a>
## `STIFFTENSOR`

Source: `source/libbsam/deprecated/Fiber-failure-CVG-implement.f:204` through line 247. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STIFFTENSOR(STIFF,NTENS,E1,E2,G12,G23,V12,V23,d1)
```

**Purpose (source comment):** Calculates constitutive tensor

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `STIFF` | `REAL(8) :: STIFF(NTENS,NTENS)` | `not declared` | `(NTENS,NTENS)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NTENS` | `INTEGER :: NTENS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `E1` | `REAL(8) :: E1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `E2` | `REAL(8) :: E2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `G12` | `REAL(8) :: G12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `G23` | `REAL(8) :: G23` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `V12` | `REAL(8) :: V12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `V23` | `REAL(8) :: V23` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `d1` | `REAL(8) :: d1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-failure-256"></a>
## `FAILURE`

Source: `source/libbsam/deprecated/Fiber-failure-CVG-implement.f:256` through line 280. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FAILURE(STRESS,NTENS,STRAIN,E1,XT,FIfT)
```

**Purpose (source comment):** Applies failure criteria

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `STRESS` | `REAL(8) :: STRESS(NTENS)` | `not declared` | `(NTENS)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NTENS` | `INTEGER :: NTENS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `STRAIN` | `REAL(8) :: STRAIN(NTENS)` | `not declared` | `(NTENS)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `E1` | `REAL(8) :: E1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XT` | `REAL(8) :: XT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FIfT` | `REAL(8) :: FIfT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
