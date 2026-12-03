# `source/libbsam/LaRC_3D-CGD.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7f9484097cb4c814856ce253a319a04804de5871d791d3d9f655df27591116c4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [FAILURE_MATRIX](#routine-failure_matrix-20) | `external` | 20 |
| [FAILURE_FIBRE](#routine-failure_fibre-156) | `external` | 156 |

<a id="routine-failure_matrix-20"></a>
## `FAILURE_MATRIX`

Source: `source/libbsam/LaRC_3D-CGD.f90:20` through line 147. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FAILURE_MATRIX(S22,S33,S12,S23,S13,             ALPHA0,eta_L,SL_is,YT_is,              FM_MAX,ALPHA_DEG_MAX_M,FLAG_M,            ST_IS,YC_IS,eta_t,            FM_BET )
```

**Purpose (source comment):** Modified: Carlos.G.Davila@nasa.gov  2/18/2010 Input S123(1)= fiber direction (1)          :S11

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `S22` | `DOUBLEPRECISION :: S22` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S33` | `DOUBLEPRECISION :: S33` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S12` | `DOUBLEPRECISION :: S12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S23` | `DOUBLEPRECISION :: S23` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `S13` | `DOUBLEPRECISION :: S13` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ALPHA0` | `DOUBLEPRECISION :: ALPHA0` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eta_L` | `DOUBLEPRECISION :: eta_L` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SL_is` | `DOUBLEPRECISION :: SL_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `YT_is` | `DOUBLEPRECISION :: YT_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FM_MAX` | `DOUBLEPRECISION :: FM_MAX` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ALPHA_DEG_MAX_M` | `DOUBLEPRECISION :: ALPHA_DEG_MAX_M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FLAG_M` | `INTEGER :: FLAG_M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ST_IS` | `DOUBLEPRECISION :: ST_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `YC_IS` | `DOUBLEPRECISION :: YC_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eta_t` | `DOUBLEPRECISION :: eta_T` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FM_BET` | `DOUBLEPRECISION :: FM_BET` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-failure_fibre-156"></a>
## `FAILURE_FIBRE`

Source: `source/libbsam/LaRC_3D-CGD.f90:156` through line 318. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FAILURE_FIBRE(S11,S22,S33,S12,S23,S13,               ALPHA0,eta_L,SL_is,YT_is,XT,XC,G12,                FF_MAX,ALPHA_DEG_MAX_F,FLAG_F,               ST_IS,YC_IS,eta_t, cut_off_S11,              norm_vector)
```

**Purpose (curated from implementation):** Evaluate3D LaRC-type fiber tension/kinking mechanisms and return controlling index, orientation and branch flag. Several strength/friction inputs are modified as working quantities.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `S11` | `DOUBLEPRECISION :: S11` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Longitudinal normal stress. (curated from implementation at the stated source location) |
| `S22` | `DOUBLEPRECISION :: S22` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Transverse normal stress. (curated from implementation at the stated source location) |
| `S33` | `DOUBLEPRECISION :: S33` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Thickness normal stress. (curated from implementation at the stated source location) |
| `S12` | `DOUBLEPRECISION :: S12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In-plane shear stress. (curated from implementation at the stated source location) |
| `S23` | `DOUBLEPRECISION :: S23` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Transverse/thickness shear stress. (curated from implementation at the stated source location) |
| `S13` | `DOUBLEPRECISION :: S13` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Longitudinal/thickness shear stress. (curated from implementation at the stated source location) |
| `ALPHA0` | `DOUBLEPRECISION :: ALPHA0` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Reference transverse fracture angle, radians in the called formulation. (curated from implementation at the stated source location) |
| `eta_L` | `DOUBLEPRECISION :: eta_L` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Longitudinal effective-stress friction parameter. (curated from implementation at the stated source location) |
| `SL_is` | `DOUBLEPRECISION :: SL_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In-situ longitudinal shear strength. (curated from implementation at the stated source location) |
| `YT_is` | `DOUBLEPRECISION :: YT_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In-situ transverse tensile strength. (curated from implementation at the stated source location) |
| `XT` | `DOUBLEPRECISION :: XT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fiber tensile strength. (curated from implementation at the stated source location) |
| `XC` | `DOUBLEPRECISION :: XC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fiber compressive strength. (curated from implementation at the stated source location) |
| `G12` | `DOUBLEPRECISION :: G12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Initial in-plane shear modulus. (curated from implementation at the stated source location) |
| `FF_MAX` | `DOUBLEPRECISION :: FF_MAX` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned controlling fiber failure index. (curated from implementation at the stated source location) |
| `ALPHA_DEG_MAX_F` | `DOUBLEPRECISION :: ALPHA_DEG_MAX_F` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Input angle-search limit and returned controlling fracture/kink angle in degrees. (curated from implementation at the stated source location) |
| `FLAG_F` | `INTEGER :: FLAG_F` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned integer branch/mode flag. (curated from implementation at the stated source location) |
| `ST_IS` | `DOUBLEPRECISION :: ST_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Transverse shear strength work value, recalculated by the implementation. (curated from implementation at the stated source location) |
| `YC_IS` | `DOUBLEPRECISION :: YC_is` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In-situ transverse compression strength work value, recalculated by the implementation. (curated from implementation at the stated source location) |
| `eta_t` | `DOUBLEPRECISION :: eta_T` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Transverse effective-stress friction parameter, recalculated by the implementation. (curated from implementation at the stated source location) |
| `cut_off_S11` | `DOUBLEPRECISION :: cut_off_S11` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Compression cutoff multiplier used to suppress part of the fiber-kinking check. (curated from implementation at the stated source location) |
| `norm_vector` | `DOUBLEPRECISION :: norm_vector(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Returned candidate crack/kink normal vector. (curated from implementation at the stated source location) |

Direct `CALL` targets: `FAILURE_MATRIX`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
