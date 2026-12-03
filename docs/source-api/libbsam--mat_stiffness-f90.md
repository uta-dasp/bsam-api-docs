# `source/libbsam/mat_stiffness.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `57726f60b6c0bebc5874dc0b0fcff062ed8fcfbbaa2aadcb5248aadbd5684bdc`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [mat_stf_init](#routine-mat_stf_init-30) | `mat_stiffness` | 30 |
| [mat_stf_dam](#routine-mat_stf_dam-1012) | `mat_stiffness` | 1012 |
| [max_princ_stress](#routine-max_princ_stress-1793) | `mat_stiffness` | 1793 |
| [max_princ_shear_stress](#routine-max_princ_shear_stress-1845) | `mat_stiffness` | 1845 |
| [nlscompression](#routine-nlscompression-1899) | `mat_stiffness` | 1899 |
| [FAILURE_FIBRE_NLS](#routine-failure_fibre_nls-1970) | `mat_stiffness` | 1970 |
| [ROTATION6by6](#routine-rotation6by6-2143) | `mat_stiffness` | 2143 |
| [D_FOR_CDM](#routine-d_for_cdm-2175) | `mat_stiffness` | 2175 |

<a id="routine-mat_stf_init-30"></a>
## `mat_stf_init`

Source: `source/libbsam/mat_stiffness.f90:30` through line 1000. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
subroutine mat_stf_init(mat_idx, fail_idx, eps123, args, cmat123_init, Enm123, cmat_tang)
```

**Purpose (curated from implementation):** Build undamaged material-frame secant stiffness and nonmechanical strain, allowing nonlinear shear; return tangent correction relative to secant.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `mat_idx` | `integer, intent(in) :: mat_idx` | `in` | `scalar / see type` | required / not marked OPTIONAL | Material collection ID. (curated from implementation at the stated source location) |
| `fail_idx` | `integer, intent(in) :: fail_idx` | `in` | `scalar / see type` | required / not marked OPTIONAL | Associated failure criterion ID. (curated from implementation at the stated source location) |
| `eps123` | `real(8), intent(inout) :: eps123(:)` | `inout` | `(:)` | required / not marked OPTIONAL | Total material strain on entry, converted to mechanical strain by subtracting nonmechanical contributions. (curated from implementation at the stated source location) |
| `args` | `real(8) :: args(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Packed real controls: (deltaT, moisture, material-point index, fiber volume fraction). (curated from implementation at the stated source location) |
| `cmat123_init` | `real(8), intent(inout) :: cmat123_init(:,:)` | `inout` | `(:,:)` | required / not marked OPTIONAL | Material-frame6x6 undamaged/secant stiffness matrix. (curated from implementation at the stated source location) |
| `Enm123` | `real(8), intent(inout) :: Enm123(:)` | `inout` | `(:)` | required / not marked OPTIONAL | Six-component nonmechanical strain, with load conjugates already applied (for example alpha*deltaT). (curated from implementation at the stated source location) |
| `cmat_tang` | `real(8) :: cmat_tang(6,6)` | `not declared` | `(6,6)` | required / not marked OPTIONAL | 6x6 tangent-minus-secant correction; add it to the secant matrix for the stated Newton stiffness. (curated from implementation at the stated source location) |

Direct `CALL` targets: `Pause`, `pause`, `usf_val`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mat_stf_dam-1012"></a>
## `mat_stf_dam`

Source: `source/libbsam/mat_stiffness.f90:1012` through line 1785. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
subroutine mat_stf_dam(mat_idx, fail_idx, eps123, sig123_init, args, cmat123_dam, fibdam, cmat_tang_0,epsp,eqvp)
```

**Purpose (curated from implementation):** Apply fiber damage or plasticity to the current material stiffness and update working history/tangent values.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `mat_idx` | `integer, intent(in) :: mat_idx` | `in` | `scalar / see type` | required / not marked OPTIONAL | Material collection ID. (curated from implementation at the stated source location) |
| `fail_idx` | `integer, intent(in) :: fail_idx` | `in` | `scalar / see type` | required / not marked OPTIONAL | Associated failure criterion ID. (curated from implementation at the stated source location) |
| `eps123` | `real(8) :: eps123(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Mechanical strain in material coordinates. (curated from implementation at the stated source location) |
| `sig123_init` | `real(8) :: sig123_init(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Undamaged stress in material coordinates. (curated from implementation at the stated source location) |
| `args` | `real(8) :: args(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Packed controls: (deltaT, previous-step maximum fiber damage, element volume, moisture, point index, fiber volume fraction). (curated from implementation at the stated source location) |
| `cmat123_dam` | `real(8), intent(inout) :: cmat123_dam(:,:)` | `inout` | `(:,:)` | required / not marked OPTIONAL | Input undamaged stiffness, overwritten by damaged stiffness. (curated from implementation at the stated source location) |
| `fibdam` | `real(8) :: fibdam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fiber damage state/work value carried across iteration. (curated from implementation at the stated source location) |
| `cmat_tang_0` | `real(8) :: cmat_tang_0(6,6)` | `not declared` | `(6,6)` | required / not marked OPTIONAL | Incoming tangent correction from initialization, replaced by combined nonlinear/damage correction. (curated from implementation at the stated source location) |
| `epsp` | `real(8) :: epsp(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | Six-component plastic strain state. (curated from implementation at the stated source location) |
| `eqvp` | `real(8) :: eqvp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Accumulated equivalent plastic strain. (curated from implementation at the stated source location) |

Direct `CALL` targets: `D_FOR_CDM`, `fai_crt`, `FAI_CRT`, `MAT_FAI`, `MAT_STRNG`, `max_princ_shear_stress`, `max_princ_stress`, `mises`, `nlscompression`, `Pause`, `pause`, `rotation6by6`, `usf_val`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-max_princ_stress-1793"></a>
## `max_princ_stress`

Source: `source/libbsam/mat_stiffness.f90:1793` through line 1836. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
subroutine max_princ_stress(sig123_init, XT, XC, FAI)
```

**Purpose (source comment):** Determine max principle stress AND failure index.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sig123_init` | `real(8) :: sig123_init(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | pristine stress field |
| `XT` | `real(8) :: XT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tensile and compressive strength |
| `XC` | `real(8) :: XC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tensile and compressive strength |
| `FAI` | `real(8) :: FAI(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | failure index |

Direct `CALL` targets: `dspevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-max_princ_shear_stress-1845"></a>
## `max_princ_shear_stress`

Source: `source/libbsam/mat_stiffness.f90:1845` through line 1891. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
subroutine max_princ_shear_stress(sig123_init, XT, XC, FAI)
```

**Purpose (source comment):** Determine max principle stress with shear AND failure index

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sig123_init` | `real(8) :: sig123_init(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | pristine stress field |
| `XT` | `real(8) :: XT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tensile and compressive strength |
| `XC` | `real(8) :: XC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tensile and compressive strength |
| `FAI` | `real(8) :: FAI(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | failure index |

Direct `CALL` targets: `dspevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-nlscompression-1899"></a>
## `nlscompression`

Source: `source/libbsam/mat_stiffness.f90:1899` through line 1962. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
subroutine nlscompression(s123, strength, FAI, cutoff, numat, gamma_m)
```

**Purpose (curated from implementation):** Prepare LaRC-derived friction/strength data and call the nonlinear-shear fiber compression criterion; intended for named bulk type999.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `s123` | `real(8) :: s123(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | Six-component undamaged material stress. (curated from implementation at the stated source location) |
| `strength` | `real(8) :: strength(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Packed material strength/property vector. (curated from implementation at the stated source location) |
| `FAI` | `real(8) :: FAI(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Failure work/result vector, with index in slot1, controlling angle in slot3 and compression flag in slot6. (curated from implementation at the stated source location) |
| `cutoff` | `real(8) :: cutoff` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fiber compression cutoff supplied to underlying criterion. (curated from implementation at the stated source location) |
| `numat` | `type(material), pointer :: numat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pointer to named bulk material containing nonlinear shear function. (curated from implementation at the stated source location) |
| `gamma_m` | `real(8) :: gamma_m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned nonlinear shear working strain. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `constants_m`.

Direct `CALL` targets: `FAILURE_FIBRE_NLS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-failure_fibre_nls-1970"></a>
## `FAILURE_FIBRE_NLS`

Source: `source/libbsam/mat_stiffness.f90:1970` through line 2140. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
SUBROUTINE FAILURE_FIBRE_NLS (S11,S22,S33,S12,S23,S13,                                  ALPHA0,eta_L,SL_is,YT_is,XT,XC,G12,                            FF_MAX,ALPHA_DEG_MAX_F,FLAG_F,                                 ST_IS,YC_IS,eta_t, cut_off_S11,                     numat, gamma_m)
```

**Purpose (curated from implementation):** Evaluate the nonlinear-shear variant of the fiber compression/kinking criterion using a type999 material shear curve.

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
| `numat` | `type(material), pointer :: numat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pointer to initialized named bulk material, supplying nonlinear shear inverse evaluation. (curated from implementation at the stated source location) |
| `gamma_m` | `DOUBLEPRECISION :: gamma_m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonlinear shear strain/work value returned from the misaligned-frame calculation. (curated from implementation at the stated source location) |

Direct `CALL` targets: `FAILURE_MATRIX`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-rotation6by6-2143"></a>
## `ROTATION6by6`

Source: `source/libbsam/mat_stiffness.f90:2143` through line 2171. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
SUBROUTINE ROTATION6by6(Q, alf)
```

**Purpose (curated from implementation):** Construct the6x6 engineering-strain-style planar rotation matrix used in the nonlinear fiber calculation; factors of2 distinguish it from a tensor-component matrix.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Q` | `REAL(8) :: Q(6,6)` | `not declared` | `(6,6)` | required / not marked OPTIONAL | Returned6x6 transformation matrix. (curated from implementation at the stated source location) |
| `alf` | `REAL(8) :: alf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Rotation angle in radians; this low-level routine does not convert degrees. (curated from implementation at the stated source location) |

<a id="routine-d_for_cdm-2175"></a>
## `D_FOR_CDM`

Source: `source/libbsam/mat_stiffness.f90:2175` through line 2247. Scope: `mat_stiffness`. Kind: subroutine.

```fortran
SUBROUTINE D_FOR_CDM(FAI,STRENGth,celent,E1, D1T,DD1T)
```

**Purpose (source comment):** This encapsulated the d1 and d1T calculation to enable tangent calculation. something is wront with that TANGENT

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `FAI` | `real(8) :: FAI(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `STRENGth` | `real(8) :: strength(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `celent` | `real(8) :: celent` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | misc. working parameters (I(3) = strain invariants) |
| `E1` | `real(8) :: E1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | misc. working parameters (I(3) = strain invariants) |
| `D1T` | `real(8) :: d1t` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | misc. working parameters (I(3) = strain invariants) |
| `DD1T` | `real(8) :: dd1t` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | misc. working parameters (I(3) = strain invariants) |
