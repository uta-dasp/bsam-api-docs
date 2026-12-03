# `source/libbsam/mod_fe_elem_c3d8.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `8e29e86f32620ea8009660f6394a739bbe6abc5da3375711a300f13c63a70d66`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 3283 | `type is (fe_element)` |
| 3345 | `type is (fe_etwin)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [c3d8_size](#routine-c3d8_size-88) | `fe_elem_c3d8` | 88 |
| [c3d8_getip](#routine-c3d8_getip-105) | `fe_elem_c3d8` | 105 |
| [c3d8_all_segments](#routine-c3d8_all_segments-130) | `fe_elem_c3d8` | 130 |
| [c3d8_segment](#routine-c3d8_segment-182) | `fe_elem_c3d8` | 182 |
| [c3d8_all_facets](#routine-c3d8_all_facets-214) | `fe_elem_c3d8` | 214 |
| [c3d8_facet](#routine-c3d8_facet-301) | `fe_elem_c3d8` | 301 |
| [c3d8_surface](#routine-c3d8_surface-334) | `fe_elem_c3d8` | 334 |
| [paraplus](#routine-paraplus-667) | `fe_elem_c3d8` | 667 |
| [c3d8_reverse_locate](#routine-c3d8_reverse_locate-686) | `fe_elem_c3d8` | 686 |
| [c3d8_shl](#routine-c3d8_shl-840) | `fe_elem_c3d8` | 840 |
| [c3d8_shl_inv](#routine-c3d8_shl_inv-881) | `fe_elem_c3d8` | 881 |
| [c3d8_shl_1](#routine-c3d8_shl_1-909) | `fe_elem_c3d8` | 909 |
| [c3d8_shg](#routine-c3d8_shg-941) | `fe_elem_c3d8` | 941 |
| [c3d8_shg_1](#routine-c3d8_shg_1-1059) | `fe_elem_c3d8` | 1059 |
| [c3d8_bmat](#routine-c3d8_bmat-1148) | `fe_elem_c3d8` | 1148 |
| [c3d8_bmat_1](#routine-c3d8_bmat_1-1290) | `fe_elem_c3d8` | 1290 |
| [c3d8_bmat_mat](#routine-c3d8_bmat_mat-1325) | `fe_elem_c3d8` | 1325 |
| [c3d8_bmat_mat_avg_dilat](#routine-c3d8_bmat_mat_avg_dilat-1393) | `fe_elem_c3d8` | 1393 |
| [c3d8_bmat_NL](#routine-c3d8_bmat_nl-1462) | `fe_elem_c3d8` | 1462 |
| [c3d8_prebuild](#routine-c3d8_prebuild-1496) | `fe_elem_c3d8` | 1496 |
| [c3d8_build](#routine-c3d8_build-1672) | `fe_elem_c3d8` | 1672 |
| [c3d8_elstif](#routine-c3d8_elstif-1870) | `fe_elem_c3d8` | 1870 |
| [c3d8_elstif_NL](#routine-c3d8_elstif_nl-1948) | `fe_elem_c3d8` | 1948 |
| [c3d8_forcevector](#routine-c3d8_forcevector-2112) | `fe_elem_c3d8` | 2112 |
| [c3d8_results](#routine-c3d8_results-2185) | `fe_elem_c3d8` | 2185 |
| [c3d8_allocate](#routine-c3d8_allocate-2451) | `fe_elem_c3d8` | 2451 |
| [c3d8_deformation_gradient](#routine-c3d8_deformation_gradient-2665) | `fe_elem_c3d8` | 2665 |
| [c3d8_strain_calc](#routine-c3d8_strain_calc-2793) | `fe_elem_c3d8` | 2793 |
| [c3d8_strain_NL_calc](#routine-c3d8_strain_nl_calc-2936) | `fe_elem_c3d8` | 2936 |
| [c3d8_logarithmic_strain_calc](#routine-c3d8_logarithmic_strain_calc-3118) | `fe_elem_c3d8` | 3118 |
| [c3d8_stress_calc](#routine-c3d8_stress_calc-3259) | `fe_elem_c3d8` | 3259 |
| [c3d8_pk2_to_cauchy](#routine-c3d8_pk2_to_cauchy-3422) | `fe_elem_c3d8` | 3422 |
| [c3d8_failure](#routine-c3d8_failure-3471) | `fe_elem_c3d8` | 3471 |
| [c3d8_failure_cfv](#routine-c3d8_failure_cfv-3716) | `fe_elem_c3d8` | 3716 |
| [c3d8_failure_calc](#routine-c3d8_failure_calc-3858) | `fe_elem_c3d8` | 3858 |
| [c3d8_CFV_damage](#routine-c3d8_cfv_damage-4051) | `fe_elem_c3d8` | 4051 |
| [c3d8_update](#routine-c3d8_update-4107) | `fe_elem_c3d8` | 4107 |
| [c3d8_initialize_mcs](#routine-c3d8_initialize_mcs-4193) | `fe_elem_c3d8` | 4193 |
| [c3d8_update_mcs](#routine-c3d8_update_mcs-4281) | `fe_elem_c3d8` | 4281 |
| [c3d8_standardize_orientations](#routine-c3d8_standardize_orientations-4317) | `fe_elem_c3d8` | 4317 |
| [contact_offsetsurf](#routine-contact_offsetsurf-4380) | `fe_elem_c3d8` | 4380 |

<a id="routine-c3d8_size-88"></a>
## `c3d8_size`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:88` through line 97. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_size(nsize)
```

**Purpose (source comment):** Return the sizes of various arrays for a general element of this type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d8_getip-105"></a>
## `c3d8_getip`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:105` through line 122. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_getip(elem,loci)
```

**Purpose (source comment):** Get the integration point spatial locations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `loci` | `real(8), dimension(nsd,nint) :: loci` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | (spatial) locations of integration points |

<a id="routine-c3d8_all_segments-130"></a>
## `c3d8_all_segments`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:130` through line 173. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_all_segments(elem, seg, dim1, dim2, numseg, numnodes)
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

<a id="routine-c3d8_segment-182"></a>
## `c3d8_segment`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:182` through line 206. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_segment(elem,iseg,jnode,node_out)
```

**Purpose (source comment):** Get the global node index (out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iseg` | `integer :: iseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_all_facets-214"></a>
## `c3d8_all_facets`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:214` through line 291. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_all_facets(elem, facets, dim1, dim2, numfacets, numnodes)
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

Direct `CALL` targets: `c3d8_facet`, `pause`, `sort2`, `sort4`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_facet-301"></a>
## `c3d8_facet`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:301` through line 325. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_facet(elem,ifacet,jnode,node_out)
```

**Purpose (source comment):** Get the global node index from a particular node on a particular facet

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_surface-334"></a>
## `c3d8_surface`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:334` through line 659. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_surface(elem,ref_int,nint_surf,nnd_surf,nsd_surf,ifacet,inodes,locx,shpi,jaci,norm,moisture,defcoord)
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
| `defcoord` | `logical :: defcoord` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | use the original coordinates or the deformed coordinates |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d8_shl_1`, `fe_norm3`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-paraplus-667"></a>
## `paraplus`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:667` through line 677. Scope: `fe_elem_c3d8`. Kind: function.

```fortran
function paraplus(i,ref)
```

**Purpose (curated from implementation):** Map integer subdivision position i to the parent coordinate 2*i/ref-1. This is an arithmetic helper for layered-element interpolation, not a material law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Subdivision position; i=0 maps to -1 and i=ref maps to +1. (curated from implementation at the stated source location) |
| `ref` | `integer :: ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonzero reference subdivision count used as the divisor. (curated from implementation at the stated source location) |

Return: `paraplus`. Declaration: `real(8) :: paraplus`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d8_reverse_locate-686"></a>
## `c3d8_reverse_locate`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:686` through line 827. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_reverse_locate(elem,coord,xip,shp,tol,iter,defcoord)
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
| `defcoord` | `logical :: defcoord` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | use the original coordinates or the deformed ones |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_shl-840"></a>
## `c3d8_shl`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:840` through line 867. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_shl(gwt,shp,shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gwt` | `real(8), dimension(nint) :: gwt` | `not declared` | `(nint)` | required / not marked OPTIONAL | gauss weights |
| `shp` | `real(8), dimension(nen,nint) :: shp` | `not declared` | `(nen,nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl` | `real(8), dimension(nsd,nen,nint) :: shl` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-c3d8_shl_inv-881"></a>
## `c3d8_shl_inv`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:881` through line 899. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_shl_inv(shp)
```

**Purpose (source comment):** Calculate the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shp` | `real(8), dimension(nen,nint) :: shp` | `not declared` | `(nen,nint)` | required / not marked OPTIONAL | values of each shape function at integration point |

<a id="routine-c3d8_shl_1-909"></a>
## `c3d8_shl_1`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:909` through line 929. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_shl_1(xi_1,shp,shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape functions at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d8_shg-941"></a>
## `c3d8_shg`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:941` through line 1048. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_shg(elem,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculates global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd,nen,nint) :: shl` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen,nint) :: shg` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8), dimension(nint) :: jac` | `not declared` | `(nint)` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

Direct `USE` dependencies: `file_io_m`.

<a id="routine-c3d8_shg_1-1059"></a>
## `c3d8_shg_1`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1059` through line 1138. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_shg_1(elem,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculate global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8) :: jac` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-c3d8_bmat-1148"></a>
## `c3d8_bmat`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1148` through line 1280. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_bmat( elem,         shg,bmat, iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shg` | `real(8),dimension(nsd,nen,nint) :: shg` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d8_bmat_1-1290"></a>
## `c3d8_bmat_1`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1290` through line 1314. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_bmat_1(shg,bmat)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |

<a id="routine-c3d8_bmat_mat-1325"></a>
## `c3d8_bmat_mat`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1325` through line 1386. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_bmat_mat(gwj, shg,bmat_mat,F,iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gwj` | `real(8) :: gwj(nint)` | `not declared` | `(nint)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shg` | `real(8),dimension(nsd,nen,nint) :: shg` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat_mat` | `real(8),dimension(nstr,nsd*nen) :: bmat_mat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix for TL formulation |
| `F` | `real(8),dimension(nsd,nsd) :: F` | `not declared` | `(nsd,nsd)` | required / not marked OPTIONAL | deformation gradient |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d8_bmat_mat_avg_dilat-1393"></a>
## `c3d8_bmat_mat_avg_dilat`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1393` through line 1453. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_bmat_mat_avg_dilat(elem)
```

**Purpose (source comment):** Correction of the bmat_mat for average dilatation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |

<a id="routine-c3d8_bmat_nl-1462"></a>
## `c3d8_bmat_NL`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1462` through line 1487. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_bmat_NL(shl,bmat_NL,iint)
```

**Purpose (source comment):** Calculate the nonlinear strain-displacement (b_NL-matrix) at a

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shl` | `real(8),dimension(nsd,nen,nint),intent(in) :: shl` | `in` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions with respect to local coordinates |
| `bmat_NL` | `real(8),dimension(9,nsd*nen),intent(out) :: bmat_NL` | `out` | `(9,nsd*nen)` | required / not marked OPTIONAL | the nonlinear b_NL-matrix |
| `iint` | `integer,intent(in) :: iint` | `in` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d8_prebuild-1496"></a>
## `c3d8_prebuild`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1496` through line 1664. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_prebuild(elem)
```

**Purpose (source comment):** Create and store the jacobian, shape functions local and global derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d8_bmat`, `c3d8_bmat_NL`, `c3d8_shg`, `c3d8_shl`, `c3d8_shl_1`, `c3d8_shl_inv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_build-1672"></a>
## `c3d8_build`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1672` through line 1862. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_build(elem, constit_id, deltaT)
```

**Purpose (source comment):** Build a group of c3d8 elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temparature change |

Direct `USE` dependencies: `constit_m`, `fe_types`, `fe_utilities`, `file_io_m`, `material_m`.

Direct `CALL` targets: `c3d8_elstif`, `c3d8_elstif_NL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_elstif-1870"></a>
## `c3d8_elstif`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1870` through line 1940. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_elstif(cmat0,bmat,gjh,eps0,elstif,id,isZero)
```

**Purpose (source comment):** Generate the element stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cmat0` | `real(8), dimension(nstr,nstr,nint) :: cmat0` | `not declared` | `(nstr,nstr,nint)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `bmat` | `real(8), dimension(nstr,nee,nint) :: bmat` | `not declared` | `(nstr,nee,nint)` | required / not marked OPTIONAL | the strain-displacement matrix |
| `gjh` | `real(8), dimension(nint) :: gjh` | `not declared` | `(nint)` | required / not marked OPTIONAL | the "weight" assigned to each integration point |
| `eps0` | `real(8), dimension(nstr,nint) :: eps0` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | initial strains at every integration point |
| `elstif` | `real(8), dimension(nee,nee) :: elstif` | `not declared` | `(nee,nee)` | required / not marked OPTIONAL | the (temporary) element stiffness matrix |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isZero` | `logical :: isZero` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d8_elstif_nl-1948"></a>
## `c3d8_elstif_NL`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:1948` through line 2102. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_elstif_NL(cmat0,bmat,bmat_mat,bmat_NL,gjh,sig_int,elstif,elstif_NL,force,id)
```

**Purpose (source comment):** Generate the element tangent stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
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

<a id="routine-c3d8_forcevector-2112"></a>
## `c3d8_forcevector`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:2112` through line 2177. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine  c3d8_forcevector(elem)
```

**Purpose (source comment):** Generate the element FORCE VECTOR Similar to elem%elstiff_NL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_types`.

<a id="routine-c3d8_results-2185"></a>
## `c3d8_results`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:2185` through line 2442. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_results(boundary_id,elem,constit_id,temp,disps,ksyst,eps_int,sig_int)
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
| `eps_int` | `real(8), dimension(nstr,nint) :: eps_int` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | strain tensor at a particular integration point |
| `sig_int` | `real(8), dimension(nstr,nint) :: sig_int` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | stress tensor at a particular integration point |

Direct `USE` dependencies: `boundary_m`, `fe_types`.

Direct `CALL` targets: `c3d8_deformation_gradient`, `c3d8_forcevector`, `c3d8_logarithmic_strain_calc`, `c3d8_strain_calc`, `c3d8_strain_NL_calc`, `c3d8_stress_calc`, `c3d8_update_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_allocate-2451"></a>
## `c3d8_allocate`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:2451` through line 2657. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_allocate(elem)
```

**Purpose (source comment):** Allocate memory for a c3d8 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |

<a id="routine-c3d8_deformation_gradient-2665"></a>
## `c3d8_deformation_gradient`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:2665` through line 2784. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_deformation_gradient(elem,disps, def_grad_center)
```

**Purpose (source comment):** Calculate the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `def_grad_center` | `real(8), intent(inout) :: def_grad_center(nsd,nsd)` | `inout` | `(nsd,nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d8_shg_1`, `c3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_strain_calc-2793"></a>
## `c3d8_strain_calc`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:2793` through line 2927. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_strain_calc(elem,disps,strain,strain_tot)
```

**Purpose (source comment):** Calculate strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_strain_nl_calc-2936"></a>
## `c3d8_strain_NL_calc`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:2936` through line 3110. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_strain_NL_calc(elem,disps,strain,strain_tot)
```

**Purpose (source comment):** Calculate the global Green-Lagrange strains for the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `c3d8_bmat_mat`, `c3d8_bmat_mat_avg_dilat`, `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_logarithmic_strain_calc-3118"></a>
## `c3d8_logarithmic_strain_calc`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:3118` through line 3232. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_logarithmic_strain_calc(elem,eps_log_int)
```

**Purpose (source comment):** Calculate logarithmic strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eps_log_int` | `real(8), dimension(nstr,nint) :: eps_log_int` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `dsyevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_stress_calc-3259"></a>
## `c3d8_stress_calc`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:3259` through line 3415. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_stress_calc(elem_in, constit_id, temp, nrgden, ksyst, nonlinear)
```

**Purpose (source comment):** Calculate stresses

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem_in` | `class(*) :: elem_in` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `nrgden` | `real(8) :: nrgden(nint)` | `not declared` | `(nint)` | required / not marked OPTIONAL | the energy density |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | coordinate system |
| `nonlinear` | `logical, optional :: nonlinear` | `not declared` | `scalar / see type` | optional; see declaration | perform the nonlinear stress calc (pk2 =&gt; cauchy transformation) |

Direct `CALL` targets: `con_damage`, `con_initial`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_pk2_to_cauchy-3422"></a>
## `c3d8_pk2_to_cauchy`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:3422` through line 3462. Scope: `fe_elem_c3d8`. Kind: function.

```fortran
function c3d8_pk2_to_cauchy(pk2, def) result(sig)
```

**Purpose (source comment):** Calculate Cauhy stresses from Piola Kirchhoff 2 stress

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pk2` | `real(8) :: pk2(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | pk2 stress in compacted form at integration point |
| `def` | `real(8) :: def(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | deformation gradient at integration point |

Return: `sig`. Declaration: `real(8) :: sig(size(pk2))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `fe_utilities`.

<a id="routine-c3d8_failure-3471"></a>
## `c3d8_failure`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:3471` through line 3707. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_failure(boundary_id,elem,constit_id,failure_mode,temp,nsize, fill_count,max_fail,all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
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
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to c3d8_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

<a id="routine-c3d8_failure_cfv-3716"></a>
## `c3d8_failure_cfv`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:3716` through line 3848. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_failure_cfv(boundary_id,elem,constit_id,temp,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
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
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to c3d8_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `c3d8_failure_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_failure_calc-3858"></a>
## `c3d8_failure_calc`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:3858` through line 4043. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_failure_calc(boundary_id,elem,constit_id,  fatigue, Dtemp)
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

<a id="routine-c3d8_cfv_damage-4051"></a>
## `c3d8_CFV_damage`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:4051` through line 4099. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_CFV_damage(elem, output_id, fe_CFV_out)
```

**Purpose (curated from implementation):** Apply CFV-controlled continuum-damage updates at this element type's integration points. Require a CFV output object, form the threshold from Qc_c0*CFV_max, update damage when the failure criterion exceeds it, and retain fiber damage history. Uses shared material/output state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working finite element whose damage/history fields are changed. (curated from implementation at the stated source location) |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output configuration supplying damage and fiber-degradation values. (curated from implementation at the stated source location) |
| `fe_CFV_out` | `integer :: fe_CFV_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output object with positive cwv, supplying CFV thresholds and load-control state. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `material_m`, `output_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_update-4107"></a>
## `c3d8_update`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:4107` through line 4185. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_update(boundary_id,elem)
```

**Purpose (source comment):** Stores current damage variable (elem%dmg) into the fiber history

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `boundary_m`, `crack_m`.

<a id="routine-c3d8_initialize_mcs-4193"></a>
## `c3d8_initialize_mcs`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:4193` through line 4273. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_initialize_mcs(elem)
```

**Purpose (source comment):** Initializes the elements MCSi and MCSu arrays

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `CALL` targets: `c3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_update_mcs-4281"></a>
## `c3d8_update_mcs`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:4281` through line 4305. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_update_mcs(elem, def_grad_center)
```

**Purpose (source comment):** Update the dynamic MCS using the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `def_grad_center` | `real(8), optional :: def_grad_center(:,:)` | `not declared` | `(:,:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `decompose_deformation_gradient`, `deform_mcs_using_F`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d8_standardize_orientations-4317"></a>
## `c3d8_standardize_orientations`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:4317` through line 4372. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine c3d8_standardize_orientations(elem, constit_id)
```

**Purpose (source comment):** standardize the elements orientations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive id |

Direct `USE` dependencies: `fe_utilities`, `trans_utils`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-contact_offsetsurf-4380"></a>
## `contact_offsetsurf`

Source: `source/libbsam/mod_fe_elem_c3d8.f90:4380` through line 4450. Scope: `fe_elem_c3d8`. Kind: subroutine.

```fortran
subroutine contact_offsetsurf(elem,ifacet,frcomp,frval)
```

**Purpose (source comment):** Get surface information for a particular facet on the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the facet |
| `frcomp` | `integer :: frcomp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the component for the free surface |
| `frval` | `real(8) :: frval` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the component values of the locations of each IP |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
