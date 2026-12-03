# `source/libbsam/mod_fe_elem_c3d4.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `3f54568d259c1084c92ba34e80cd2186c04a11b01ce41b477b8ea0710896567c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 3300 | `type is (fe_element)` |
| 3355 | `type is (fe_etwin)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [c3d4_size](#routine-c3d4_size-108) | `fe_elem_c3d4` | 108 |
| [c3d4_getip](#routine-c3d4_getip-124) | `fe_elem_c3d4` | 124 |
| [c3d4_all_segments](#routine-c3d4_all_segments-148) | `fe_elem_c3d4` | 148 |
| [c3d4_segment](#routine-c3d4_segment-199) | `fe_elem_c3d4` | 199 |
| [c3d4_all_facets](#routine-c3d4_all_facets-230) | `fe_elem_c3d4` | 230 |
| [c3d4_facet](#routine-c3d4_facet-316) | `fe_elem_c3d4` | 316 |
| [c3d4_surface](#routine-c3d4_surface-348) | `fe_elem_c3d4` | 348 |
| [paraplus](#routine-paraplus-554) | `fe_elem_c3d4` | 554 |
| [c3d4_reverse_locate](#routine-c3d4_reverse_locate-570) | `fe_elem_c3d4` | 570 |
| [c3d4_shl](#routine-c3d4_shl-725) | `fe_elem_c3d4` | 725 |
| [c3d4_shl_lin](#routine-c3d4_shl_lin-748) | `fe_elem_c3d4` | 748 |
| [c3d4_shl_inv](#routine-c3d4_shl_inv-813) | `fe_elem_c3d4` | 813 |
| [c3d4_shl_1](#routine-c3d4_shl_1-849) | `fe_elem_c3d4` | 849 |
| [c3d4_shl_lin_1](#routine-c3d4_shl_lin_1-897) | `fe_elem_c3d4` | 897 |
| [c3d4_shg](#routine-c3d4_shg-957) | `fe_elem_c3d4` | 957 |
| [c3d4_shg_1](#routine-c3d4_shg_1-1066) | `fe_elem_c3d4` | 1066 |
| [c3d4_surface_shl_1](#routine-c3d4_surface_shl_1-1200) | `fe_elem_c3d4` | 1200 |
| [c3d4_bmat](#routine-c3d4_bmat-1288) | `fe_elem_c3d4` | 1288 |
| [c3d4_bmat_1](#routine-c3d4_bmat_1-1417) | `fe_elem_c3d4` | 1417 |
| [c3d4_bmat_mat](#routine-c3d4_bmat_mat-1451) | `fe_elem_c3d4` | 1451 |
| [c3d4_bmat_NL](#routine-c3d4_bmat_nl-1516) | `fe_elem_c3d4` | 1516 |
| [c3d4_prebuild](#routine-c3d4_prebuild-1549) | `fe_elem_c3d4` | 1549 |
| [c3d4_build](#routine-c3d4_build-1729) | `fe_elem_c3d4` | 1729 |
| [c3d4_elstif](#routine-c3d4_elstif-1885) | `fe_elem_c3d4` | 1885 |
| [c3d4_elstif_NL](#routine-c3d4_elstif_nl-1962) | `fe_elem_c3d4` | 1962 |
| [c3d4_forcevector](#routine-c3d4_forcevector-2123) | `fe_elem_c3d4` | 2123 |
| [c3d4_results](#routine-c3d4_results-2192) | `fe_elem_c3d4` | 2192 |
| [c3d4_allocate](#routine-c3d4_allocate-2509) | `fe_elem_c3d4` | 2509 |
| [c3d4_deformation_gradient](#routine-c3d4_deformation_gradient-2707) | `fe_elem_c3d4` | 2707 |
| [c3d4_strain_calc](#routine-c3d4_strain_calc-2834) | `fe_elem_c3d4` | 2834 |
| [c3d4_strain_NL_calc](#routine-c3d4_strain_nl_calc-2938) | `fe_elem_c3d4` | 2938 |
| [c3d4_logarithmic_strain_calc](#routine-c3d4_logarithmic_strain_calc-3138) | `fe_elem_c3d4` | 3138 |
| [c3d4_stress_calc](#routine-c3d4_stress_calc-3278) | `fe_elem_c3d4` | 3278 |
| [c3d4_pk2_to_cauchy](#routine-c3d4_pk2_to_cauchy-3431) | `fe_elem_c3d4` | 3431 |
| [c3d4_failure](#routine-c3d4_failure-3480) | `fe_elem_c3d4` | 3480 |
| [c3d4_failure_cfv](#routine-c3d4_failure_cfv-3768) | `fe_elem_c3d4` | 3768 |
| [c3d4_failure_calc](#routine-c3d4_failure_calc-3907) | `fe_elem_c3d4` | 3907 |
| [c3d4_CFV_damage](#routine-c3d4_cfv_damage-4099) | `fe_elem_c3d4` | 4099 |
| [c3d4_update](#routine-c3d4_update-4154) | `fe_elem_c3d4` | 4154 |
| [c3d4_initialize_mcs](#routine-c3d4_initialize_mcs-4224) | `fe_elem_c3d4` | 4224 |
| [c3d4_update_mcs](#routine-c3d4_update_mcs-4311) | `fe_elem_c3d4` | 4311 |
| [c3d4_standardize_orientations](#routine-c3d4_standardize_orientations-4347) | `fe_elem_c3d4` | 4347 |
| [determinant4x4Matrix](#routine-determinant4x4matrix-4405) | `fe_elem_c3d4` | 4405 |
| [c3d4_point_in_element](#routine-c3d4_point_in_element-4455) | `fe_elem_c3d4` | 4455 |
| [determinant3x3Matrix](#routine-determinant3x3matrix-4647) | `fe_elem_c3d4` | 4647 |
| [areaTriangle](#routine-areatriangle-4672) | `fe_elem_c3d4` | 4672 |
| [c3d4_on_face_of_element](#routine-c3d4_on_face_of_element-4689) | `fe_elem_c3d4` | 4689 |
| [c3d4_face_reverse_locate](#routine-c3d4_face_reverse_locate-4832) | `fe_elem_c3d4` | 4832 |

<a id="routine-c3d4_size-108"></a>
## `c3d4_size`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:108` through line 117. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_size(nsize)
```

**Purpose (source comment):** Return the sizes of various arrays for a general element of this type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d4_getip-124"></a>
## `c3d4_getip`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:124` through line 141. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_getip(elem, loci)
```

**Purpose (source comment):** Get the integration point spatial locations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `loci` | `real(8), dimension(nsd, nint) :: loci` | `not declared` | `(nsd, nint)` | required / not marked OPTIONAL | (spatial) locations of integration points |

<a id="routine-c3d4_all_segments-148"></a>
## `c3d4_all_segments`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:148` through line 191. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_all_segments(elem, seg, dim1, dim2, numseg, numnodes)
```

**Purpose (source comment):** Surface segmentation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `seg` | `integer, dimension(dim1, dim2) :: seg` | `not declared` | `(dim1, dim2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim1` | `integer :: dim1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim2` | `integer :: dim2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numseg` | `integer :: numseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numnodes` | `integer :: numnodes` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`, `sort2`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_segment-199"></a>
## `c3d4_segment`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:199` through line 223. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_segment(elem, iseg, jnode, node_out)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iseg` | `integer :: iseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_all_facets-230"></a>
## `c3d4_all_facets`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:230` through line 307. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_all_facets(elem, facets, dim1, dim2, numfacets, numnodes)
```

**Purpose (source comment):** Get all the facets for a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `facets` | `integer, dimension(dim1, dim2) :: facets` | `not declared` | `(dim1, dim2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim1` | `integer :: dim1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim2` | `integer :: dim2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numfacets` | `integer :: numfacets` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numnodes` | `integer :: numnodes` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `c3d4_facet`, `pause`, `sort2`, `sort4`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_facet-316"></a>
## `c3d4_facet`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:316` through line 340. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_facet(elem, ifacet, jnode, node_out)
```

**Purpose (source comment):** Get the global node index from a particular node on a particular facet

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_surface-348"></a>
## `c3d4_surface`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:348` through line 547. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_surface(elem, ref_int, nint_surf, nnd_surf, nsd_surf, ifacet, inodes, locx, shpi, jaci, norm, moisture)
```

**Purpose (source comment):** Get surface information for a particular facet on the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `ref_int` | `integer :: ref_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration refinement level |
| `nint_surf` | `integer :: nint_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points per facet |
| `nnd_surf` | `integer :: nnd_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of nodes per facet |
| `nsd_surf` | `integer :: nsd_surf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of spatial dimensions |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the facet |
| `inodes` | `integer, dimension(nnd_surf) :: inodes` | `not declared` | `(nnd_surf)` | required / not marked OPTIONAL | the order of the node list |
| `locx` | `real(8), dimension(nint_surf, nsd_surf) :: locx` | `not declared` | `(nint_surf, nsd_surf)` | required / not marked OPTIONAL | the location of each surface integration point (in global coordinates) |
| `shpi` | `real(8), dimension(nint_surf, nnd_surf) :: shpi` | `not declared` | `(nint_surf, nnd_surf)` | required / not marked OPTIONAL | the value of each shape function at each integration point (int #, node) |
| `jaci` | `real(8), dimension(nint_surf) :: jaci` | `not declared` | `(nint_surf)` | required / not marked OPTIONAL | the value of the jacobian at each integration point |
| `norm` | `real(8), dimension(nsd_surf) :: norm` | `not declared` | `(nsd_surf)` | required / not marked OPTIONAL | the normal to the element face |
| `moisture` | `real(8), dimension(nint_surf) :: moisture` | `not declared` | `(nint_surf)` | required / not marked OPTIONAL | moisture values at the surface integration points |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d4_surface_shl_1`, `fe_norm3`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-paraplus-554"></a>
## `paraplus`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:554` through line 562. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function paraplus(i, ref)
```

**Purpose (curated from implementation):** Map integer subdivision position i to the parent coordinate 2*i/ref-1. This is an arithmetic helper for layered-element interpolation, not a material law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Subdivision position; i=0 maps to -1 and i=ref maps to +1. (curated from implementation at the stated source location) |
| `ref` | `integer :: ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonzero reference subdivision count used as the divisor. (curated from implementation at the stated source location) |

Return: `paraplus`. Declaration: `real(8) :: paraplus`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d4_reverse_locate-570"></a>
## `c3d4_reverse_locate`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:570` through line 713. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_reverse_locate(elem, coord, xip, shp, tol, iter, shp_lin)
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
| `shp_lin` | `real(8), dimension(4) :: shp_lin` | `not declared` | `(4)` | required / not marked OPTIONAL | value of the linear shape functions (four vertices) /bmv/ |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d4_shl_1`, `c3d4_shl_lin_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_shl-725"></a>
## `c3d4_shl`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:725` through line 734. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shl(gwt, shp, shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gwt` | `real(8), dimension(nint) :: gwt` | `not declared` | `(nint)` | required / not marked OPTIONAL | gauss weights |
| `shp` | `real(8), dimension(nen, nint) :: shp` | `not declared` | `(nen, nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl` | `real(8), dimension(nsd, nen, nint) :: shl` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

Direct `CALL` targets: `c3d4_shl_lin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_shl_lin-748"></a>
## `c3d4_shl_lin`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:748` through line 799. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shl_lin(gwt, shp_lin, shl_lin)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the linear shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gwt` | `real(8), dimension(nint) :: gwt` | `not declared` | `(nint)` | required / not marked OPTIONAL | gauss weights |
| `shp_lin` | `real(8), dimension(nen, nint) :: shp_lin` | `not declared` | `(nen, nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl_lin` | `real(8), dimension(nsd, nen, nint) :: shl_lin` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-c3d4_shl_inv-813"></a>
## `c3d4_shl_inv`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:813` through line 840. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shl_inv(shp)
```

**Purpose (source comment):** Calculate the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shp` | `real(8), dimension(nver, nint) :: shp` | `not declared` | `(nver, nint)` | required / not marked OPTIONAL | values of each shape function at integration point |

<a id="routine-c3d4_shl_1-849"></a>
## `c3d4_shl_1`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:849` through line 895. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shl_1(xi_1, shp, shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape functions at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd, nen) :: shl` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d4_shl_lin_1-897"></a>
## `c3d4_shl_lin_1`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:897` through line 947. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shl_lin_1(xi_1, shp_lin, shl_lin)
```

**Purpose (curated from implementation):** Evaluate the four corner-linear tetrahedral shape values and the coded natural-coordinate derivative table at one point; snap near-zero shape values to zero.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Three dimensionless natural coordinates xi,eta,zeta. (curated from implementation at the stated source location) |
| `shp_lin` | `real(8), dimension(nint) :: shp_lin` | `not declared` | `(nint)` | required / not marked OPTIONAL | Output four shape values (1-xi-eta-zeta,xi,eta,zeta). (curated from implementation at the stated source location) |
| `shl_lin` | `real(8), dimension(nsd, nint) :: shl_lin` | `not declared` | `(nsd, nint)` | required / not marked OPTIONAL | Output 3-by-4 coded natural derivatives, indexed coordinate then corner. (curated from implementation at the stated source location) |

<a id="routine-c3d4_shg-957"></a>
## `c3d4_shg`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:957` through line 1056. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shg(elem, shl, shg, jac, okay)
```

**Purpose (source comment):** Calculates global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd, nen, nint) :: shl` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd, nen, nint) :: shg` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8), dimension(nint) :: jac` | `not declared` | `(nint)` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

Direct `USE` dependencies: `file_io_m`.

<a id="routine-c3d4_shg_1-1066"></a>
## `c3d4_shg_1`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1066` through line 1143. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_shg_1(elem, shl, shg, jac, okay)
```

**Purpose (source comment):** Calculate global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd, nen) :: shl` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd, nen) :: shg` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8) :: jac` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-c3d4_surface_shl_1-1200"></a>
## `c3d4_surface_shl_1`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1200` through line 1279. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_surface_shl_1(ifacet, xi_1, shp, shl)
```

**Purpose (source comment):** subroutine c3d4_surface_shl_1(xi_1,shp,shl) ! this is a stripped down version of subroutine c3d4_surface_shl which ! calculates the value of the shape function and the local derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd, nen) :: shl` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_bmat-1288"></a>
## `c3d4_bmat`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1288` through line 1408. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_bmat(elem, shg, bmat, iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shg` | `real(8), dimension(nsd, nen, nint) :: shg` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8), dimension(nstr, nsd*nen) :: bmat` | `not declared` | `(nstr, nsd*nen)` | required / not marked OPTIONAL | the b-matrix |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d4_bmat_1-1417"></a>
## `c3d4_bmat_1`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1417` through line 1441. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_bmat_1(shg, bmat)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8), dimension(nsd, nen) :: shg` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8), dimension(nstr, nsd*nen) :: bmat` | `not declared` | `(nstr, nsd*nen)` | required / not marked OPTIONAL | the b-matrix |

<a id="routine-c3d4_bmat_mat-1451"></a>
## `c3d4_bmat_mat`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1451` through line 1506. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_bmat_mat(shg, bmat_mat, F, iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8), dimension(nsd, nen, nint) :: shg` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat_mat` | `real(8), dimension(nstr, nsd*nen) :: bmat_mat` | `not declared` | `(nstr, nsd*nen)` | required / not marked OPTIONAL | the b-matrix for TL formulation |
| `F` | `real(8), dimension(nsd, nsd) :: F` | `not declared` | `(nsd, nsd)` | required / not marked OPTIONAL | deformation gradient |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d4_bmat_nl-1516"></a>
## `c3d4_bmat_NL`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1516` through line 1541. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_bmat_NL(shl, bmat_NL, iint)
```

**Purpose (source comment):** Calculate the nonlinear strain-displacement (b_NL-matrix) at a

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shl` | `real(8), dimension(nsd, nen, nint), intent(in) :: shl` | `in` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions with respect to local coordinates |
| `bmat_NL` | `real(8), dimension(9, nsd*nen), intent(out) :: bmat_NL` | `out` | `(9, nsd*nen)` | required / not marked OPTIONAL | the nonlinear b_NL-matrix |
| `iint` | `integer, intent(in) :: iint` | `in` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d4_prebuild-1549"></a>
## `c3d4_prebuild`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1549` through line 1722. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_prebuild(elem)
```

**Purpose (source comment):** Create and store the jacobian, shape functions local and global derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d4_bmat`, `c3d4_bmat_NL`, `c3d4_shg`, `c3d4_shl`, `c3d4_shl_1`, `c3d4_shl_inv`, `c3d4_shl_lin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_build-1729"></a>
## `c3d4_build`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1729` through line 1878. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_build(elem, constit_id, deltaT)
```

**Purpose (source comment):** Build a group of c3d4 elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temperature change |

Direct `USE` dependencies: `fe_types`, `fe_utilities`, `file_io_m`.

Direct `CALL` targets: `c3d4_elstif`, `c3d4_elstif_NL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_elstif-1885"></a>
## `c3d4_elstif`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1885` through line 1955. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_elstif(cmat0, bmat, gjh, eps0, elstif, id, isZero)
```

**Purpose (source comment):** Generate the element stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cmat0` | `real(8), dimension(nstr, nstr, nint) :: cmat0` | `not declared` | `(nstr, nstr, nint)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `bmat` | `real(8), dimension(nstr, nee, nint) :: bmat` | `not declared` | `(nstr, nee, nint)` | required / not marked OPTIONAL | the strain-displacement matrix |
| `gjh` | `real(8), dimension(nint) :: gjh` | `not declared` | `(nint)` | required / not marked OPTIONAL | the "weight" assigned to each integration point |
| `eps0` | `real(8), dimension(nstr, nint) :: eps0` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | initial strains at every integration point |
| `elstif` | `real(8), dimension(nee, nee) :: elstif` | `not declared` | `(nee, nee)` | required / not marked OPTIONAL | the (temporary) element stiffness matrix |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isZero` | `logical :: isZero` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d4_elstif_nl-1962"></a>
## `c3d4_elstif_NL`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:1962` through line 2114. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_elstif_NL(cmat0, bmat, bmat_mat, bmat_NL, gjh, sig_int, elstif, elstif_NL, force, id)
```

**Purpose (source comment):** Generate the element tangent stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cmat0` | `real(8), dimension(nstr, nstr, nint), intent(in) :: cmat0` | `in` | `(nstr, nstr, nint)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `bmat` | `real(8), dimension(nstr, nee, nint), intent(in) :: bmat` | `in` | `(nstr, nee, nint)` | required / not marked OPTIONAL | the strain-displacement matrix |
| `bmat_mat` | `real(8), dimension(nstr, nee, nint), intent(in) :: bmat_mat` | `in` | `(nstr, nee, nint)` | required / not marked OPTIONAL | the strain-displacement matrix multiplied by deformation gradient |
| `bmat_NL` | `real(8), dimension(9, nee, nint), intent(in) :: bmat_NL` | `in` | `(9, nee, nint)` | required / not marked OPTIONAL | the nonlinear strain-displacement matrix |
| `gjh` | `real(8), dimension(nint), intent(in) :: gjh` | `in` | `(nint)` | required / not marked OPTIONAL | the "weight" assigned to each integration point |
| `sig_int` | `real(8), dimension(nstr, nint), intent(in) :: sig_int` | `in` | `(nstr, nint)` | required / not marked OPTIONAL | stress at each integration point |
| `elstif` | `real(8), dimension(nee, nee), intent(out) :: elstif` | `out` | `(nee, nee)` | required / not marked OPTIONAL | the (temporary) element stiffness matrix |
| `elstif_NL` | `real(8), dimension(nee), intent(out) :: elstif_NL` | `out` | `(nee)` | required / not marked OPTIONAL | the nonlinear internal force K(u) |
| `force` | `real(8), dimension(nee), intent(out) :: force` | `out` | `(nee)` | required / not marked OPTIONAL | the force |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `material_m`.

<a id="routine-c3d4_forcevector-2123"></a>
## `c3d4_forcevector`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:2123` through line 2184. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_forcevector(elem)
```

**Purpose (source comment):** Generate the element FORCE VECTOR Similar to elem%elstiff_NL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_types`.

<a id="routine-c3d4_results-2192"></a>
## `c3d4_results`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:2192` through line 2501. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_results(boundary_id, elem, constit_id, temp, disps, ksyst, eps_int, sig_int)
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
| `eps_int` | `real(8), dimension(nstr, nint) :: eps_int` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | strain tensor at a particular integration point |
| `sig_int` | `real(8), dimension(nstr, nint) :: sig_int` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | stress tensor at a particular integration point |

Direct `USE` dependencies: `boundary_m`, `fe_types`.

Direct `CALL` targets: `c3d4_deformation_gradient`, `c3d4_forcevector`, `c3d4_logarithmic_strain_calc`, `c3d4_strain_calc`, `c3d4_strain_NL_calc`, `c3d4_stress_calc`, `c3d4_update_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_allocate-2509"></a>
## `c3d4_allocate`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:2509` through line 2700. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_allocate(elem)
```

**Purpose (source comment):** Allocate memory for a c3d4 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |

<a id="routine-c3d4_deformation_gradient-2707"></a>
## `c3d4_deformation_gradient`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:2707` through line 2826. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_deformation_gradient(elem, disps, def_grad_center)
```

**Purpose (source comment):** Calculate the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `def_grad_center` | `real(8), intent(inout) :: def_grad_center(nsd, nsd)` | `inout` | `(nsd, nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d4_shg_1`, `c3d4_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_strain_calc-2834"></a>
## `c3d4_strain_calc`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:2834` through line 2930. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_strain_calc(elem, disps, strain, strain_tot)
```

**Purpose (source comment):** Calculate strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr, nint)` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_strain_nl_calc-2938"></a>
## `c3d4_strain_NL_calc`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:2938` through line 3131. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_strain_NL_calc(elem, disps, strain, strain_tot)
```

**Purpose (source comment):** Calculate the global Green-Lagrange strains for the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr, nint)` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `c3d4_bmat_mat`, `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_logarithmic_strain_calc-3138"></a>
## `c3d4_logarithmic_strain_calc`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:3138` through line 3251. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_logarithmic_strain_calc(elem, eps_log_int)
```

**Purpose (source comment):** Calculate logarithmic strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eps_log_int` | `real(8), dimension(nstr, nint) :: eps_log_int` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `dsyevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_stress_calc-3278"></a>
## `c3d4_stress_calc`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:3278` through line 3424. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_stress_calc(elem_in, constit_id, temp, nrgden, ksyst, nonlinear)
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

<a id="routine-c3d4_pk2_to_cauchy-3431"></a>
## `c3d4_pk2_to_cauchy`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:3431` through line 3471. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function c3d4_pk2_to_cauchy(pk2, def) result(sig)
```

**Purpose (source comment):** Calculate Cauhy stresses from Piola Kirchhoff 2 stress

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pk2` | `real(8) :: pk2(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | pk2 stress in compacted form at integration point |
| `def` | `real(8) :: def(:, :)` | `not declared` | `(:, :)` | required / not marked OPTIONAL | deformation gradient at integration point |

Return: `sig`. Declaration: `real(8) :: sig(size(pk2))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `fe_utilities`.

<a id="routine-c3d4_failure-3480"></a>
## `c3d4_failure`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:3480` through line 3759. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_failure(boundary_id,elem,constit_id, failure_mode,temp,nsize,fill_count,max_fail,                                 all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,                                    volendel,cwv,output_code,at_center)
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
| `location` | `REAL(8) :: location(nsize, 3)` | `not declared` | `(nsize, 3)` | required / not marked OPTIONAL | the geometric location of the entry in the sorted list all_fail |
| `elist` | `integer :: elist(nsize, 2)` | `not declared` | `(nsize, 2)` | required / not marked OPTIONAL | the element (col 1) and the integration point (col 2) for the sorted list all_fail |
| `flev` | `integer :: flev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of failure levels |
| `fmod` | `integer :: fmod` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of failure modes |
| `vnew` | `real(8), dimension(flev + 1, fmod) :: vnew` | `not declared` | `(flev + 1, fmod)` | required / not marked OPTIONAL | new volume numbers |
| `vold` | `real(8), dimension(flev + 1, fmod) :: vold` | `not declared` | `(flev + 1, fmod)` | required / not marked OPTIONAL | old volume numbers |
| `vvll` | `real(8), dimension(flev, 20) :: vvll` | `not declared` | `(flev, 20)` | required / not marked OPTIONAL | same as vvl in module 3 |
| `maxfai` | `real(8), dimension(20) :: maxfai` | `not declared` | `(20)` | required / not marked OPTIONAL | current maximum values for the failure criteria |
| `volendel` | `real(8) :: volendel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | volume calculated for endel |
| `cwv` | `integer :: cwv` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the value of the 'cmv' option for the output id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to c3d4_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

<a id="routine-c3d4_failure_cfv-3768"></a>
## `c3d4_failure_cfv`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:3768` through line 3900. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_failure_cfv(boundary_id,elem,constit_id,temp,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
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
| `vnew` | `real(8), dimension(flev + 1, fmod) :: vnew` | `not declared` | `(flev + 1, fmod)` | required / not marked OPTIONAL | new volume numbers |
| `vold` | `real(8), dimension(flev + 1, fmod) :: vold` | `not declared` | `(flev + 1, fmod)` | required / not marked OPTIONAL | old volume numbers |
| `vvll` | `real(8), dimension(flev, 20) :: vvll` | `not declared` | `(flev, 20)` | required / not marked OPTIONAL | same as vvl in module 3 |
| `maxfai` | `real(8), dimension(20) :: maxfai` | `not declared` | `(20)` | required / not marked OPTIONAL | current maximum values for the failure criteria |
| `volendel` | `real(8) :: volendel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | volume calculated for endel |
| `cwv` | `integer :: cwv` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the value of the 'cmv' option for the output id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to c3d4_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `c3d4_failure_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_failure_calc-3907"></a>
## `c3d4_failure_calc`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:3907` through line 4092. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_failure_calc(boundary_id, elem, constit_id, fatigue,  Dtemp)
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

<a id="routine-c3d4_cfv_damage-4099"></a>
## `c3d4_CFV_damage`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4099` through line 4147. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_CFV_damage(elem, output_id, fe_CFV_out)
```

**Purpose (curated from implementation):** Apply CFV-threshold-controlled integration-point damage settings and update each fiber history by its maximum with current damage. Stop if the selected CFV output record is not CFV-enabled.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working element whose dmg and fiber_histi arrays are changed. (curated from implementation at the stated source location) |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output-record index supplying damage and fiber settings. (curated from implementation at the stated source location) |
| `fe_CFV_out` | `integer :: fe_CFV_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | CFV output-record index supplying critical-volume thresholds; not a Boolean. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `material_m`, `output_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_update-4154"></a>
## `c3d4_update`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4154` through line 4217. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_update(boundary_id, elem)
```

**Purpose (source comment):** Stores current damage variable (elem%dmg) into the fiber history

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `boundary_m`.

<a id="routine-c3d4_initialize_mcs-4224"></a>
## `c3d4_initialize_mcs`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4224` through line 4304. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_initialize_mcs(elem)
```

**Purpose (source comment):** Initializes the elements MCSi and MCSu arrays

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `CALL` targets: `c3d4_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_update_mcs-4311"></a>
## `c3d4_update_mcs`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4311` through line 4336. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_update_mcs(elem, def_grad_center)
```

**Purpose (source comment):** Update the dynamic MCS using the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `def_grad_center` | `real(8), optional :: def_grad_center(:, :)` | `not declared` | `(:, :)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `decompose_deformation_gradient`, `deform_mcs_using_F`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d4_standardize_orientations-4347"></a>
## `c3d4_standardize_orientations`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4347` through line 4402. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_standardize_orientations(elem, constit_id)
```

**Purpose (source comment):** standardize the elements orientations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive id |

Direct `USE` dependencies: `fe_utilities`, `trans_utils`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-determinant4x4matrix-4405"></a>
## `determinant4x4Matrix`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4405` through line 4452. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function determinant4x4Matrix(A)
```

**Purpose (curated from implementation):** Evaluate the explicit scalar determinant expansion of a 4-by-4 matrix stored as 16 entries.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `A` | `real(8), dimension(16) :: A` | `not declared` | `(16)` | required / not marked OPTIONAL | Real array of 16 matrix entries in the sequential layout used by the tetrahedral coordinate tests. (curated from implementation at the stated source location) |

Return: `determinant4x4Matrix`. Declaration: `real(8) :: determinant4x4Matrix`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d4_point_in_element-4455"></a>
## `c3d4_point_in_element`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4455` through line 4644. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function c3d4_point_in_element(elem, point, tolerance)
```

**Purpose (curated from implementation):** Classify a spatial point using determinants formed from the four corner vertices: -1 outside, 0 interior, 1-4 face cases, 5-10 edge cases, and 11-14 corner cases. Quadratic midside geometry is not included in this corner test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Tetrahedral element supplying the first four corner coordinates. (curated from implementation at the stated source location) |
| `point` | `real(8), dimension(3) :: point` | `not declared` | `(3)` | required / not marked OPTIONAL | Three-component spatial coordinate in model length units. (curated from implementation at the stated source location) |
| `tolerance` | `real(8) :: tolerance` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Absolute threshold for determinant magnitudes in this test; determinant scale follows coordinate cubed, rather than a dimensionless parametric tolerance. (curated from implementation at the stated source location) |

Return: `c3d4_point_in_element`. Declaration: `integer :: c3d4_point_in_element`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-determinant3x3matrix-4647"></a>
## `determinant3x3Matrix`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4647` through line 4669. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function determinant3x3Matrix(a1, a2, a3)
```

**Purpose (curated from implementation):** Return the scalar triple-product determinant of the three supplied 3-vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a1` | `real(8), dimension(3) :: a1` | `not declared` | `(3)` | required / not marked OPTIONAL | Real three-component matrix vector; together a1,a2,a3 define the determinant. (curated from implementation at the stated source location) |
| `a2` | `real(8), dimension(3) :: a2` | `not declared` | `(3)` | required / not marked OPTIONAL | Real three-component matrix vector; together a1,a2,a3 define the determinant. (curated from implementation at the stated source location) |
| `a3` | `real(8), dimension(3) :: a3` | `not declared` | `(3)` | required / not marked OPTIONAL | Real three-component matrix vector; together a1,a2,a3 define the determinant. (curated from implementation at the stated source location) |

Return: `determinant3x3Matrix`. Declaration: `real(8) :: determinant3x3Matrix`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-areatriangle-4672"></a>
## `areaTriangle`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4672` through line 4686. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function areaTriangle(v1, v2)
```

**Purpose (curated from implementation):** Evaluate the coded half-cross-product area expression from two edge vectors. The local formula sums squared cross components 1,2,1 instead of 1,2,3, so it is not a generally correct triangle area for arbitrary vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v1` | `real(8), dimension(3) :: v1` | `not declared` | `(3)` | required / not marked OPTIONAL | First length-valued triangle edge vector. (curated from implementation at the stated source location) |
| `v2` | `real(8), dimension(3) :: v2` | `not declared` | `(3)` | required / not marked OPTIONAL | Second length-valued triangle edge vector. (curated from implementation at the stated source location) |

Return: `areaTriangle`. Declaration: `real(8) :: areaTriangle`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d4_on_face_of_element-4689"></a>
## `c3d4_on_face_of_element`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4689` through line 4823. Scope: `fe_elem_c3d4`. Kind: function.

```fortran
function c3d4_on_face_of_element(elem, point, tolerance)
```

**Purpose (curated from implementation):** Identify whether a point lies on one of the four corner-defined tetrahedral faces using determinant coplanarity and triangle-area checks; return face code 1-4 or zero. Accuracy inherits the local areaTriangle formula concern.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element supplying its four corner coordinates. (curated from implementation at the stated source location) |
| `point` | `real(8), dimension(3) :: point` | `not declared` | `(3)` | required / not marked OPTIONAL | Three-component spatial point. (curated from implementation at the stated source location) |
| `tolerance` | `real(8) :: tolerance` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Threshold applied to determinant/area comparisons in this implementation; inspect dimensional scaling before reuse. (curated from implementation at the stated source location) |

Return: `c3d4_on_face_of_element`. Declaration: `integer :: c3d4_on_face_of_element`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d4_face_reverse_locate-4832"></a>
## `c3d4_face_reverse_locate`

Source: `source/libbsam/mod_fe_elem_c3d4.f90:4832` through line 5013. Scope: `fe_elem_c3d4`. Kind: subroutine.

```fortran
subroutine c3d4_face_reverse_locate(elem, coord, xip, shp, tol, iter, ifacet)
```

**Purpose (source comment):** Determine the Xi, Eta, and Zeta parameters for a point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `coord` | `real(8), dimension(nsd) :: coord` | `not declared` | `(nsd)` | required / not marked OPTIONAL | coordinates of point of interest |
| `xip` | `real(8), dimension(nsd) :: xip` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | value of the shape functions |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tolerance |
| `iter` | `integer :: iter` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of iterations to achieve convergence |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d4_surface_shl_1`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
