# `source/libbsam/mod_fe_elem_y3d8.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `15fdfb30e0e5136887ba1bac04fd31b94193712c9170aea73533268b4e363721`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 3424 | `type is (fe_element)` |
| 3482 | `type is (fe_etwin)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [y3d8_size](#routine-y3d8_size-94) | `fe_elem_y3d8` | 94 |
| [y3d8_getip](#routine-y3d8_getip-111) | `fe_elem_y3d8` | 111 |
| [y3d8_all_segments](#routine-y3d8_all_segments-139) | `fe_elem_y3d8` | 139 |
| [y3d8_segment](#routine-y3d8_segment-191) | `fe_elem_y3d8` | 191 |
| [y3d8_all_facets](#routine-y3d8_all_facets-223) | `fe_elem_y3d8` | 223 |
| [y3d8_facet](#routine-y3d8_facet-310) | `fe_elem_y3d8` | 310 |
| [y3d8_surface](#routine-y3d8_surface-343) | `fe_elem_y3d8` | 343 |
| [paraplus](#routine-paraplus-668) | `fe_elem_y3d8` | 668 |
| [y3d8_reverse_locate](#routine-y3d8_reverse_locate-687) | `fe_elem_y3d8` | 687 |
| [yx3d8_shl](#routine-yx3d8_shl-857) | `fe_elem_y3d8` | 857 |
| [yx3d8_shl_inv](#routine-yx3d8_shl_inv-901) | `fe_elem_y3d8` | 901 |
| [yx3d8_shl_1](#routine-yx3d8_shl_1-942) | `fe_elem_y3d8` | 942 |
| [yx3d8_shg](#routine-yx3d8_shg-975) | `fe_elem_y3d8` | 975 |
| [y3d8_shg_1](#routine-y3d8_shg_1-1253) | `fe_elem_y3d8` | 1253 |
| [y3d8_bmat](#routine-y3d8_bmat-1342) | `fe_elem_y3d8` | 1342 |
| [y3d8_bmat_1](#routine-y3d8_bmat_1-1478) | `fe_elem_y3d8` | 1478 |
| [y3d8_bmat_mat](#routine-y3d8_bmat_mat-1513) | `fe_elem_y3d8` | 1513 |
| [y3d8_bmat_NL](#routine-y3d8_bmat_nl-1581) | `fe_elem_y3d8` | 1581 |
| [y3d8_prebuild](#routine-y3d8_prebuild-1617) | `fe_elem_y3d8` | 1617 |
| [y3d8_build](#routine-y3d8_build-1803) | `fe_elem_y3d8` | 1803 |
| [y3d8_elstif](#routine-y3d8_elstif-1976) | `fe_elem_y3d8` | 1976 |
| [y3d8_elstif_NL](#routine-y3d8_elstif_nl-2057) | `fe_elem_y3d8` | 2057 |
| [y3d8_forcevector](#routine-y3d8_forcevector-2222) | `fe_elem_y3d8` | 2222 |
| [y3d8_results](#routine-y3d8_results-2298) | `fe_elem_y3d8` | 2298 |
| [y3d8_allocate](#routine-y3d8_allocate-2605) | `fe_elem_y3d8` | 2605 |
| [y3d8_deformation_gradient](#routine-y3d8_deformation_gradient-2805) | `fe_elem_y3d8` | 2805 |
| [y3d8_strain_calc](#routine-y3d8_strain_calc-2937) | `fe_elem_y3d8` | 2937 |
| [y3d8_strain_NL_calc](#routine-y3d8_strain_nl_calc-3054) | `fe_elem_y3d8` | 3054 |
| [y3d8_logarithmic_strain_calc](#routine-y3d8_logarithmic_strain_calc-3253) | `fe_elem_y3d8` | 3253 |
| [y3d8_stress_calc](#routine-y3d8_stress_calc-3398) | `fe_elem_y3d8` | 3398 |
| [y3d8_pk2_to_cauchy](#routine-y3d8_pk2_to_cauchy-3562) | `fe_elem_y3d8` | 3562 |
| [y3d8_failure](#routine-y3d8_failure-3611) | `fe_elem_y3d8` | 3611 |
| [y3d8_failure_cfv](#routine-y3d8_failure_cfv-3916) | `fe_elem_y3d8` | 3916 |
| [y3d8_failure_calc](#routine-y3d8_failure_calc-4067) | `fe_elem_y3d8` | 4067 |
| [y3d8_CFV_damage](#routine-y3d8_cfv_damage-4265) | `fe_elem_y3d8` | 4265 |
| [y3d8_update](#routine-y3d8_update-4323) | `fe_elem_y3d8` | 4323 |
| [y3d8_initialize_mcs](#routine-y3d8_initialize_mcs-4406) | `fe_elem_y3d8` | 4406 |
| [y3d8_update_mcs](#routine-y3d8_update_mcs-4498) | `fe_elem_y3d8` | 4498 |
| [y3d8_standardize_orientations](#routine-y3d8_standardize_orientations-4538) | `fe_elem_y3d8` | 4538 |
| [y3d8_size_integration_arrays](#routine-y3d8_size_integration_arrays-4603) | `fe_elem_y3d8` | 4603 |
| [y3d8_set_integration_point](#routine-y3d8_set_integration_point-4762) | `fe_elem_y3d8` | 4762 |

<a id="routine-y3d8_size-94"></a>
## `y3d8_size`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:94` through line 103. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_size(nsize)
```

**Purpose (source comment):** Return the sizes of various arrays for a general element of this type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_getip-111"></a>
## `y3d8_getip`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:111` through line 131. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_getip(elem,loci,nint)
```

**Purpose (source comment):** Get the integration point spatial locations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `loci` | `real(8), dimension(nsd,nint) :: loci` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | (spatial) locations of integration points |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_all_segments-139"></a>
## `y3d8_all_segments`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:139` through line 182. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_all_segments(elem, seg, dim1, dim2, numseg, numnodes)
```

**Purpose (source comment):** Surface segmentation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `seg` | `integer, dimension(dim1,dim2) :: seg` | `not declared` | `(dim1,dim2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim1` | `integer :: dim1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim2` | `integer :: dim2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numseg` | `integer :: numseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numnodes` | `integer :: numnodes` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`, `sort2`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_segment-191"></a>
## `y3d8_segment`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:191` through line 215. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_segment(elem,iseg,jnode,node_out)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iseg` | `integer :: iseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_all_facets-223"></a>
## `y3d8_all_facets`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:223` through line 300. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_all_facets(elem, facets, dim1, dim2, numfacets, numnodes)
```

**Purpose (source comment):** Get all the facets for a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `facets` | `integer, dimension(dim1,dim2) :: facets` | `not declared` | `(dim1,dim2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim1` | `integer :: dim1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim2` | `integer :: dim2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numfacets` | `integer :: numfacets` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numnodes` | `integer :: numnodes` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`, `sort2`, `sort4`, `y3d8_facet`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_facet-310"></a>
## `y3d8_facet`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:310` through line 334. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_facet(elem,ifacet,jnode,node_out)
```

**Purpose (source comment):** Get the global node index from a particular node on a particular facet

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_surface-343"></a>
## `y3d8_surface`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:343` through line 660. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_surface(elem,ref_int,nint_surf,nnd_surf,nsd_surf,ifacet,inodes,locx,shpi,jaci,norm,moisture)
```

**Purpose (source comment):** Get surface information for a particular facet on the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `ref_int` | `integer :: ref_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration refinement level |
| `nint_surf` | `integer :: nint_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of nodes per facet |
| `nnd_surf` | `integer :: nnd_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of nodes per facet |
| `nsd_surf` | `integer :: nsd_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of spatial dimensions |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the facet |
| `inodes` | `integer, dimension(nnd_surf) :: inodes` | `not declared` | `(nnd_surf)` | required / not marked OPTIONAL | the order of the node list |
| `locx` | `real(8), dimension(nint_surf,nsd_surf) :: locx` | `not declared` | `(nint_surf,nsd_surf)` | required / not marked OPTIONAL | the location of each surface integration point (in global coordinates) |
| `shpi` | `real(8), dimension(nint_surf,nnd_surf) :: shpi` | `not declared` | `(nint_surf,nnd_surf)` | required / not marked OPTIONAL | the value of the each shape function at each integration point (int #, node) |
| `jaci` | `real(8), dimension(nint_surf) :: jaci` | `not declared` | `(nint_surf)` | required / not marked OPTIONAL | the value of the jacobian at each integration point |
| `norm` | `real(8), dimension(nsd_surf) :: norm` | `not declared` | `(nsd_surf)` | required / not marked OPTIONAL | the normal to the element face |
| `moisture` | `real(8), dimension(nint_surf) :: moisture` | `not declared` | `(nint_surf)` | required / not marked OPTIONAL | the normal to the element face |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `fe_norm3`, `pause`, `yx3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-paraplus-668"></a>
## `paraplus`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:668` through line 678. Scope: `fe_elem_y3d8`. Kind: function.

```fortran
function paraplus(i,ref)
```

**Purpose (curated from implementation):** Map integer subdivision position i to the parent coordinate 2*i/ref-1. This is an arithmetic helper for layered-element interpolation, not a material law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Subdivision position; i=0 maps to -1 and i=ref maps to +1. (curated from implementation at the stated source location) |
| `ref` | `integer :: ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonzero reference subdivision count used as the divisor. (curated from implementation at the stated source location) |

Return: `paraplus`. Declaration: `real(8) :: paraplus`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-y3d8_reverse_locate-687"></a>
## `y3d8_reverse_locate`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:687` through line 815. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_reverse_locate(elem,coord,xip,shp,tol,iter)
```

**Purpose (source comment):** Determine the Xi, Eta, and Zeta parameters for an element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `coord` | `real(8), dimension(nsd) :: coord` | `not declared` | `(nsd)` | required / not marked OPTIONAL | coordinates of point of interest |
| `xip` | `real(8), dimension(nsd) :: xip` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | value of the shape functions |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tolerance |
| `iter` | `integer :: iter` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of iterations to achieve convergence |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `yx3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-yx3d8_shl-857"></a>
## `yx3d8_shl`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:857` through line 885. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine yx3d8_shl(nint,isoa,isop,shp,shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isoa` | `real(8), dimension(nsd,nen) :: isoa` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | parameteric locations of nodes |
| `isop` | `real(8), dimension(nsd,nint) :: isop` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | parametric locations of elements |
| `shp` | `real(8), dimension(nen,nint) :: shp` | `not declared` | `(nen,nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl` | `real(8), dimension(nsd,nen,nint) :: shl` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-yx3d8_shl_inv-901"></a>
## `yx3d8_shl_inv`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:901` through line 929. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine yx3d8_shl_inv(nint,shp_inv,isoa,isop)
```

**Purpose (source comment):** Calculate the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp_inv` | `real(8), dimension(nen,nint) :: shp_inv` | `not declared` | `(nen,nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `isoa` | `real(8), dimension (:,:) :: isoa` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isop` | `real(8), dimension (:,:) :: isop` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-yx3d8_shl_1-942"></a>
## `yx3d8_shl_1`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:942` through line 962. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine yx3d8_shl_1(xi_1,isoa,shp,shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isoa` | `real(8), dimension(nsd,nen) :: isoa` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | parameteric locations of nodes |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-yx3d8_shg-975"></a>
## `yx3d8_shg`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:975` through line 1060. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine yx3d8_shg(elem,nint,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculate global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |
| `shl` | `real(8), dimension(nsd,nen,nint) :: shl` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen,nint) :: shg` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8), dimension(*) :: jac` | `not declared` | `(*)` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-y3d8_shg_1-1253"></a>
## `y3d8_shg_1`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1253` through line 1332. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_shg_1(elem,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculate the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8) :: jac` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-y3d8_bmat-1342"></a>
## `y3d8_bmat`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1342` through line 1468. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_bmat( elem,     shg,bmat, iint, nint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shg` | `real(8),dimension(nsd,nen,nint) :: shg` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_bmat_1-1478"></a>
## `y3d8_bmat_1`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1478` through line 1502. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_bmat_1(shg,bmat)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |

<a id="routine-y3d8_bmat_mat-1513"></a>
## `y3d8_bmat_mat`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1513` through line 1570. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_bmat_mat(shg,bmat_mat,F,iint,nint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen,nint) :: shg` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat_mat` | `real(8),dimension(nstr,nsd*nen) :: bmat_mat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix for TL formulation |
| `F` | `real(8),dimension(nsd,nsd) :: F` | `not declared` | `(nsd,nsd)` | required / not marked OPTIONAL | deformation gradient |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_bmat_nl-1581"></a>
## `y3d8_bmat_NL`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1581` through line 1608. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_bmat_NL(shl,bmat_NL,iint, nint)
```

**Purpose (source comment):** Calculate the nonlinear strain-displacement (b_NL-matrix) at a

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shl` | `real(8),dimension(nsd,nen,nint),intent(in) :: shl` | `in` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions with respect to local coordinates |
| `bmat_NL` | `real(8),dimension(9,nsd*nen),intent(out) :: bmat_NL` | `out` | `(9,nsd*nen)` | required / not marked OPTIONAL | the nonlinear b_NL-matrix |
| `iint` | `integer,intent(in) :: iint` | `in` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_prebuild-1617"></a>
## `y3d8_prebuild`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1617` through line 1795. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_prebuild(elem)
```

**Purpose (source comment):** Create and store the jacobian, shape functions local and global derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `y3d8_bmat`, `y3d8_bmat_NL`, `yx3d8_shg`, `yx3d8_shl`, `yx3d8_shl_1`, `yx3d8_shl_inv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_build-1803"></a>
## `y3d8_build`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1803` through line 1968. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_build(elem, constit_id, deltaT)
```

**Purpose (source comment):** Build a group of y3d8 elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temparature change |

Direct `USE` dependencies: `fe_types`, `fe_utilities`, `file_io_m`.

Direct `CALL` targets: `y3d8_elstif`, `y3d8_elstif_NL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_elstif-1976"></a>
## `y3d8_elstif`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:1976` through line 2049. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_elstif(nint, cmat0,bmat,gjh,eps0,elstif,id,isZero)
```

**Purpose (source comment):** Generate the element stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cmat0` | `real(8), dimension(nstr,nstr,nint) :: cmat0` | `not declared` | `(nstr,nstr,nint)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `bmat` | `real(8), dimension(nstr,nee,nint) :: bmat` | `not declared` | `(nstr,nee,nint)` | required / not marked OPTIONAL | the strain-displacement matrix |
| `gjh` | `real(8), dimension(nint) :: gjh` | `not declared` | `(nint)` | required / not marked OPTIONAL | the "weight" assigned to each integration point |
| `eps0` | `real(8), dimension(nstr,nint) :: eps0` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | initial strains at every integration point |
| `elstif` | `real(8), dimension(nee,nee) :: elstif` | `not declared` | `(nee,nee)` | required / not marked OPTIONAL | the (temporary) element stiffness matrix |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isZero` | `logical :: isZero` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_elstif_nl-2057"></a>
## `y3d8_elstif_NL`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:2057` through line 2212. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_elstif_NL(nint,cmat0,bmat,bmat_mat,bmat_NL,gjh,sig_int,elstif,elstif_NL,force,id)
```

**Purpose (source comment):** Generate the element tangent stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cmat0` | `real(8), dimension(nstr,nstr,nint), intent(in) :: cmat0` | `in` | `(nstr,nstr,nint)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `bmat` | `real(8), dimension(nstr,nee,nint), intent(in) :: bmat` | `in` | `(nstr,nee,nint)` | required / not marked OPTIONAL | the strain-displacement matrix |
| `bmat_mat` | `real(8), dimension(nstr,nee,nint), intent(in) :: bmat_mat` | `in` | `(nstr,nee,nint)` | required / not marked OPTIONAL | the strain-displacement matrix multiplied by deformation gradient |
| `bmat_NL` | `real(8), dimension(9,nee,nint), intent(in) :: bmat_NL` | `in` | `(9,nee,nint)` | required / not marked OPTIONAL | the nonlinear strain-displacement matrix |
| `gjh` | `real(8), dimension(nint), intent(in) :: gjh` | `in` | `(nint)` | required / not marked OPTIONAL | the "weight" assigned to each integration point |
| `sig_int` | `real(8), dimension(nstr,nint), intent(in) :: sig_int` | `in` | `(nstr,nint)` | required / not marked OPTIONAL | stress at each integration point |
| `elstif` | `real(8), dimension(nee,nee), intent(out) :: elstif` | `out` | `(nee,nee)` | required / not marked OPTIONAL | the (temporary) element stiffness matrix |
| `elstif_NL` | `real(8), dimension(nee), intent(out) :: elstif_NL` | `out` | `(nee)` | required / not marked OPTIONAL | the nonlinear internal force K(u) |
| `force` | `real(8), dimension(nee), intent(out) :: force` | `out` | `(nee)` | required / not marked OPTIONAL | the force |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `material_m`.

<a id="routine-y3d8_forcevector-2222"></a>
## `y3d8_forcevector`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:2222` through line 2290. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine  y3d8_forcevector(elem)
```

**Purpose (source comment):** Generate the element FORCE VECTOR Similar to elem%elstiff_NL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_types`.

<a id="routine-y3d8_results-2298"></a>
## `y3d8_results`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:2298` through line 2596. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_results(boundary_id,elem,constit_id,temp,disps,ksyst)
```

**Purpose (source comment):** Get the stress and strain results for all the elements in a group of elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | dummy index |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | coordinate system |

Direct `USE` dependencies: `boundary_m`, `fe_types`.

Direct `CALL` targets: `y3d8_deformation_gradient`, `y3d8_forcevector`, `y3d8_logarithmic_strain_calc`, `y3d8_strain_calc`, `y3d8_strain_NL_calc`, `y3d8_stress_calc`, `y3d8_update_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_allocate-2605"></a>
## `y3d8_allocate`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:2605` through line 2797. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_allocate(elem)
```

**Purpose (source comment):** Allocate memory for a y3d8 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element),pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |

Direct `CALL` targets: `y3d8_size_integration_arrays`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_deformation_gradient-2805"></a>
## `y3d8_deformation_gradient`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:2805` through line 2928. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_deformation_gradient(elem,disps, def_grad_center)
```

**Purpose (source comment):** Calculate the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `def_grad_center` | `real(8), intent(inout) :: def_grad_center(nsd,nsd)` | `inout` | `(nsd,nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `y3d8_shg_1`, `yx3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_strain_calc-2937"></a>
## `y3d8_strain_calc`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:2937` through line 3045. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_strain_calc(elem,disps,strain,strain_tot)
```

**Purpose (source comment):** Calculate strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_strain_nl_calc-3054"></a>
## `y3d8_strain_NL_calc`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:3054` through line 3245. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_strain_NL_calc(elem,disps,strain,strain_tot)
```

**Purpose (source comment):** Calculate the global Green-Lagrange strains for the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8), dimension(:,:) :: strain` | `not declared` | `(:,:)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `dgemv`, `y3d8_bmat_mat`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_logarithmic_strain_calc-3253"></a>
## `y3d8_logarithmic_strain_calc`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:3253` through line 3371. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_logarithmic_strain_calc(elem,eps_log_int)
```

**Purpose (source comment):** Calculate logarithmic strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eps_log_int` | `real(8) :: eps_log_int(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `dsyevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_stress_calc-3398"></a>
## `y3d8_stress_calc`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:3398` through line 3555. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_stress_calc(elem_in, constit_id, temp, nrgden, ksyst, nonlinear)
```

**Purpose (source comment):** Calculate stresses

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem_in` | `class(*) :: elem_in` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `nrgden` | `real(8) :: nrgden(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | the energy density |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | coordinate system |
| `nonlinear` | `logical, optional :: nonlinear` | `not declared` | `scalar / see type` | optional; see declaration | perform the nonlinear stress calc (pk2 =&gt; cauchy transformation) |

Direct `CALL` targets: `con_damage`, `con_initial`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_pk2_to_cauchy-3562"></a>
## `y3d8_pk2_to_cauchy`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:3562` through line 3602. Scope: `fe_elem_y3d8`. Kind: function.

```fortran
function y3d8_pk2_to_cauchy(pk2, def) result(sig)
```

**Purpose (source comment):** Calculate Cauhy stresses from Piola Kirchhoff 2 stress

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pk2` | `real(8) :: pk2(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | pk2 stress in compacted form at integration point |
| `def` | `real(8) :: def(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | deformation gradient at integration point |

Return: `sig`. Declaration: `real(8) :: sig(size(pk2))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `fe_utilities`.

<a id="routine-y3d8_failure-3611"></a>
## `y3d8_failure`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:3611` through line 3907. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_failure(boundary_id,elem,constit_id,failure_mode,temp,nsize,fill_count,max_fail,all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
```

**Purpose (source comment):** Check for failure based on various criteria

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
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
| `cwv` | `integer :: cwv` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the value of the 'cmv' option for the output id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to y3d8_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

<a id="routine-y3d8_failure_cfv-3916"></a>
## `y3d8_failure_cfv`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:3916` through line 4058. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_failure_cfv(boundary_id,elem,constit_id,temp,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
```

**Purpose (source comment):** Check for failure based on various criteria

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `flev` | `integer :: flev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of failure levels |
| `fmod` | `integer :: fmod` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of failure modes |
| `vnew` | `real(8), dimension(flev+1,fmod) :: vnew` | `not declared` | `(flev+1,fmod)` | required / not marked OPTIONAL | new volume numbers |
| `vold` | `real(8), dimension(flev+1,fmod) :: vold` | `not declared` | `(flev+1,fmod)` | required / not marked OPTIONAL | old volume numbers |
| `vvll` | `real(8), dimension(flev,20) :: vvll` | `not declared` | `(flev,20)` | required / not marked OPTIONAL | same as vvl in module 3 |
| `maxfai` | `real(8), dimension(20) :: maxfai` | `not declared` | `(20)` | required / not marked OPTIONAL | current maximum values for the failure criteria |
| `volendel` | `real(8) :: volendel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | volume calculated for endel |
| `cwv` | `integer :: cwv` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the value of the 'cmv' option for the output id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to y3d8_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `y3d8_failure_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_failure_calc-4067"></a>
## `y3d8_failure_calc`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4067` through line 4257. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_failure_calc(boundary_id,elem,constit_id,fatigue,Dtemp)
```

**Purpose (source comment):** Calculate failure criteria at integration points

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | dummy index |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `fatigue` | `integer :: fatigue` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | flag indicating fatigue should be evaluated |
| `Dtemp` | `real(8) :: Dtemp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Dtem of ibn calculation |

Direct `USE` dependencies: `boundary_m`, `failure_m`, `material_m`, `output_m`.

Direct `CALL` targets: `CON_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_cfv_damage-4265"></a>
## `y3d8_CFV_damage`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4265` through line 4315. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_CFV_damage(elem, output_id, fe_CFV_out)
```

**Purpose (curated from implementation):** Apply CFV-controlled continuum-damage updates at this element type's integration points. Require a CFV output object, form the threshold from Qc_c0*CFV_max, update damage when the failure criterion exceeds it, and retain fiber damage history. Uses shared material/output state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working finite element whose damage/history fields are changed. (curated from implementation at the stated source location) |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output configuration supplying damage and fiber-degradation values. (curated from implementation at the stated source location) |
| `fe_CFV_out` | `integer :: fe_CFV_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output object with positive cwv, supplying CFV thresholds and load-control state. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `material_m`, `output_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_update-4323"></a>
## `y3d8_update`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4323` through line 4398. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_update(boundary_id,elem)
```

**Purpose (source comment):** Stores current damage variable (elem%dmg) into the fiber history

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `boundary_m`, `crack_m`.

<a id="routine-y3d8_initialize_mcs-4406"></a>
## `y3d8_initialize_mcs`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4406` through line 4490. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_initialize_mcs(elem)
```

**Purpose (source comment):** Initializes the elements MCSi and MCSu arrays

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `CALL` targets: `yx3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_update_mcs-4498"></a>
## `y3d8_update_mcs`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4498` through line 4526. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_update_mcs(elem, def_grad_center)
```

**Purpose (source comment):** Update the dynamic MCS using the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `def_grad_center` | `real(8), optional :: def_grad_center(:,:)` | `not declared` | `(:,:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `decompose_deformation_gradient`, `deform_mcs_using_F`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_standardize_orientations-4538"></a>
## `y3d8_standardize_orientations`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4538` through line 4593. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_standardize_orientations(elem, constit_id)
```

**Purpose (source comment):** standardize the elements orientations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive id |

Direct `USE` dependencies: `fe_utilities`, `trans_utils`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-y3d8_size_integration_arrays-4603"></a>
## `y3d8_size_integration_arrays`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4603` through line 4752. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_size_integration_arrays(elem,number_gp)
```

**Purpose (source comment):** Allocates the sizes of the arrays for the integration scheme

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `number_gp` | `integer :: number_gp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-y3d8_set_integration_point-4762"></a>
## `y3d8_set_integration_point`

Source: `source/libbsam/mod_fe_elem_y3d8.f90:4762` through line 4778. Scope: `fe_elem_y3d8`. Kind: subroutine.

```fortran
subroutine y3d8_set_integration_point(elem,ipt,p1,p2,p3,gwt)
```

**Purpose (source comment):** Set a single point in the integration scheme for an x3d8

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element to use |
| `ipt` | `integer :: ipt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point number |
| `p1` | `real(8) :: p1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `p2` | `real(8) :: p2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `p3` | `real(8) :: p3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `gwt` | `real(8) :: gwt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | gauss weighting function |
