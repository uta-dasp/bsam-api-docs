# `source/libbsam/pligcoe_bsam.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `e499b920a502afe55de28698a267d5142bbbeb73907f0df404f8bdd2ae157195`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [umat](#routine-umat-27) | `external` | 27 |
| [bi_lin_tsl](#routine-bi_lin_tsl-181) | `external` | 181 |
| [tlaws_iso_damage](#routine-tlaws_iso_damage-208) | `external` | 208 |
| [store_ds](#routine-store_ds-298) | `external` | 298 |
| [tract_points_iso_damage](#routine-tract_points_iso_damage-337) | `external` | 337 |
| [sort_ds](#routine-sort_ds-380) | `external` | 380 |
| [sort_arr](#routine-sort_arr-401) | `external` | 401 |
| [vect_any](#routine-vect_any-426) | `external` | 426 |
| [d2tsep_point](#routine-d2tsep_point-451) | `external` | 451 |
| [drefs_from_tlaw](#routine-drefs_from_tlaw-472) | `external` | 472 |
| [JC_ref_pangle](#routine-jc_ref_pangle-499) | `external` | 499 |
| [JC_ref_from_sel_tlaw](#routine-jc_ref_from_sel_tlaw-524) | `external` | 524 |
| [upd_tlaw_no](#routine-upd_tlaw_no-541) | `external` | 541 |
| [upd_tlaw_no_intp](#routine-upd_tlaw_no_intp-561) | `external` | 561 |
| [JC_from_tlaw](#routine-jc_from_tlaw-586) | `external` | 586 |
| [sel_sol_interval](#routine-sel_sol_interval-609) | `external` | 609 |
| [extract_crit_line_seg](#routine-extract_crit_line_seg-658) | `external` | 658 |
| [dstat_fract_cr_ce](#routine-dstat_fract_cr_ce-684) | `external` | 684 |
| [prevent_healing](#routine-prevent_healing-756) | `external` | 756 |
| [dtang_ce_fract](#routine-dtang_ce_fract-771) | `external` | 771 |
| [dsec_ce_fract](#routine-dsec_ce_fract-835) | `external` | 835 |
| [sel_ind_d0_d_i](#routine-sel_ind_d0_d_i-905) | `external` | 905 |
| [trim_double](#routine-trim_double-944) | `external` | 944 |
| [damping_dstat](#routine-damping_dstat-965) | `external` | 965 |
| [dstat_newton_raphson](#routine-dstat_newton_raphson-991) | `external` | 991 |
| [fract_crit](#routine-fract_crit-1050) | `external` | 1050 |
| [initialize_vector](#routine-initialize_vector-1130) | `external` | 1130 |
| [initialize_vector_int](#routine-initialize_vector_int-1149) | `external` | 1149 |
| [initialize_matrix_3d](#routine-initialize_matrix_3d-1168) | `external` | 1168 |
| [initialize_matrix](#routine-initialize_matrix-1191) | `external` | 1191 |
| [matrix_mul](#routine-matrix_mul-1214) | `external` | 1214 |
| [matrix_vect_mul](#routine-matrix_vect_mul-1239) | `external` | 1239 |
| [get_tsl_rparams](#routine-get_tsl_rparams-1261) | `external` | 1261 |
| [brac](#routine-brac-1295) | `external` | 1295 |
| [funcmapping](#routine-funcmapping-1309) | `external` | 1309 |
| [SDVINI](#routine-sdvini-1411) | `external` | 1411 |

<a id="routine-umat-27"></a>
## `umat`

Source: `source/libbsam/pligcoe_bsam.f90:27` through line 176. Scope: `external`. Kind: subroutine.

```fortran
subroutine umat(tau,statev,ddsdde,sse,spd,scd,rpl,ddsddt,                                     drplde,drpldt,stran,dstran,time,dtime,temp,dtemp,                                   predef,dpred,cmname,ndi,nshr,ntens,nstatv,props,                                    nprops,coords,drot,pnewdt,celent,dfgrd0,dfgrd1,                                     noel,npt,layer,kspt,kstep,kinc)
```

**Purpose (curated from implementation):** Retained cohesive UMAT-style adapter. Its external table hooks and original tangent call are not fully compatible with the later BSAM helper adaptations; use current BSAM FAI_CRT dispatch rather than treating this as a validated standalone external API.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tau` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(ntens)` | required / not marked OPTIONAL | Output cohesive traction vector. (curated from implementation at the stated source location) |
| `statev` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(nstatv)` | required / not marked OPTIONAL | Damage/history state; slot 2  is scalar damage, slots 3/4 support thickness mapping. (curated from implementation at the stated source location) |
| `ddsdde` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(ntens,ntens)` | required / not marked OPTIONAL | Output cohesive numerical tangent. (curated from implementation at the stated source location) |
| `sse` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `spd` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `scd` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `rpl` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `ddsddt` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(ntens)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `drplde` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(ntens)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `drpldt` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `stran` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(ntens)` | required / not marked OPTIONAL | Beginning generalized strain/jump-over-length vector. (curated from implementation at the stated source location) |
| `dstran` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(ntens)` | required / not marked OPTIONAL | Increment of that vector. (curated from implementation at the stated source location) |
| `time` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(2)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `dtime` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Pseudo-time increment for damage relaxation. (curated from implementation at the stated source location) |
| `temp` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `dtemp` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `predef` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `dpred` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `cmname` | `character*80 :: cmname` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `ndi` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `nshr` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `ntens` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Number of traction/jump components. (curated from implementation at the stated source location) |
| `nstatv` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | State-array length. (curated from implementation at the stated source location) |
| `props` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(nprops)` | required / not marked OPTIONAL | For 7properties:(GIc,GIIc,sigc,tauc,KI,etaBK,initial damage); for 2properties:(etaBK,initial damage) plus external law tables. (curated from implementation at the stated source location) |
| `nprops` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Property array length, controls 2- or 7-value branch. (curated from implementation at the stated source location) |
| `coords` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(3)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `drot` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `pnewdt` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `celent` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Characteristic length multiplying(stran+dstran) into displacement jump. (curated from implementation at the stated source location) |
| `dfgrd0` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `dfgrd1` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `noel` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Element label used by helper diagnostics. (curated from implementation at the stated source location) |
| `npt` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `layer` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `kspt` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `kstep` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Retained external-material callback argument; not read or assigned in the shown adapter body. (curated from implementation at the stated source location) |
| `kinc` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Increment index;1 initializes stored damage. (curated from implementation at the stated source location) |

Direct `CALL` targets: `bi_lin_tsl`, `dsec_ce_fract`, `dstat_fract_cr_ce`, `dtang_ce_fract`, `funcmapping`, `get_tsl_rparams`, `JC_ref_from_sel_tlaw`, `matrix_vect_mul`, `tlaws_iso_damage`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-bi_lin_tsl-181"></a>
## `bi_lin_tsl`

Source: `source/libbsam/pligcoe_bsam.f90:181` through line 203. Scope: `external`. Kind: subroutine.

```fortran
subroutine bi_lin_tsl(JIC,JIIC,sigc,tauc,kI,tlawI,tlawS,ntpoints,d_csum)
```

**Purpose (curated from implementation):** Construct three-point modeI and shear bilinear traction-separation laws with final separation2*Gc/strength and onset separation strength/penalty.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `JIC` | `double precision :: JIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI fracture energy. (curated from implementation at the stated source location) |
| `JIIC` | `double precision :: JIIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shear fracture energy. (curated from implementation at the stated source location) |
| `sigc` | `double precision :: sigc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI peak traction. (curated from implementation at the stated source location) |
| `tauc` | `double precision :: tauc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shear peak traction. (curated from implementation at the stated source location) |
| `kI` | `double precision :: kI` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Initial modeI penalty stiffness; the shown helper also uses it for shear onset. (curated from implementation at the stated source location) |
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Returned modeI array with columns(separation,traction). (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Returned shear array with columns(separation,traction). (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Array row count; helper writes rows2 and3, requiring at least3. (curated from implementation at the stated source location) |
| `d_csum` | `double precision :: d_csum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Returned cumulative damage-reference coordinates, final reference set to1. (curated from implementation at the stated source location) |

<a id="routine-tlaws_iso_damage-208"></a>
## `tlaws_iso_damage`

Source: `source/libbsam/pligcoe_bsam.f90:208` through line 294. Scope: `external`. Kind: subroutine.

```fortran
subroutine tlaws_iso_damage(tlawIall,tlawSall,                         d_csum_all,max_tpoints,ntpointsI,ntpointsS,                             ntpoints)
```

**Purpose (curated from implementation):** Resample modeI and shear traction-separation curves onto a shared cumulative-damage coordinate sequence so slope changes in either curve are retained.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlawIall` | `double precision :: tlawIall(max_tpoints,2)` | `not declared` | `(max_tpoints,2)` | required / not marked OPTIONAL | In/out modeI law storage, columns(separation,traction). (curated from implementation at the stated source location) |
| `tlawSall` | `double precision :: tlawSall(max_tpoints,2)` | `not declared` | `(max_tpoints,2)` | required / not marked OPTIONAL | In/out shear law storage, same convention. (curated from implementation at the stated source location) |
| `d_csum_all` | `double precision :: d_csum_all(max_tpoints)` | `not declared` | `(max_tpoints)` | required / not marked OPTIONAL | Returned common damage-reference coordinates. (curated from implementation at the stated source location) |
| `max_tpoints` | `integer :: max_tpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Capacity of the input/output law storage. (curated from implementation at the stated source location) |
| `ntpointsI` | `integer :: ntpointsI` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Input modeI knot count. (curated from implementation at the stated source location) |
| `ntpointsS` | `integer :: ntpointsS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Input shear knot count. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned shared knot count. (curated from implementation at the stated source location) |

Direct `CALL` targets: `drefs_from_tlaw`, `JC_from_tlaw`, `sort_ds`, `store_ds`, `tract_points_iso_damage`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-store_ds-298"></a>
## `store_ds`

Source: `source/libbsam/pligcoe_bsam.f90:298` through line 333. Scope: `external`. Kind: subroutine.

```fortran
subroutine store_ds(d_csumI,ntpointsI,d_csumS,ntpointsS,d_csum_aux,ntpoints_aux,ntpoints)
```

**Purpose (curated from implementation):** Merge unique internal cumulative-damage coordinates from two laws into working storage, preserving the zero/onset/end reference arrangement.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_csumI` | `double precision :: d_csumI(ntpointsI)` | `not declared` | `(ntpointsI)` | required / not marked OPTIONAL | ModeI cumulative damage coordinates. (curated from implementation at the stated source location) |
| `ntpointsI` | `integer :: ntpointsI` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI knot count. (curated from implementation at the stated source location) |
| `d_csumS` | `double precision :: d_csumS(ntpointsS)` | `not declared` | `(ntpointsS)` | required / not marked OPTIONAL | Shear cumulative damage coordinates. (curated from implementation at the stated source location) |
| `ntpointsS` | `integer :: ntpointsS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shear knot count. (curated from implementation at the stated source location) |
| `d_csum_aux` | `double precision :: d_csum_aux(ntpoints_aux)` | `not declared` | `(ntpoints_aux)` | required / not marked OPTIONAL | Returned merged working array, not yet sorted. (curated from implementation at the stated source location) |
| `ntpoints_aux` | `integer :: ntpoints_aux` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working-array capacity. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned number of merged reference points. (curated from implementation at the stated source location) |

Direct `CALL` targets: `initialize_vector`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-tract_points_iso_damage-337"></a>
## `tract_points_iso_damage`

Source: `source/libbsam/pligcoe_bsam.f90:337` through line 374. Scope: `external`. Kind: subroutine.

```fortran
subroutine tract_points_iso_damage(d_csum_sorted,ntpoints,JC,d_csum_or,tlaw_or,ntpoints_or,tlaw_out)
```

**Purpose (curated from implementation):** Interpolate a traction-separation law at a common sequence of cumulative-damage references using fracture-energy geometry.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_csum_sorted` | `double precision :: d_csum_sorted(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Target sorted damage-reference coordinates. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Target knot count. (curated from implementation at the stated source location) |
| `JC` | `double precision :: JC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Total fracture energy of the source law. (curated from implementation at the stated source location) |
| `d_csum_or` | `double precision :: d_csum_or(ntpoints_or)` | `not declared` | `(ntpoints_or)` | required / not marked OPTIONAL | Original law damage-reference coordinates. (curated from implementation at the stated source location) |
| `tlaw_or` | `double precision :: tlaw_or(ntpoints_or,2)` | `not declared` | `(ntpoints_or,2)` | required / not marked OPTIONAL | Original law knots with columns(separation,traction). (curated from implementation at the stated source location) |
| `ntpoints_or` | `integer :: ntpoints_or` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Original knot count. (curated from implementation at the stated source location) |
| `tlaw_out` | `double precision :: tlaw_out(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Returned resampled law. (curated from implementation at the stated source location) |

Direct `CALL` targets: `d2tsep_point`, `sel_ind_d0_d_i`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sort_ds-380"></a>
## `sort_ds`

Source: `source/libbsam/pligcoe_bsam.f90:380` through line 396. Scope: `external`. Kind: subroutine.

```fortran
subroutine sort_ds(d_csum_aux,ntpoints_aux,d_csum_aux_sorted,ntpoints)
```

**Purpose (curated from implementation):** Copy the retained damage-reference coordinates into output storage and sort ascending.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_csum_aux` | `double precision :: d_csum_aux(ntpoints_aux)` | `not declared` | `(ntpoints_aux)` | required / not marked OPTIONAL | Unsorted merged coordinates. (curated from implementation at the stated source location) |
| `ntpoints_aux` | `integer :: ntpoints_aux` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Input storage capacity. (curated from implementation at the stated source location) |
| `d_csum_aux_sorted` | `double precision :: d_csum_aux_sorted(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Sorted output coordinates. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of retained coordinates to copy/sort. (curated from implementation at the stated source location) |

Direct `CALL` targets: `sort_arr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sort_arr-401"></a>
## `sort_arr`

Source: `source/libbsam/pligcoe_bsam.f90:401` through line 421. Scope: `external`. Kind: subroutine.

```fortran
subroutine sort_arr(arr,adim)
```

**Purpose (curated from implementation):** Insertion-sort a real array into ascending order in place.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `double precision :: arr(adim)` | `not declared` | `(adim)` | required / not marked OPTIONAL | Real array whose order is modified. (curated from implementation at the stated source location) |
| `adim` | `integer :: adim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Array length. (curated from implementation at the stated source location) |

<a id="routine-vect_any-426"></a>
## `vect_any`

Source: `source/libbsam/pligcoe_bsam.f90:426` through line 446. Scope: `external`. Kind: function.

```fortran
function vect_any(vect,vdim,val)
```

**Purpose (curated from implementation):** Test whether any real array entry is within absolute tolerance1e-15 of a target value.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `vect` | `double precision :: vect(vdim)` | `not declared` | `(vdim)` | required / not marked OPTIONAL | Real values to search. (curated from implementation at the stated source location) |
| `vdim` | `integer :: vdim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Array length. (curated from implementation at the stated source location) |
| `val` | `double precision :: val` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Target real value. (curated from implementation at the stated source location) |

Return: `vect_any`. Declaration: `logical :: vect_any`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-d2tsep_point-451"></a>
## `d2tsep_point`

Source: `source/libbsam/pligcoe_bsam.f90:451` through line 467. Scope: `external`. Kind: subroutine.

```fortran
subroutine d2tsep_point(d_i,JC,xref,vref,tsep_point_i)
```

**Purpose (curated from implementation):** Map a cumulative damage increment to a point along a traction-separation line segment by a fracture-energy area relation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Damage-reference increment relative to segment start. (curated from implementation at the stated source location) |
| `JC` | `double precision :: JC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Total reference fracture energy. (curated from implementation at the stated source location) |
| `xref` | `double precision :: xref(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Starting point(separation,traction). (curated from implementation at the stated source location) |
| `vref` | `double precision :: vref(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Segment direction(delta separation,delta traction). (curated from implementation at the stated source location) |
| `tsep_point_i` | `double precision :: tsep_point_i(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Returned point(separation,traction). (curated from implementation at the stated source location) |

<a id="routine-drefs_from_tlaw-472"></a>
## `drefs_from_tlaw`

Source: `source/libbsam/pligcoe_bsam.f90:472` through line 494. Scope: `external`. Kind: subroutine.

```fortran
subroutine drefs_from_tlaw(tlaw,ntpoints,d_sum)
```

**Purpose (curated from implementation):** Compute normalized cumulative dissipation/damage-reference coordinates from traction-separation polygon segments.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlaw` | `double precision :: tlaw(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Law knots with columns(separation,traction). (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Knot count. (curated from implementation at the stated source location) |
| `d_sum` | `double precision :: d_sum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Returned cumulative references normalized by total fracture energy. (curated from implementation at the stated source location) |

Direct `CALL` targets: `initialize_vector`, `JC_from_tlaw`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-jc_ref_pangle-499"></a>
## `JC_ref_pangle`

Source: `source/libbsam/pligcoe_bsam.f90:499` through line 519. Scope: `external`. Kind: subroutine.

```fortran
subroutine JC_ref_pangle(p_angle,JC_ref_bnds,theta_bnds,JC_ref)
```

**Purpose (curated from implementation):** Interpolate three directional fracture energies between angular bounds using cosine-squared/sine-squared weights of the normalized angle.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `p_angle` | `double precision :: p_angle` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Physical angle in the same units as theta_bnds. (curated from implementation at the stated source location) |
| `JC_ref_bnds` | `double precision :: JC_ref_bnds(3,2)` | `not declared` | `(3,2)` | required / not marked OPTIONAL | 3x 2 array of directional energy values at lower/upper angles. (curated from implementation at the stated source location) |
| `theta_bnds` | `double precision :: theta_bnds(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Two angle bounds; must have nonzero difference. (curated from implementation at the stated source location) |
| `JC_ref` | `double precision :: JC_ref(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Returned three interpolated directional energies. (curated from implementation at the stated source location) |

<a id="routine-jc_ref_from_sel_tlaw-524"></a>
## `JC_ref_from_sel_tlaw`

Source: `source/libbsam/pligcoe_bsam.f90:524` through line 536. Scope: `external`. Kind: subroutine.

```fortran
subroutine JC_ref_from_sel_tlaw(tlawI,tlawS,ntpoints,JC_dir,no_dirs)
```

**Purpose (curated from implementation):** Calculate modeI and shear critical energy release rates from selected law shapes.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | ModeI traction-separation knots. (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Shear traction-separation knots. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared knot count. (curated from implementation at the stated source location) |
| `JC_dir` | `double precision :: JC_dir(no_dirs)` | `not declared` | `(no_dirs)` | required / not marked OPTIONAL | Returned directional fracture energies. (curated from implementation at the stated source location) |
| `no_dirs` | `integer :: no_dirs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Directional array length, expected to include modeI and shear. (curated from implementation at the stated source location) |

Direct `CALL` targets: `JC_from_tlaw`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-upd_tlaw_no-541"></a>
## `upd_tlaw_no`

Source: `source/libbsam/pligcoe_bsam.f90:541` through line 556. Scope: `external`. Kind: subroutine.

```fortran
subroutine upd_tlaw_no(tlaw_no,tlaw_no_iuse,tlaw_no_el)
```

**Purpose (curated from implementation):** Choose an element-persisted traction-law number if nonzero, otherwise use the supplied current number.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlaw_no` | `integer :: tlaw_no` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Default/current integer law number. (curated from implementation at the stated source location) |
| `tlaw_no_iuse` | `integer :: tlaw_no_iuse` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned selected integer law number. (curated from implementation at the stated source location) |
| `tlaw_no_el` | `double precision :: tlaw_no_el` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element-stored real law number, converted to integer for selection. (curated from implementation at the stated source location) |

<a id="routine-upd_tlaw_no_intp-561"></a>
## `upd_tlaw_no_intp`

Source: `source/libbsam/pligcoe_bsam.f90:561` through line 581. Scope: `external`. Kind: subroutine.

```fortran
subroutine upd_tlaw_no_intp(dstat,dstat_old,nsvars,tlaw_no,tlaw_el)
```

**Purpose (curated from implementation):** Freeze an element traction-law number when any integration-point damage first changes from zero to positive and the stored law number is still zero.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `dstat` | `double precision :: dstat(nsvars)` | `not declared` | `(nsvars)` | required / not marked OPTIONAL | Current integration-point damage array. (curated from implementation at the stated source location) |
| `dstat_old` | `double precision :: dstat_old(nsvars)` | `not declared` | `(nsvars)` | required / not marked OPTIONAL | Previous damage array. (curated from implementation at the stated source location) |
| `nsvars` | `integer :: nsvars` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Length of both damage arrays. (curated from implementation at the stated source location) |
| `tlaw_no` | `integer :: tlaw_no` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current law number to store. (curated from implementation at the stated source location) |
| `tlaw_el` | `double precision :: tlaw_el` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out element-stored law number as real. (curated from implementation at the stated source location) |

<a id="routine-jc_from_tlaw-586"></a>
## `JC_from_tlaw`

Source: `source/libbsam/pligcoe_bsam.f90:586` through line 604. Scope: `external`. Kind: subroutine.

```fortran
subroutine JC_from_tlaw(tlaw,ntpoints,JC)
```

**Purpose (curated from implementation):** Integrate the fracture energy encoded by the traction-separation line segments using triangular cross-product areas.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlaw` | `double precision :: tlaw(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Law knots with columns(separation,traction), including initial/onset points. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Knot count. (curated from implementation at the stated source location) |
| `JC` | `double precision :: JC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned total critical energy release rate. (curated from implementation at the stated source location) |

<a id="routine-sel_sol_interval-609"></a>
## `sel_sol_interval`

Source: `source/libbsam/pligcoe_bsam.f90:609` through line 653. Scope: `external`. Kind: subroutine.

```fortran
subroutine sel_sol_interval(JC,no_dirs,fract_crit_sel,                             eta_bk,tlawI,tlawS,ntpoints,d_cumsum,del_i,ndim,                        ind_d_ref,del_nc,del_sc,jelem)
```

**Purpose (curated from implementation):** Find the cumulative-damage segment bracketing a zero of the fracture criterion at the given displacement jump.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `JC` | `double precision :: JC(no_dirs)` | `not declared` | `(no_dirs)` | required / not marked OPTIONAL | Directional fracture energies. (curated from implementation at the stated source location) |
| `no_dirs` | `integer :: no_dirs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Directional energy count. (curated from implementation at the stated source location) |
| `fract_crit_sel` | `integer :: fract_crit_sel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Interaction law selector. (curated from implementation at the stated source location) |
| `eta_bk` | `double precision :: eta_bk` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | BK exponent. (curated from implementation at the stated source location) |
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | ModeI traction-separation law, columns(separation,traction). (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Shear traction-separation law, same convention. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared law knot count. (curated from implementation at the stated source location) |
| `d_cumsum` | `double precision :: d_cumsum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Common cumulative-damage reference coordinates. (curated from implementation at the stated source location) |
| `del_i` | `double precision :: del_i(ndim)` | `not declared` | `(ndim)` | required / not marked OPTIONAL | Local displacement jump, normal first and shear components thereafter. (curated from implementation at the stated source location) |
| `ndim` | `integer :: ndim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of jump/traction components, normally3. (curated from implementation at the stated source location) |
| `ind_d_ref` | `integer :: ind_d_ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out selected segment start index. (curated from implementation at the stated source location) |
| `del_nc` | `double precision :: del_nc(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Returned modeI separation endpoints. (curated from implementation at the stated source location) |
| `del_sc` | `double precision :: del_sc(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Returned shear separation endpoints. (curated from implementation at the stated source location) |
| `jelem` | `integer :: jelem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element label used for diagnostics. (curated from implementation at the stated source location) |

Direct `CALL` targets: `extract_crit_line_seg`, `fract_crit`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-extract_crit_line_seg-658"></a>
## `extract_crit_line_seg`

Source: `source/libbsam/pligcoe_bsam.f90:658` through line 676. Scope: `external`. Kind: subroutine.

```fortran
subroutine extract_crit_line_seg(tlaw,ntpoints,ind_d_ref,stress_log,l_seg)
```

**Purpose (curated from implementation):** Extract either separation endpoints or traction endpoints for one cohesive-law segment.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlaw` | `double precision :: tlaw(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Two-column traction-separation law. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Law knot count. (curated from implementation at the stated source location) |
| `ind_d_ref` | `integer :: ind_d_ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Starting knot index of selected segment. (curated from implementation at the stated source location) |
| `stress_log` | `logical :: stress_log` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | True selects tractions; false selects separations. (curated from implementation at the stated source location) |
| `l_seg` | `double precision :: l_seg(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Returned two segment endpoint values. (curated from implementation at the stated source location) |

<a id="routine-dstat_fract_cr_ce-684"></a>
## `dstat_fract_cr_ce`

Source: `source/libbsam/pligcoe_bsam.f90:684` through line 751. Scope: `external`. Kind: subroutine.

```fortran
subroutine dstat_fract_cr_ce(tlawI,tlawS,ntpoints,                           JC_dir,no_dirs,nu,fract_crit_sel,eta_bk,d_cumsum,                            del_i,ndim,dtime,d_i,mmixity,jelem)
```

**Purpose (curated from implementation):** Update cohesive damage if the mixed-mode fracture criterion is positive: select a law segment, solve its scalar equation, apply relaxation and prevent healing.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | ModeI traction-separation law, columns(separation,traction). (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Shear traction-separation law, same convention. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared law knot count. (curated from implementation at the stated source location) |
| `JC_dir` | `double precision :: JC_dir(no_dirs)` | `not declared` | `(no_dirs)` | required / not marked OPTIONAL | ModeI and shear critical fracture energies. (curated from implementation at the stated source location) |
| `no_dirs` | `integer :: no_dirs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of directional energy entries. (curated from implementation at the stated source location) |
| `nu` | `double precision :: nu` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Damage relaxation time/damping coefficient. (curated from implementation at the stated source location) |
| `fract_crit_sel` | `integer :: fract_crit_sel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fracture interaction selector,1 linear interaction and other path BK. (curated from implementation at the stated source location) |
| `eta_bk` | `double precision :: eta_bk` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Benzeggagh-Kenane mixed-mode exponent. (curated from implementation at the stated source location) |
| `d_cumsum` | `double precision :: d_cumsum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Common cumulative-damage reference coordinates. (curated from implementation at the stated source location) |
| `del_i` | `double precision :: del_i(ndim)` | `not declared` | `(ndim)` | required / not marked OPTIONAL | Local displacement jump, normal first and shear components thereafter. (curated from implementation at the stated source location) |
| `ndim` | `integer :: ndim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of jump/traction components, normally3. (curated from implementation at the stated source location) |
| `dtime` | `double precision :: dtime` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current pseudo-time increment used in damage relaxation. (curated from implementation at the stated source location) |
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out scalar damage-reference coordinate. (curated from implementation at the stated source location) |
| `mmixity` | `double precision :: mmixity` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned/work shear fraction of total energy. (curated from implementation at the stated source location) |
| `jelem` | `integer :: jelem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element label used for diagnostics. (curated from implementation at the stated source location) |

Direct `CALL` targets: `damping_dstat`, `dstat_newton_raphson`, `extract_crit_line_seg`, `fract_crit`, `prevent_healing`, `sel_ind_d0_d_i`, `sel_sol_interval`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-prevent_healing-756"></a>
## `prevent_healing`

Source: `source/libbsam/pligcoe_bsam.f90:756` through line 767. Scope: `external`. Kind: subroutine.

```fortran
subroutine prevent_healing(d_i,d_i_old)
```

**Purpose (curated from implementation):** Enforce damage irreversibility by replacing the current scalar with max(current,previous).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out current damage coordinate. (curated from implementation at the stated source location) |
| `d_i_old` | `double precision :: d_i_old` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Previously committed/reference damage. (curated from implementation at the stated source location) |

<a id="routine-dtang_ce_fract-771"></a>
## `dtang_ce_fract`

Source: `source/libbsam/pligcoe_bsam.f90:771` through line 830. Scope: `external`. Kind: subroutine.

```fortran
subroutine dtang_ce_fract(tlawI,tlawS,                                 ntpoints,JC_dir,no_dirs,                              nu,fract_crit_sel,eta_bk,d_csum,                                  del_i3,ndim,dtime,dstat_i_old,mmixity,tau,dtang,jelem,                              D_t3, normal,penetration)
```

**Purpose (curated from implementation):** Finite-difference the global traction response with1e-6 displacement perturbations, re-evaluating local frame and damage for each component.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | ModeI traction-separation law, columns(separation,traction). (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Shear traction-separation law, same convention. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared law knot count. (curated from implementation at the stated source location) |
| `JC_dir` | `double precision :: JC_dir(no_dirs)` | `not declared` | `(no_dirs)` | required / not marked OPTIONAL | ModeI and shear critical fracture energies. (curated from implementation at the stated source location) |
| `no_dirs` | `integer :: no_dirs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of directional energy entries. (curated from implementation at the stated source location) |
| `nu` | `double precision :: nu` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Damage relaxation time/damping coefficient. (curated from implementation at the stated source location) |
| `fract_crit_sel` | `integer :: fract_crit_sel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fracture interaction selector,1 linear interaction and other path BK. (curated from implementation at the stated source location) |
| `eta_bk` | `double precision :: eta_bk` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Benzeggagh-Kenane mixed-mode exponent. (curated from implementation at the stated source location) |
| `d_csum` | `double precision :: d_csum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Common cumulative damage references. (curated from implementation at the stated source location) |
| `del_i3` | `real(8) :: del_i3(ndim)` | `not declared` | `(ndim)` | required / not marked OPTIONAL | Global displacement jump to perturb. (curated from implementation at the stated source location) |
| `ndim` | `integer :: ndim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of jump/traction components, normally3. (curated from implementation at the stated source location) |
| `dtime` | `double precision :: dtime` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current pseudo-time increment used in damage relaxation. (curated from implementation at the stated source location) |
| `dstat_i_old` | `double precision :: dstat_i_old` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Damage state before this update, reused for each perturbation. (curated from implementation at the stated source location) |
| `mmixity` | `double precision :: mmixity` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned/work shear fraction of total energy. (curated from implementation at the stated source location) |
| `tau` | `double precision :: tau(ndim)` | `not declared` | `(ndim)` | required / not marked OPTIONAL | Unperturbed global traction. (curated from implementation at the stated source location) |
| `dtang` | `double precision :: dtang(ndim,ndim)` | `not declared` | `(ndim,ndim)` | required / not marked OPTIONAL | Returned global numerical tangent matrix. (curated from implementation at the stated source location) |
| `jelem` | `integer :: jelem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element label used for diagnostics. (curated from implementation at the stated source location) |
| `D_t3` | `real(8) :: D_t3(ndim,ndim)` | `not declared` | `(ndim,ndim)` | required / not marked OPTIONAL | In/out local transformation matrix reconstructed for perturbations. (curated from implementation at the stated source location) |
| `normal` | `real(8) :: normal(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Unit interface normal in global coordinates. (curated from implementation at the stated source location) |
| `penetration` | `real(8) :: penetration` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Normal contact/penetration control supplied to secant stiffness. (curated from implementation at the stated source location) |

Direct `CALL` targets: `D_transf`, `dsec_ce_fract`, `dstat_fract_cr_ce`, `matrix_vect_mul`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dsec_ce_fract-835"></a>
## `dsec_ce_fract`

Source: `source/libbsam/pligcoe_bsam.f90:835` through line 901. Scope: `external`. Kind: subroutine.

```fortran
subroutine dsec_ce_fract(tlawI,tlawS,ntpoints, d_cumsum, del_n,d_i,ndim,dsec)
```

**Purpose (curated from implementation):** Form diagonal cohesive secant stiffness from damage-matched law points, retaining normal compression stiffness. Fully damaged opening leaves knn without a direct assignment in the shown branch, so callers must assess that endpoint.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | ModeI traction-separation law, columns(separation,traction). (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Shear traction-separation law, same convention. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared law knot count. (curated from implementation at the stated source location) |
| `d_cumsum` | `double precision :: d_cumsum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Common cumulative-damage reference coordinates. (curated from implementation at the stated source location) |
| `del_n` | `double precision :: del_n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Normal jump/contact penetration indicator, negative in compression. (curated from implementation at the stated source location) |
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current scalar damage-reference coordinate. (curated from implementation at the stated source location) |
| `ndim` | `integer :: ndim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of jump/traction components, normally3. (curated from implementation at the stated source location) |
| `dsec` | `double precision :: dsec(ndim,ndim)` | `not declared` | `(ndim,ndim)` | required / not marked OPTIONAL | Returned local square secant stiffness matrix. (curated from implementation at the stated source location) |

Direct `CALL` targets: `extract_crit_line_seg`, `sel_ind_d0_d_i`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sel_ind_d0_d_i-905"></a>
## `sel_ind_d0_d_i`

Source: `source/libbsam/pligcoe_bsam.f90:905` through line 940. Scope: `external`. Kind: subroutine.

```fortran
subroutine sel_ind_d0_d_i(d_cumsum,ntpoints,d_i,ind_d_ref)
```

**Purpose (curated from implementation):** Locate the cohesive-law reference interval whose cumulative damage bounds contain the trial coordinate.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_cumsum` | `double precision :: d_cumsum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Ordered cumulative damage-reference coordinates. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Reference point count. (curated from implementation at the stated source location) |
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Trial/current damage coordinate. (curated from implementation at the stated source location) |
| `ind_d_ref` | `integer :: ind_d_ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned index of the lower segment reference. (curated from implementation at the stated source location) |

<a id="routine-trim_double-944"></a>
## `trim_double`

Source: `source/libbsam/pligcoe_bsam.f90:944` through line 961. Scope: `external`. Kind: subroutine.

```fortran
subroutine trim_double(var_a,left_lim,right_lim)
```

**Purpose (curated from implementation):** Clamp a real variable in place to a supplied closed interval.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `var_a` | `double precision :: var_a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Value to clamp. (curated from implementation at the stated source location) |
| `left_lim` | `double precision :: left_lim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Lower bound. (curated from implementation at the stated source location) |
| `right_lim` | `double precision :: right_lim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Upper bound. (curated from implementation at the stated source location) |

<a id="routine-damping_dstat-965"></a>
## `damping_dstat`

Source: `source/libbsam/pligcoe_bsam.f90:965` through line 987. Scope: `external`. Kind: subroutine.

```fortran
subroutine damping_dstat(d_i_old,dtime,d_i,nu)
```

**Purpose (curated from implementation):** Relax a new damage coordinate toward its previous value with weightdtime/(nu+dtime), then clamp to[0,1].

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `d_i_old` | `double precision :: d_i_old` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Old damage coordinate. (curated from implementation at the stated source location) |
| `dtime` | `double precision :: dtime` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current increment. (curated from implementation at the stated source location) |
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out unrelaxed/relaxed damage. (curated from implementation at the stated source location) |
| `nu` | `double precision :: nu` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Relaxation time; denominator must remain nonzero. (curated from implementation at the stated source location) |

Direct `CALL` targets: `trim_double`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dstat_newton_raphson-991"></a>
## `dstat_newton_raphson`

Source: `source/libbsam/pligcoe_bsam.f90:991` through line 1046. Scope: `external`. Kind: subroutine.

```fortran
subroutine dstat_newton_raphson(JC_dir,no_dirs,                        fract_crit_sel,eta_bk,del_nc,del_sc,del_i,ndim,                         d_i,d_cumsum,ntpoints,ind_d_ref,f_cr,df_cr,jelem)
```

**Purpose (curated from implementation):** Solve the scalar damage fracture equation within the selected reference interval, with100-iteration cap and1e-9 residual target; bound damage against healing.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `JC_dir` | `double precision :: JC_dir(no_dirs)` | `not declared` | `(no_dirs)` | required / not marked OPTIONAL | ModeI and shear critical fracture energies. (curated from implementation at the stated source location) |
| `no_dirs` | `integer :: no_dirs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of directional energy entries. (curated from implementation at the stated source location) |
| `fract_crit_sel` | `integer :: fract_crit_sel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fracture interaction selector,1 linear interaction and other path BK. (curated from implementation at the stated source location) |
| `eta_bk` | `double precision :: eta_bk` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Benzeggagh-Kenane mixed-mode exponent. (curated from implementation at the stated source location) |
| `del_nc` | `double precision :: del_nc(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | ModeI separation endpoints for active law segment. (curated from implementation at the stated source location) |
| `del_sc` | `double precision :: del_sc(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Shear separation endpoints for active law segment. (curated from implementation at the stated source location) |
| `del_i` | `double precision :: del_i(ndim)` | `not declared` | `(ndim)` | required / not marked OPTIONAL | Local displacement jump, normal first and shear components thereafter. (curated from implementation at the stated source location) |
| `ndim` | `integer :: ndim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of jump/traction components, normally3. (curated from implementation at the stated source location) |
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out scalar damage-reference coordinate. (curated from implementation at the stated source location) |
| `d_cumsum` | `double precision :: d_cumsum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Common cumulative-damage reference coordinates. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared law knot count. (curated from implementation at the stated source location) |
| `ind_d_ref` | `integer :: ind_d_ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Active segment start index. (curated from implementation at the stated source location) |
| `f_cr` | `double precision :: f_cr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned residual total_energy/critical_energy-1. (curated from implementation at the stated source location) |
| `df_cr` | `double precision :: df_cr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned derivative/work slope with respect to damage coordinate. (curated from implementation at the stated source location) |
| `jelem` | `integer :: jelem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element label used for diagnostics. (curated from implementation at the stated source location) |

Direct `CALL` targets: `fract_crit`, `trim_double`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fract_crit-1050"></a>
## `fract_crit`

Source: `source/libbsam/pligcoe_bsam.f90:1050` through line 1125. Scope: `external`. Kind: subroutine.

```fortran
subroutine fract_crit(JC_dir,no_dirs,fract_crit_sel,eta_bk,                        del_nc,del_sc,del_i,ndim,d_cumsum,ntpoints,                             ind_d_ref,d_i,f_cr,df_cr,mmixity,jelem)
```

**Purpose (curated from implementation):** Evaluate mixed-mode fracture residual, slope and energy mode mix at a trial damage coordinate; opening uses positive-part normal jump.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `JC_dir` | `double precision :: JC_dir(no_dirs)` | `not declared` | `(no_dirs)` | required / not marked OPTIONAL | ModeI and shear critical fracture energies. (curated from implementation at the stated source location) |
| `no_dirs` | `integer :: no_dirs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of directional energy entries. (curated from implementation at the stated source location) |
| `fract_crit_sel` | `integer :: fract_crit_sel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fracture interaction selector,1 linear interaction and other path BK. (curated from implementation at the stated source location) |
| `eta_bk` | `double precision :: eta_bk` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Benzeggagh-Kenane mixed-mode exponent. (curated from implementation at the stated source location) |
| `del_nc` | `double precision :: del_nc(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | ModeI separation endpoints for active law segment. (curated from implementation at the stated source location) |
| `del_sc` | `double precision :: del_sc(2)` | `not declared` | `(2)` | required / not marked OPTIONAL | Shear separation endpoints for active law segment. (curated from implementation at the stated source location) |
| `del_i` | `double precision :: del_i(ndim)` | `not declared` | `(ndim)` | required / not marked OPTIONAL | Local displacement jump, normal first and shear components thereafter. (curated from implementation at the stated source location) |
| `ndim` | `integer :: ndim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of jump/traction components, normally3. (curated from implementation at the stated source location) |
| `d_cumsum` | `double precision :: d_cumsum(ntpoints)` | `not declared` | `(ntpoints)` | required / not marked OPTIONAL | Common cumulative-damage reference coordinates. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shared law knot count. (curated from implementation at the stated source location) |
| `ind_d_ref` | `integer :: ind_d_ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Active segment start index. (curated from implementation at the stated source location) |
| `d_i` | `double precision :: d_i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out scalar damage-reference coordinate. (curated from implementation at the stated source location) |
| `f_cr` | `double precision :: f_cr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned residual total_energy/critical_energy-1. (curated from implementation at the stated source location) |
| `df_cr` | `double precision :: df_cr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned derivative/work slope with respect to damage coordinate. (curated from implementation at the stated source location) |
| `mmixity` | `double precision :: mmixity` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned/work shear fraction of total energy. (curated from implementation at the stated source location) |
| `jelem` | `integer :: jelem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element label used for diagnostics. (curated from implementation at the stated source location) |

<a id="routine-initialize_vector-1130"></a>
## `initialize_vector`

Source: `source/libbsam/pligcoe_bsam.f90:1130` through line 1144. Scope: `external`. Kind: subroutine.

```fortran
subroutine initialize_vector(a,ni)
```

**Purpose (curated from implementation):** Fill the supplied 1-dimensional double-precision real array with zeros; storage is supplied by caller.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double precision :: a(ni)` | `not declared` | `(ni)` | required / not marked OPTIONAL | Output double-precision real array whose entries are all set to zero. (curated from implementation at the stated source location) |
| `ni` | `integer :: ni` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | First dimension extent. (curated from implementation at the stated source location) |

<a id="routine-initialize_vector_int-1149"></a>
## `initialize_vector_int`

Source: `source/libbsam/pligcoe_bsam.f90:1149` through line 1163. Scope: `external`. Kind: subroutine.

```fortran
subroutine initialize_vector_int(a,ni)
```

**Purpose (curated from implementation):** Fill the supplied 1-dimensional integer array with zeros; storage is supplied by caller.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `integer :: a(ni)` | `not declared` | `(ni)` | required / not marked OPTIONAL | Output integer array whose entries are all set to zero. (curated from implementation at the stated source location) |
| `ni` | `integer :: ni` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | First dimension extent. (curated from implementation at the stated source location) |

<a id="routine-initialize_matrix_3d-1168"></a>
## `initialize_matrix_3d`

Source: `source/libbsam/pligcoe_bsam.f90:1168` through line 1186. Scope: `external`. Kind: subroutine.

```fortran
subroutine initialize_matrix_3d(a,ni,nj,nk)
```

**Purpose (curated from implementation):** Fill the supplied 3-dimensional double-precision real array with zeros; storage is supplied by caller.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double precision :: a(ni,nj,nk)` | `not declared` | `(ni,nj,nk)` | required / not marked OPTIONAL | Output double-precision real array whose entries are all set to zero. (curated from implementation at the stated source location) |
| `ni` | `integer :: ni` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | First dimension extent. (curated from implementation at the stated source location) |
| `nj` | `integer :: nj` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Second dimension extent. (curated from implementation at the stated source location) |
| `nk` | `integer :: nk` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Third dimension extent. (curated from implementation at the stated source location) |

<a id="routine-initialize_matrix-1191"></a>
## `initialize_matrix`

Source: `source/libbsam/pligcoe_bsam.f90:1191` through line 1209. Scope: `external`. Kind: subroutine.

```fortran
subroutine initialize_matrix(a,ni,nj)
```

**Purpose (curated from implementation):** Fill the supplied 2-dimensional double-precision real array with zeros; storage is supplied by caller.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double precision :: a(ni,nj)` | `not declared` | `(ni,nj)` | required / not marked OPTIONAL | Output double-precision real array whose entries are all set to zero. (curated from implementation at the stated source location) |
| `ni` | `integer :: ni` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | First dimension extent. (curated from implementation at the stated source location) |
| `nj` | `integer :: nj` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Second dimension extent. (curated from implementation at the stated source location) |

<a id="routine-matrix_mul-1214"></a>
## `matrix_mul`

Source: `source/libbsam/pligcoe_bsam.f90:1214` through line 1234. Scope: `external`. Kind: subroutine.

```fortran
subroutine matrix_mul(a,b,c,l,m,n)
```

**Purpose (curated from implementation):** Form dense matrix product C=A*B with explicit loops, overwriting output.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double precision :: a(l,m)` | `not declared` | `(l,m)` | required / not marked OPTIONAL | Left matrix, shape(l,m). (curated from implementation at the stated source location) |
| `b` | `double precision :: b(m,n)` | `not declared` | `(m,n)` | required / not marked OPTIONAL | Right matrix, shape(m,n). (curated from implementation at the stated source location) |
| `c` | `double precision :: c(l,n)` | `not declared` | `(l,n)` | required / not marked OPTIONAL | Output product, shape(l,n). (curated from implementation at the stated source location) |
| `l` | `integer :: l` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output row count. (curated from implementation at the stated source location) |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Contracted dimension. (curated from implementation at the stated source location) |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output column count. (curated from implementation at the stated source location) |

<a id="routine-matrix_vect_mul-1239"></a>
## `matrix_vect_mul`

Source: `source/libbsam/pligcoe_bsam.f90:1239` through line 1258. Scope: `external`. Kind: subroutine.

```fortran
subroutine matrix_vect_mul(a,b,c,l,m)
```

**Purpose (curated from implementation):** Form dense matrix-vector product C=A*B with explicit loops, overwriting output.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double precision :: a(l,m)` | `not declared` | `(l,m)` | required / not marked OPTIONAL | Matrix, shape(l,m). (curated from implementation at the stated source location) |
| `b` | `double precision :: b(m)` | `not declared` | `(m)` | required / not marked OPTIONAL | Input vector, lengthm. (curated from implementation at the stated source location) |
| `c` | `double precision :: c(l)` | `not declared` | `(l)` | required / not marked OPTIONAL | Output vector, lengthl. (curated from implementation at the stated source location) |
| `l` | `integer :: l` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Matrix/output row count. (curated from implementation at the stated source location) |
| `m` | `integer :: m` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Matrix column/input vector count. (curated from implementation at the stated source location) |

<a id="routine-get_tsl_rparams-1261"></a>
## `get_tsl_rparams`

Source: `source/libbsam/pligcoe_bsam.f90:1261` through line 1292. Scope: `external`. Kind: subroutine.

```fortran
subroutine get_tsl_rparams(pTableLabel,numRows,tslpts)
```

**Purpose (curated from implementation):** Retained external parameter-table adapter. Query/get calls are commented in this snapshot, leaving required metadata unavailable; this is not an operational standalone BSAM file reader.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pTableLabel` | `character (len=*) :: pTableLabel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Requested external parameter-table label. (curated from implementation at the stated source location) |
| `numRows` | `integer :: numRows` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Intended returned number of table rows. (curated from implementation at the stated source location) |
| `tslpts` | `double precision :: tslpts(200)` | `not declared` | `(200)` | required / not marked OPTIONAL | Intended returned flattened two-column law data, fixed capacity200. (curated from implementation at the stated source location) |

<a id="routine-brac-1295"></a>
## `brac`

Source: `source/libbsam/pligcoe_bsam.f90:1295` through line 1306. Scope: `external`. Kind: function.

```fortran
function brac(x)
```

**Purpose (curated from implementation):** Return Macaulay positive part max(x,0), used to exclude compressive opening energy.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `x` | `double precision :: x` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Real scalar input. (curated from implementation at the stated source location) |

Return: `brac`. Declaration: `double precision :: brac`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-funcmapping-1309"></a>
## `funcmapping`

Source: `source/libbsam/pligcoe_bsam.f90:1309` through line 1408. Scope: `external`. Kind: subroutine.

```fortran
subroutine funcmapping(thickness,ntpoints,tlawI,tlawS,gcbar)
```

**Purpose (curated from implementation):** Retained thickness-to-fracture-energy mapping adapter. External table calls are commented; current code cannot establish a valid map from these hooks alone.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `thickness` | `double precision :: thickness` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Thickness argument to the external mapping. (curated from implementation at the stated source location) |
| `ntpoints` | `integer :: ntpoints` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Cohesive law knot count. (curated from implementation at the stated source location) |
| `tlawI` | `double precision :: tlawI(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | ModeI law to scale by sqrt(gcbar) when a valid map exists. (curated from implementation at the stated source location) |
| `tlawS` | `double precision :: tlawS(ntpoints,2)` | `not declared` | `(ntpoints,2)` | required / not marked OPTIONAL | Shear law passed in the adapter signature; the shown scaling loop modifies only modeI. (curated from implementation at the stated source location) |
| `gcbar` | `double precision :: gcbar` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Returned external mapping energy-scale factor. (curated from implementation at the stated source location) |

<a id="routine-sdvini-1411"></a>
## `SDVINI`

Source: `source/libbsam/pligcoe_bsam.f90:1411` through line 1501. Scope: `external`. Kind: subroutine.

```fortran
subroutine SDVINI(STATEV,COORDS,NSTATV,NCRDS,NOEL,NPT,LAYER,KSPT)
```

**Purpose (curated from implementation):** Retained external-material initialization adapter: sets statev(3)=0 then attempts thickness-map setup. External table and part-information calls are commented, so this is not an operational independent BSAM initializer.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `STATEV` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(NSTATV)` | required / not marked OPTIONAL | External solution-dependent state array; slot 3 receives thickness-related state. (curated from implementation at the stated source location) |
| `COORDS` | `default REAL by default implicit typing (not an explicit declaration)` | `not declared` | `(NCRDS)` | required / not marked OPTIONAL | External material-point coordinates, retained callback input. (curated from implementation at the stated source location) |
| `NSTATV` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | State array length, must allow slot 3. (curated from implementation at the stated source location) |
| `NCRDS` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Coordinate array length. (curated from implementation at the stated source location) |
| `NOEL` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Element label intended for external part lookup. (curated from implementation at the stated source location) |
| `NPT` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Integration-point label retained by callback. (curated from implementation at the stated source location) |
| `LAYER` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Layer label retained by callback. (curated from implementation at the stated source location) |
| `KSPT` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Section-point label retained by callback. (curated from implementation at the stated source location) |
