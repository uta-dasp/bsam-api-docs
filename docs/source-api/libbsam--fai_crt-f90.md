# `source/libbsam/fai_crt.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `dbf8a0e282e636d6fa6e10dce62f8f56cbec2d253769c974261b693c7b4a5132`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [FAI_CRT](#routine-fai_crt-30) | `external` | 30 |
| [cfv_calculation](#routine-cfv_calculation-3506) | `external` | 3506 |
| [D_transf](#routine-d_transf-3593) | `external` | 3593 |
| [Secant35](#routine-secant35-3675) | `external` | 3675 |
| [Tangent35](#routine-tangent35-3908) | `external` | 3908 |

<a id="routine-fai_crt-30"></a>
## `FAI_CRT`

Source: `source/libbsam/fai_crt.f90:30` through line 3497. Scope: `external`. Kind: subroutine.

```fortran
RECURSIVE SUBROUTINE FAI_CRT(failure_id, S123, e123, strength,fai, fai_norm,  T, D_tang )
```

**Purpose (curated from implementation):** Evaluate a selected static, cohesive or fatigue law from packed material/state inputs. This recursive routine also depends on module loading/solver state and its output slot meanings vary by criterion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `failure_id` | `INTEGER :: failure_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ID in FAILURE collection. (curated from implementation at the stated source location) |
| `S123` | `REAL(8) :: S123(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | Six-component material stress/traction working vector, packing depends on criterion. (curated from implementation at the stated source location) |
| `e123` | `REAL(8) :: e123(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | Six-component strain/separation working vector, packing depends on criterion. (curated from implementation at the stated source location) |
| `strength` | `REAL(8) :: strength(40)` | `not declared` | `(40)` | required / not marked OPTIONAL | 40-entry property/state vector prepared by MAT_STRNG and callers. (curated from implementation at the stated source location) |
| `fai` | `REAL(8), INTENT(OUT) :: fai(40)` | `OUT` | `(40)` | required / not marked OPTIONAL | 40-entry criterion-specific results including indices, damage and fatigue quantities. (curated from implementation at the stated source location) |
| `fai_norm` | `real(8) :: fai_norm(3,2)` | `not declared` | `(3,2)` | required / not marked OPTIONAL | 3x2 array of candidate crack normals/directions. (curated from implementation at the stated source location) |
| `T` | `real(8), optional :: T(3)` | `not declared` | `(3)` | optional; see declaration | Optional three-component traction work/result array. (curated from implementation at the stated source location) |
| `D_tang` | `real(8), optional :: D_tang(3,3)` | `not declared` | `(3,3)` | optional; see declaration | Optional3x3 matrix, used as incoming transformation and/or tangent work depending on branch. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `class_interface_material`, `constants_m`, `failure_m`, `file_io_m`, `iterload_m`, `material_m`, `process_m`, `Solve_m`, `sys`.

Direct `CALL` targets: `bi_lin_tsl`, `D_transf`, `dsec_ce_fract`, `dspevd`, `dstat_fract_cr_ce`, `dtang_ce_fract`, `FAI_CRT`, `FAILURE_FIBRE`, `FAILURE_MATRIX`, `JC_ref_from_sel_tlaw`, `larc03`, `matrix_vect_mul`, `MODT`, `pause`, `Secant35`, `STIFFNUM`, `Tangent35`, `tlaws_iso_damage`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-cfv_calculation-3506"></a>
## `cfv_calculation`

Source: `source/libbsam/fai_crt.f90:3506` through line 3587. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE cfv_calculation(failure_id, FAI,flev,fmod,cfv_vol, cfv_max, strength)
```

**Purpose (curated from implementation):** Convert load-level failure-volume curves into critical failure volume measures for each selected mode.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `failure_id` | `integer :: failure_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | CFV criterion collection ID. (curated from implementation at the stated source location) |
| `FAI` | `real(8) :: fai(40)` | `not declared` | `(40)` | required / not marked OPTIONAL | Packed in/out failure/state vector. (curated from implementation at the stated source location) |
| `flev` | `integer :: flev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Array dimension for failure-load levels. (curated from implementation at the stated source location) |
| `fmod` | `integer :: fmod` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Array dimension for failure modes. (curated from implementation at the stated source location) |
| `cfv_vol` | `real(8) :: cfv_vol(flev+1,fmod)` | `not declared` | `(flev+1,fmod)` | required / not marked OPTIONAL | Volume-versus-level data with dimensions(flev+1,fmod). (curated from implementation at the stated source location) |
| `cfv_max` | `real(8) :: cfv_max(fmod)` | `not declared` | `(fmod)` | required / not marked OPTIONAL | Maximum/reference index for each mode. (curated from implementation at the stated source location) |
| `strength` | `real(8) :: strength(40)` | `not declared` | `(40)` | required / not marked OPTIONAL | Packed material vector; slot10 supplies ply thickness in spacing-volume calculation. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `failure_m`, `material_m`.

Direct `CALL` targets: `LGAMA`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-d_transf-3593"></a>
## `D_transf`

Source: `source/libbsam/fai_crt.f90:3593` through line 3647. Scope: `external`. Kind: subroutine.

```fortran
subroutine   D_transf(displ_jump,normal, D)
```

**Purpose (curated from implementation):** Construct a3D normal/tangential transformation from a displacement jump and unit normal. The fallback tangent construction should be checked when tangential jump is near zero.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `displ_jump` | `Real(8) :: displ_jump(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Three-component global displacement jump. (curated from implementation at the stated source location) |
| `normal` | `Real(8) :: normal(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Unit interface normal. (curated from implementation at the stated source location) |
| `D` | `Real(8) :: D(3,3)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Returned3x3 matrix with normal/tangent vectors stored as rows. (curated from implementation at the stated source location) |

Direct `CALL` targets: `v_cross3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-secant35-3675"></a>
## `Secant35`

Source: `source/libbsam/fai_crt.f90:3675` through line 3903. Scope: `external`. Kind: subroutine.

```fortran
Subroutine Secant35(del_i3, normal,damg, R_load,                Ksh, K33, yt, yc,  slis, GIc, GIIc, etta, kappa, gap,               Dsec, Tau, Bet, FAI,                Dtotal, nu, DTime, fatigue_parameters, cycles_incr, davila, del_i )
```

**Purpose (source comment):** Subroutine for secant modulus for type 35. IF(enorm>=0) THEN ! Modified BET calculation for Ksh and K33

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `del_i3` | `Real(8) :: del_i3(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | input displacement jump vector |
| `normal` | `Real(8) :: normal(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | input displacement jump vector |
| `damg` | `Real(8) :: Damg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `R_load` | `real(8) :: R_load` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Ksh` | `Real(8) :: Ksh` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `K33` | `Real(8) :: K33` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `yt` | `Real(8) :: yt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `yc` | `Real(8) :: yc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `slis` | `Real(8) :: slis` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `GIc` | `Real(8) :: GIc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `GIIc` | `Real(8) :: GIIc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `etta` | `Real(8) :: etta` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `kappa` | `Real(8) :: kappa` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `gap` | `real(8) :: gap` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | gap- interpenetration |
| `Dsec` | `Real(8) :: Dsec(3,3)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | secant modulus and stress outputs |
| `Tau` | `Real(8) :: tau(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | secant modulus and stress outputs |
| `Bet` | `real(8) :: Bet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mode mixity output |
| `FAI` | `real(8) :: FAI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | an array of exchange parameters including damage variable and fatigue required parameters |
| `Dtotal` | `real(8) :: Dtotal` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | old damage variable , relax time and time  |
| `nu` | `real(8) :: nu` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | old damage variable , relax time and time  |
| `DTime` | `real(8) :: DTime` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | old damage variable , relax time and time  |
| `fatigue_parameters` | `logical :: fatigue_parameters` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cycles_incr` | `real(8) :: cycles_incr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `davila` | `integer :: davila` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `del_i` | `real(8) :: del_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | gap- interpenetration |

Direct `CALL` targets: `damping_dstat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-tangent35-3908"></a>
## `Tangent35`

Source: `source/libbsam/fai_crt.f90:3908` through line 3965. Scope: `external`. Kind: subroutine.

```fortran
Subroutine Tangent35(del_i3, T, R,              Ksh, K33, yt, yc,  slis, GIc, GIIc, etta, kappa, gap,               dtang,                nu, DTime, D_t3, normal, FAI, cycles_incr, davila, del_n  )
```

**Purpose (source comment):** Subroutine for tangent modulus for type 35. It operates in global xyz  coordinate system

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `del_i3` | `real(8) :: del_i3(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `T` | `Real(8) :: T(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | input displacement jump vector |
| `R` | `real(8) :: R` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Ksh` | `Real(8) :: Ksh` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `K33` | `Real(8) :: K33` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `yt` | `Real(8) :: yt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `yc` | `Real(8) :: yc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `slis` | `Real(8) :: slis` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `GIc` | `Real(8) :: GIc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `GIIc` | `Real(8) :: GIIc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `etta` | `Real(8) :: etta` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `kappa` | `Real(8) :: kappa` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mat parameters, kappa - friction |
| `gap` | `real(8) :: gap` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mode mixity output, normal displacement and allowed interpenetration gap |
| `dtang` | `double precision :: dtang(3,3)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nu` | `real(8) :: nu` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | old damage variable , relax time and time  |
| `DTime` | `real(8) :: DTime` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | old damage variable , relax time and time  |
| `D_t3` | `real(8) :: D_t3(3,3)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `normal` | `real(8) :: normal(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FAI` | `real(8) :: FAI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | an array of exchange parameters including damage variable and fatigue required parameters     |
| `cycles_incr` | `real(8) :: cycles_incr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `davila` | `integer :: davila` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `del_n` | `real(8) :: del_n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | mode mixity output, normal displacement and allowed interpenetration gap |

Direct `CALL` targets: `Secant35`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
