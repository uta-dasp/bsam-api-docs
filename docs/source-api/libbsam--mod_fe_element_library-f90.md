# `source/libbsam/mod_fe_element_library.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `266884dbc69a6a0922e91109468b0ed0dbe7faf12194a058c1d8769be2cff08e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [AllocateElement](#routine-allocateelement-32) | `fe_element_library` | 32 |
| [GetElementSize](#routine-getelementsize-74) | `fe_element_library` | 74 |
| [fe_size_integration_arrays](#routine-fe_size_integration_arrays-126) | `fe_element_library` | 126 |
| [fe_set_integration_point](#routine-fe_set_integration_point-154) | `fe_element_library` | 154 |
| [fe_apply_section](#routine-fe_apply_section-183) | `fe_element_library` | 183 |
| [fe_prebuild_elements](#routine-fe_prebuild_elements-206) | `fe_element_library` | 206 |
| [fe_prebuild_element](#routine-fe_prebuild_element-226) | `fe_element_library` | 226 |
| [fe_build_elements](#routine-fe_build_elements-263) | `fe_element_library` | 263 |
| [fe_build_element](#routine-fe_build_element-303) | `fe_element_library` | 303 |
| [fe_update_element](#routine-fe_update_element-367) | `fe_element_library` | 367 |
| [fe_CFV_damage_element](#routine-fe_cfv_damage_element-401) | `fe_element_library` | 401 |
| [fe_element_results](#routine-fe_element_results-431) | `fe_element_library` | 431 |
| [fe_all_segments](#routine-fe_all_segments-472) | `fe_element_library` | 472 |
| [fe_getsegment](#routine-fe_getsegment-508) | `fe_element_library` | 508 |
| [fe_all_facets](#routine-fe_all_facets-544) | `fe_element_library` | 544 |
| [fe_getfacet](#routine-fe_getfacet-580) | `fe_element_library` | 580 |
| [fe_getsurface](#routine-fe_getsurface-615) | `fe_element_library` | 615 |
| [fe_reverse_locate](#routine-fe_reverse_locate-665) | `fe_element_library` | 665 |
| [fe_element_failure](#routine-fe_element_failure-720) | `fe_element_library` | 720 |
| [fe_element_failure_calc](#routine-fe_element_failure_calc-807) | `fe_element_library` | 807 |
| [fe_initialize_element_mcs](#routine-fe_initialize_element_mcs-870) | `fe_element_library` | 870 |
| [fe_update_element_mcs](#routine-fe_update_element_mcs-900) | `fe_element_library` | 900 |
| [fe_standardize_element_orientations](#routine-fe_standardize_element_orientations-931) | `fe_element_library` | 931 |
| [fe_Pmat_mic](#routine-fe_pmat_mic-1067) | `fe_element_library` | 1067 |

<a id="routine-allocateelement-32"></a>
## `AllocateElement`

Source: `source/libbsam/mod_fe_element_library.f90:32` through line 62. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine AllocateElement(elem,etype)
```

**Purpose (source comment):** Allocate memory for the element based on its type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `etype` | `character(len=6) :: etype` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_allocate`, `c3d4_allocate`, `c3d8_allocate`, `lc3d8_allocate`, `pause`, `x3d8_allocate`, `Y3d8_allocate`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-getelementsize-74"></a>
## `GetElementSize`

Source: `source/libbsam/mod_fe_element_library.f90:74` through line 117. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine GetElementSize(etype,nsize,ifailed)
```

**Purpose (source comment):** Retrieve the size of the element based on its type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `etype` | `character(len=6) :: etype` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifailed` | `logical, optional :: ifailed` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_size`, `c3d4_size`, `c3d8_size`, `lc3d8_size`, `pause`, `x3d8_size`, `y3d8_size`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_size_integration_arrays-126"></a>
## `fe_size_integration_arrays`

Source: `source/libbsam/mod_fe_element_library.f90:126` through line 145. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_size_integration_arrays(elem,nint)
```

**Purpose (source comment):** Set a single point in the integration scheme for custom

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element to use |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |

Direct `CALL` targets: `lc3d8_size_integration_arrays`, `pause`, `x3d8_size_integration_arrays`, `y3d8_size_integration_arrays`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_set_integration_point-154"></a>
## `fe_set_integration_point`

Source: `source/libbsam/mod_fe_element_library.f90:154` through line 174. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_set_integration_point(elem,ipt,p1,p2,p3,gwt)
```

**Purpose (source comment):** Set a single point in the integration scheme for custom

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element to use |
| `ipt` | `integer :: ipt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point number |
| `p1` | `real(8) :: p1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `p2` | `real(8) :: p2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `p3` | `real(8) :: p3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `gwt` | `real(8) :: gwt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | gauss weighting function |

Direct `CALL` targets: `pause`, `x3d8_set_integration_point`, `y3d8_set_integration_point`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_apply_section-183"></a>
## `fe_apply_section`

Source: `source/libbsam/mod_fe_element_library.f90:183` through line 197. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_apply_section(elem)
```

**Purpose (source comment):** Set a single point in the integration scheme for custom

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element to use |

Direct `CALL` targets: `lc3d8_apply_section`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_prebuild_elements-206"></a>
## `fe_prebuild_elements`

Source: `source/libbsam/mod_fe_element_library.f90:206` through line 218. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_prebuild_elements(group)
```

**Purpose (source comment):** Call the prebuild routines for a group of elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be built |

Direct `CALL` targets: `fe_prebuild_element`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_prebuild_element-226"></a>
## `fe_prebuild_element`

Source: `source/libbsam/mod_fe_element_library.f90:226` through line 254. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_prebuild_element(elem)
```

**Purpose (source comment):** Prebuild individual element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_prebuild`, `c3d4_prebuild`, `c3d8_prebuild`, `lc3d8_prebuild`, `pause`, `x3d8_prebuild`, `Y3d8_prebuild`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_build_elements-263"></a>
## `fe_build_elements`

Source: `source/libbsam/mod_fe_element_library.f90:263` through line 295. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_build_elements(group,constit_id, deltaT,process_step)
```

**Purpose (source comment):** Call the prebuild routines for a group of elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be built |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive material id |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temparature change |
| `process_step` | `integer :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `omp_lib`, `solve_m`.

Direct `CALL` targets: `fe_build_element`, `fe_Pmat_mic`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_build_element-303"></a>
## `fe_build_element`

Source: `source/libbsam/mod_fe_element_library.f90:303` through line 330. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_build_element(elem,constit_id, deltaT)
```

**Purpose (source comment):** Build individual element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , pointer |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `REAL(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_build`, `c3d4_build`, `c3d8_build`, `lc3d8_build`, `pause`, `x3d8_build`, `Y3d8_build`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_update_element-367"></a>
## `fe_update_element`

Source: `source/libbsam/mod_fe_element_library.f90:367` through line 393. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_update_element(boundary_id,elem)
```

**Purpose (source comment):** !> @details !> !=======================================================================

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_update`, `c3d4_update`, `c3d8_update`, `lc3d8_update`, `pause`, `x3d8_update`, `Y3d8_update`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_cfv_damage_element-401"></a>
## `fe_CFV_damage_element`

Source: `source/libbsam/mod_fe_element_library.f90:401` through line 423. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_CFV_damage_element(elem, output_id, fe_cfv_out)
```

**Purpose (curated from implementation):** Dispatch CFV-based damage/history update to the implementation for elem%etype. Supported cases are C3D8, Y3D8, X3D8, C3D4 and C3D10; LC3D8 is not listed in this dispatch.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working element whose integration-point damage/history may be changed. (curated from implementation at the stated source location) |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Index of output configuration supplying damage/fiber settings in element implementations. (curated from implementation at the stated source location) |
| `fe_cfv_out` | `integer :: fe_cfv_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Index of the CFV output/statistics record used for critical-volume thresholds; not a Boolean output flag. (curated from implementation at the stated source location) |

Direct `CALL` targets: `c3d10_CFV_damage`, `c3d4_CFV_damage`, `c3d8_CFV_damage`, `pause`, `x3d8_CFV_damage`, `Y3d8_CFV_damage`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_element_results-431"></a>
## `fe_element_results`

Source: `source/libbsam/mod_fe_element_library.f90:431` through line 463. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_element_results(boundary_id,elem,constit_id,temp,disps, ksyst)
```

**Purpose (curated from implementation):** Dispatch displacement-to-strain/stress evaluation to the implementation selected by elem%etype, using the given bulk constitutive ID, thermal increment and coordinate-system mode. Result fields are updated on the element.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current boundary value problem index, forwarded to element types that consume boundary state. (curated from implementation at the stated source location) |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element whose stress/strain result fields are evaluated. (curated from implementation at the stated source location) |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Integer index of the cluster's constitutive law, distinct from a material ID. (curated from implementation at the stated source location) |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Thermal change/state parameter forwarded to the selected element constitutive calculation; units must match material thermal expansion data. (curated from implementation at the stated source location) |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | DOF-indexed displacement values, with model length units; actual required extent follows the group's current DOF mapping. (curated from implementation at the stated source location) |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Coordinate-system/result mode forwarded to supporting element routines; inspect the selected element implementation for exact code meanings. (curated from implementation at the stated source location) |

Direct `CALL` targets: `c3d10_results`, `c3d4_results`, `c3d8_results`, `lc3d8_results`, `pause`, `x3d8_results`, `Y3d8_results`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_all_segments-472"></a>
## `fe_all_segments`

Source: `source/libbsam/mod_fe_element_library.f90:472` through line 499. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_all_segments(elem, seg, dim1, dim2, nseg, nnseg)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `seg` | `integer, dimension(dim1,dim2) :: seg` | `not declared` | `(dim1,dim2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim1` | `integer :: dim1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim2` | `integer :: dim2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nseg` | `integer :: nseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of segments, number of nodes per segment |
| `nnseg` | `integer :: nnseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of segments, number of nodes per segment |

Direct `CALL` targets: `c3d10_all_segments`, `c3d4_all_segments`, `c3d8_all_segments`, `pause`, `Y3d8_all_segments`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_getsegment-508"></a>
## `fe_getsegment`

Source: `source/libbsam/mod_fe_element_library.f90:508` through line 535. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_getsegment(elem,iseg,jnode,node_out)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iseg` | `integer :: iseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_segment`, `c3d4_segment`, `c3d8_segment`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_all_facets-544"></a>
## `fe_all_facets`

Source: `source/libbsam/mod_fe_element_library.f90:544` through line 571. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_all_facets(elem, facets, dim1, dim2, nfacets, nnfacet)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `facets` | `integer, dimension(dim1,dim2) :: facets` | `not declared` | `(dim1,dim2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim1` | `integer :: dim1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim2` | `integer :: dim2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfacets` | `integer :: nfacets` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nnfacet` | `integer :: nnfacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_all_facets`, `c3d4_all_facets`, `c3d8_all_facets`, `pause`, `Y3d8_all_facets`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_getfacet-580"></a>
## `fe_getfacet`

Source: `source/libbsam/mod_fe_element_library.f90:580` through line 607. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_getfacet(elem,ifacet,jnode,node_out)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_facet`, `c3d4_facet`, `c3d8_facet`, `lc3d8_facet`, `pause`, `x3d8_facet`, `Y3d8_facet`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_getsurface-615"></a>
## `fe_getsurface`

Source: `source/libbsam/mod_fe_element_library.f90:615` through line 656. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_getsurface(elem,ref_int,nint_surf,nnd_surf,nsd_surf,ifacet,inodes,locx,shpi,jaci,norm,moisture,defcoord)
```

**Purpose (source comment):** Get surface information for ifacet on the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `ref_int` | `integer :: ref_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration refinement level |
| `nint_surf` | `integer :: nint_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points per facet |
| `nnd_surf` | `integer :: nnd_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of nodes per facet |
| `nsd_surf` | `integer :: nsd_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of spatial dimensions |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the facet |
| `inodes` | `integer, dimension(nnd_surf) :: inodes` | `not declared` | `(nnd_surf)` | required / not marked OPTIONAL | the order of the node list |
| `locx` | `real(8), dimension(nint_surf,nsd_surf) :: locx` | `not declared` | `(nint_surf,nsd_surf)` | required / not marked OPTIONAL | the location of each surface integration point (in global coordinates) |
| `shpi` | `real(8), dimension(nint_surf,nnd_surf) :: shpi` | `not declared` | `(nint_surf,nnd_surf)` | required / not marked OPTIONAL | the value of the each shape function at each integration point (int #, node) |
| `jaci` | `real(8), dimension(nint_surf) :: jaci` | `not declared` | `(nint_surf)` | required / not marked OPTIONAL | the value of the jacobian at each integration point |
| `norm` | `real(8), dimension(nsd_surf) :: norm` | `not declared` | `(nsd_surf)` | required / not marked OPTIONAL | the normal to the element face |
| `moisture` | `real(8), dimension(nint_surf) :: moisture` | `not declared` | `(nint_surf)` | required / not marked OPTIONAL | moisture on intpoints of the element face |
| `defcoord` | `logical :: defcoord` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | use the original coordinates or the deformed coordinates |

Direct `CALL` targets: `c3d10_surface`, `c3d4_surface`, `c3d8_surface`, `lc3d8_surface`, `pause`, `x3d8_surface`, `Y3d8_surface`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_reverse_locate-665"></a>
## `fe_reverse_locate`

Source: `source/libbsam/mod_fe_element_library.f90:665` through line 710. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_reverse_locate(elem,nnsd,nnen,coord,xip,shp,tol,iter,defc,shp_lin)
```

**Purpose (source comment):** Determine Xi, Eta, and Zeta parameters for an element from the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `nnsd` | `integer :: nnsd` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nnen` | `integer :: nnen` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `coord` | `real(8), dimension(nnsd) :: coord` | `not declared` | `(nnsd)` | required / not marked OPTIONAL | coordinates of point of interest |
| `xip` | `real(8), dimension(nnsd) :: xip` | `not declared` | `(nnsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nnen) :: shp` | `not declared` | `(nnen)` | required / not marked OPTIONAL | value of the shape functions |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tolerance |
| `iter` | `integer :: iter` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `defc` | `logical, optional :: defc` | `not declared` | `scalar / see type` | optional; see declaration | use the orginal coordinates or the deformed ones |
| `shp_lin` | `real(8), dimension(1:4), optional :: shp_lin` | `not declared` | `(1:4)` | optional; see declaration | values of shape functions at a point (for arbitrary point) for C3D10 |

Direct `CALL` targets: `c3d10_reverse_locate`, `c3d4_reverse_locate`, `c3d8_reverse_locate`, `lc3d8_reverse_locate`, `pause`, `x3d8_reverse_locate`, `Y3d8_reverse_locate`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_element_failure-720"></a>
## `fe_element_failure`

Source: `source/libbsam/mod_fe_element_library.f90:720` through line 799. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_element_failure(boundary_id,elem,constit_id, failure_mode,temp,nsize,fill_count,max_fail,all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,output_id)
```

**Purpose (source comment):** failure related operations such as CFV and crack insertion list creation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | output_id |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `failure_mode` | `integer :: failure_mode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `nsize` | `integer :: nsize` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fill_count` | `INTEGER :: fill_count` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the total number of filled positions in the sorted list all_fail |
| `max_fail` | `REAL(8) :: max_fail` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `all_fail` | `REAL(8) :: all_fail(nsize)` | `not declared` | `(nsize)` | required / not marked OPTIONAL | all vaules of the failure criteria (sorted from largest to smallest) |
| `location` | `REAL(8) :: location(nsize,3)` | `not declared` | `(nsize,3)` | required / not marked OPTIONAL | the geometric location of the entry in the sorted list all_fail |
| `elist` | `integer :: elist(nsize,2)` | `not declared` | `(nsize,2)` | required / not marked OPTIONAL | the element (col 1) and the integration point (col 2) for the sorted list all_fail |
| `flev` | `integer :: flev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of failure levels |
| `fmod` | `integer :: fmod` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of failure modes |
| `vnew` | `real(8), dimension(flev+1,fmod) :: vnew` | `not declared` | `(flev+1,fmod)` | required / not marked OPTIONAL | new volume numbers |
| `vold` | `real(8), dimension(flev+1,fmod) :: vold` | `not declared` | `(flev+1,fmod)` | required / not marked OPTIONAL | old volume numbers |
| `vvll` | `real(8), dimension(flev,20) :: vvll` | `not declared` | `(flev,20)` | required / not marked OPTIONAL | same as vvl in module 3 |
| `maxfai` | `real(8), dimension(20) :: maxfai` | `not declared` | `(20)` | required / not marked OPTIONAL | current maximum values for the failure criteria |
| `volendel` | `real(8) :: volendel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | volume calculated for endel |
| `cwv` | `integer :: cwv` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the value of the 'cwv' option for the output id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | an optional flag indicating that this call is for output purposes |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | output_id |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `c3d10_failure`, `c3d4_failure`, `c3d8_failure`, `lc3d8_failure`, `pause`, `x3d8_failure`, `Y3d8_failure`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_element_failure_calc-807"></a>
## `fe_element_failure_calc`

Source: `source/libbsam/mod_fe_element_library.f90:807` through line 862. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_element_failure_calc(boundary_id,elem,constit_id,output_code,temp)
```

**Purpose (source comment):** Calculate the failure criteria for the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fatigue flag =1 |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `c3d10_failure_calc`, `c3d4_failure_calc`, `c3d8_failure_calc`, `lc3d8_failure_calc`, `pause`, `x3d8_failure_calc`, `Y3d8_failure_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_initialize_element_mcs-870"></a>
## `fe_initialize_element_mcs`

Source: `source/libbsam/mod_fe_element_library.f90:870` through line 893. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_initialize_element_mcs(elem)
```

**Purpose (source comment):** Redirecting "fe_initialize_elements_mcs" to specific element types.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_initialize_mcs`, `c3d4_initialize_mcs`, `c3d8_initialize_mcs`, `pause`, `x3d8_initialize_mcs`, `Y3d8_initialize_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_update_element_mcs-900"></a>
## `fe_update_element_mcs`

Source: `source/libbsam/mod_fe_element_library.f90:900` through line 923. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_update_element_mcs(elem)
```

**Purpose (source comment):** Redirecting "fe_update_elements_mcs" to specific element types.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_update_mcs`, `c3d4_update_mcs`, `c3d8_update_mcs`, `pause`, `Y3d8_update_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_standardize_element_orientations-931"></a>
## `fe_standardize_element_orientations`

Source: `source/libbsam/mod_fe_element_library.f90:931` through line 1056. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_standardize_element_orientations(elem, cid_in)
```

**Purpose (source comment):** Redirecting "fe_standardize_elements_orientations" to specific element types.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cid_in` | `integer :: cid_in` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d10_standardize_orientations`, `c3d4_standardize_orientations`, `c3d8_standardize_orientations`, `lc3d8_standardize_orientations`, `pause`, `x3d8_standardize_orientations`, `Y3d8_standardize_orientations`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_pmat_mic-1067"></a>
## `fe_Pmat_mic`

Source: `source/libbsam/mod_fe_element_library.f90:1067` through line 1473. Scope: `fe_element_library`. Kind: subroutine.

```fortran
subroutine fe_Pmat_mic(elem, constit_id,deltaT, process_step)
```

**Purpose (source comment):** Builds an individual element MIC penalty matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `real*8 :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `integer :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constit_m`, `crack_m`, `failure_m`.

Direct `CALL` targets: `CON_FAI`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
