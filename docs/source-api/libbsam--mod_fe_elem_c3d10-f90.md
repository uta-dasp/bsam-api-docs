# `source/libbsam/mod_fe_elem_c3d10.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `160d57e7c2f77a24686399af4083c4dccde8333842a3f8892dbbf5dc1df280d3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 3558 | `type is (fe_element)` |
| 3613 | `type is (fe_etwin)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [c3d10_size](#routine-c3d10_size-108) | `fe_elem_c3d10` | 108 |
| [c3d10_getip](#routine-c3d10_getip-124) | `fe_elem_c3d10` | 124 |
| [c3d10_all_segments](#routine-c3d10_all_segments-148) | `fe_elem_c3d10` | 148 |
| [c3d10_segment](#routine-c3d10_segment-199) | `fe_elem_c3d10` | 199 |
| [c3d10_all_facets](#routine-c3d10_all_facets-230) | `fe_elem_c3d10` | 230 |
| [c3d10_facet](#routine-c3d10_facet-316) | `fe_elem_c3d10` | 316 |
| [c3d10_surface](#routine-c3d10_surface-348) | `fe_elem_c3d10` | 348 |
| [paraplus](#routine-paraplus-555) | `fe_elem_c3d10` | 555 |
| [c3d10_reverse_locate](#routine-c3d10_reverse_locate-573) | `fe_elem_c3d10` | 573 |
| [c3d10_shl](#routine-c3d10_shl-730) | `fe_elem_c3d10` | 730 |
| [c3d10_shl_lin](#routine-c3d10_shl_lin-825) | `fe_elem_c3d10` | 825 |
| [c3d10_shl_inv](#routine-c3d10_shl_inv-891) | `fe_elem_c3d10` | 891 |
| [c3d10_shl_1](#routine-c3d10_shl_1-926) | `fe_elem_c3d10` | 926 |
| [c3d10_shl_lin_1](#routine-c3d10_shl_lin_1-1005) | `fe_elem_c3d10` | 1005 |
| [c3d10_shg](#routine-c3d10_shg-1063) | `fe_elem_c3d10` | 1063 |
| [c3d10_shg_1](#routine-c3d10_shg_1-1174) | `fe_elem_c3d10` | 1174 |
| [c3d10_surface_shl_1](#routine-c3d10_surface_shl_1-1310) | `fe_elem_c3d10` | 1310 |
| [c3d10_bmat](#routine-c3d10_bmat-1433) | `fe_elem_c3d10` | 1433 |
| [c3d10_bmat_1](#routine-c3d10_bmat_1-1564) | `fe_elem_c3d10` | 1564 |
| [c3d10_bmat_mat](#routine-c3d10_bmat_mat-1598) | `fe_elem_c3d10` | 1598 |
| [c3d10_bmat_NL](#routine-c3d10_bmat_nl-1663) | `fe_elem_c3d10` | 1663 |
| [c3d10_prebuild](#routine-c3d10_prebuild-1696) | `fe_elem_c3d10` | 1696 |
| [c3d10_build](#routine-c3d10_build-1876) | `fe_elem_c3d10` | 1876 |
| [c3d10_elstif](#routine-c3d10_elstif-2029) | `fe_elem_c3d10` | 2029 |
| [c3d10_elstif_NL](#routine-c3d10_elstif_nl-2106) | `fe_elem_c3d10` | 2106 |
| [c3d10_forcevector](#routine-c3d10_forcevector-2267) | `fe_elem_c3d10` | 2267 |
| [c3d10_results](#routine-c3d10_results-2336) | `fe_elem_c3d10` | 2336 |
| [c3d10_allocate](#routine-c3d10_allocate-2779) | `fe_elem_c3d10` | 2779 |
| [c3d10_deformation_gradient](#routine-c3d10_deformation_gradient-2980) | `fe_elem_c3d10` | 2980 |
| [c3d10_strain_calc](#routine-c3d10_strain_calc-3107) | `fe_elem_c3d10` | 3107 |
| [c3d10_strain_NL_calc](#routine-c3d10_strain_nl_calc-3211) | `fe_elem_c3d10` | 3211 |
| [c3d10_logarithmic_strain_calc](#routine-c3d10_logarithmic_strain_calc-3397) | `fe_elem_c3d10` | 3397 |
| [c3d10_stress_calc](#routine-c3d10_stress_calc-3537) | `fe_elem_c3d10` | 3537 |
| [c3d10_pk2_to_cauchy](#routine-c3d10_pk2_to_cauchy-3689) | `fe_elem_c3d10` | 3689 |
| [c3d10_failure](#routine-c3d10_failure-3738) | `fe_elem_c3d10` | 3738 |
| [c3d10_failure_cfv](#routine-c3d10_failure_cfv-4046) | `fe_elem_c3d10` | 4046 |
| [c3d10_failure_calc](#routine-c3d10_failure_calc-4185) | `fe_elem_c3d10` | 4185 |
| [c3d10_CFV_damage](#routine-c3d10_cfv_damage-4379) | `fe_elem_c3d10` | 4379 |
| [c3d10_update](#routine-c3d10_update-4434) | `fe_elem_c3d10` | 4434 |
| [c3d10_initialize_mcs](#routine-c3d10_initialize_mcs-4505) | `fe_elem_c3d10` | 4505 |
| [c3d10_update_mcs](#routine-c3d10_update_mcs-4592) | `fe_elem_c3d10` | 4592 |
| [c3d10_standardize_orientations](#routine-c3d10_standardize_orientations-4627) | `fe_elem_c3d10` | 4627 |
| [determinant4x4Matrix](#routine-determinant4x4matrix-4684) | `fe_elem_c3d10` | 4684 |
| [c3d10_point_in_element](#routine-c3d10_point_in_element-4733) | `fe_elem_c3d10` | 4733 |
| [determinant3x3Matrix](#routine-determinant3x3matrix-4924) | `fe_elem_c3d10` | 4924 |
| [areaTriangle](#routine-areatriangle-4948) | `fe_elem_c3d10` | 4948 |
| [c3d10_on_face_of_element](#routine-c3d10_on_face_of_element-4964) | `fe_elem_c3d10` | 4964 |
| [c3d10_face_reverse_locate](#routine-c3d10_face_reverse_locate-5102) | `fe_elem_c3d10` | 5102 |

<a id="routine-c3d10_size-108"></a>
## `c3d10_size`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:108` through line 117. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_size(nsize)
```

**Purpose (source comment):** Return the sizes of various arrays for a general element of this type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d10_getip-124"></a>
## `c3d10_getip`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:124` through line 141. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_getip(elem, loci)
```

**Purpose (source comment):** Get the integration point spatial locations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `loci` | `real(8), dimension(nsd, nint) :: loci` | `not declared` | `(nsd, nint)` | required / not marked OPTIONAL | (spatial) locations of integration points |

<a id="routine-c3d10_all_segments-148"></a>
## `c3d10_all_segments`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:148` through line 191. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_all_segments(elem, seg, dim1, dim2, numseg, numnodes)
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

<a id="routine-c3d10_segment-199"></a>
## `c3d10_segment`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:199` through line 223. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_segment(elem, iseg, jnode, node_out)
```

**Purpose (source comment):** Get the global node index (node_out) from particular node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iseg` | `integer :: iseg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_all_facets-230"></a>
## `c3d10_all_facets`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:230` through line 307. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_all_facets(elem, facets, dim1, dim2, numfacets, numnodes)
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

Direct `CALL` targets: `c3d10_facet`, `pause`, `sort2`, `sort4`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_facet-316"></a>
## `c3d10_facet`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:316` through line 340. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_facet(elem, ifacet, jnode, node_out)
```

**Purpose (source comment):** Get the global node index from a particular node on a particular facet

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_surface-348"></a>
## `c3d10_surface`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:348` through line 549. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_surface(elem, ref_int, nint_surf, nnd_surf, nsd_surf, ifacet, inodes, locx, shpi, jaci, norm, moisture)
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

Direct `CALL` targets: `c3d10_surface_shl_1`, `fe_norm3`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-paraplus-555"></a>
## `paraplus`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:555` through line 565. Scope: `fe_elem_c3d10`. Kind: function.

```fortran
function paraplus(i, ref)
```

**Purpose (curated from implementation):** Map integer subdivision position i to the parent coordinate 2*i/ref-1. This is an arithmetic helper for layered-element interpolation, not a material law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Subdivision position; i=0 maps to -1 and i=ref maps to +1. (curated from implementation at the stated source location) |
| `ref` | `integer :: ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonzero reference subdivision count used as the divisor. (curated from implementation at the stated source location) |

Return: `paraplus`. Declaration: `real(8) :: paraplus`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d10_reverse_locate-573"></a>
## `c3d10_reverse_locate`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:573` through line 718. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_reverse_locate(elem, coord, xip, shp, tol, iter, shp_lin)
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

Direct `CALL` targets: `c3d10_shl_1`, `c3d10_shl_lin_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_shl-730"></a>
## `c3d10_shl`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:730` through line 811. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shl(gwt, shp, shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gwt` | `real(8), dimension(nint) :: gwt` | `not declared` | `(nint)` | required / not marked OPTIONAL | gauss weights |
| `shp` | `real(8), dimension(nen, nint) :: shp` | `not declared` | `(nen, nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl` | `real(8), dimension(nsd, nen, nint) :: shl` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-c3d10_shl_lin-825"></a>
## `c3d10_shl_lin`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:825` through line 877. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shl_lin(gwt, shp_lin, shl_lin)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the linear shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gwt` | `real(8), dimension(nint) :: gwt` | `not declared` | `(nint)` | required / not marked OPTIONAL | gauss weights |
| `shp_lin` | `real(8), dimension(4, nint) :: shp_lin` | `not declared` | `(4, nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl_lin` | `real(8), dimension(nsd, 4, nint) :: shl_lin` | `not declared` | `(nsd, 4, nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-c3d10_shl_inv-891"></a>
## `c3d10_shl_inv`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:891` through line 917. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shl_inv(shp)
```

**Purpose (source comment):** Calculate the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shp` | `real(8), dimension(nver, nint) :: shp` | `not declared` | `(nver, nint)` | required / not marked OPTIONAL | values of each shape function at integration point |

<a id="routine-c3d10_shl_1-926"></a>
## `c3d10_shl_1`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:926` through line 1003. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shl_1(xi_1, shp, shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape functions at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd, nen) :: shl` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-c3d10_shl_lin_1-1005"></a>
## `c3d10_shl_lin_1`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1005` through line 1053. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shl_lin_1(xi_1, shp_lin, shl_lin)
```

**Purpose (curated from implementation):** Evaluate the four corner-linear tetrahedral shape values and the coded natural-coordinate derivative table at one point; snap near-zero shape values to zero. The derivative assignments for xi/eta/zeta corner functions are negative in this local body, unlike c3d4; do not assume the table is mathematically corrected.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Three dimensionless natural coordinates xi,eta,zeta. (curated from implementation at the stated source location) |
| `shp_lin` | `real(8), dimension(4) :: shp_lin` | `not declared` | `(4)` | required / not marked OPTIONAL | Output four shape values (1-xi-eta-zeta,xi,eta,zeta). (curated from implementation at the stated source location) |
| `shl_lin` | `real(8), dimension(nsd, 4) :: shl_lin` | `not declared` | `(nsd, 4)` | required / not marked OPTIONAL | Output 3-by-4 coded natural derivatives, indexed coordinate then corner. (curated from implementation at the stated source location) |

<a id="routine-c3d10_shg-1063"></a>
## `c3d10_shg`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1063` through line 1164. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shg(elem, shl, shg, jac, okay)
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

<a id="routine-c3d10_shg_1-1174"></a>
## `c3d10_shg_1`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1174` through line 1253. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_shg_1(elem, shl, shg, jac, okay)
```

**Purpose (source comment):** Calculate global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd, nen) :: shl` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd, nen) :: shg` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8) :: jac` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-c3d10_surface_shl_1-1310"></a>
## `c3d10_surface_shl_1`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1310` through line 1424. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_surface_shl_1(ifacet, xi_1, shp, shl)
```

**Purpose (source comment):** subroutine c3d10_surface_shl_1(xi_1,shp,shl) ! this is a stripped down version of subroutine c3d10_surface_shl which ! calculates the value of the shape function and the local derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd, nen) :: shl` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_bmat-1433"></a>
## `c3d10_bmat`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1433` through line 1555. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_bmat(elem,                           shg, bmat, iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shg` | `real(8), dimension(nsd, nen, nint) :: shg` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8), dimension(nstr, nsd*nen) :: bmat` | `not declared` | `(nstr, nsd*nen)` | required / not marked OPTIONAL | the b-matrix |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d10_bmat_1-1564"></a>
## `c3d10_bmat_1`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1564` through line 1588. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_bmat_1(shg, bmat)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8), dimension(nsd, nen) :: shg` | `not declared` | `(nsd, nen)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8), dimension(nstr, nsd*nen) :: bmat` | `not declared` | `(nstr, nsd*nen)` | required / not marked OPTIONAL | the b-matrix |

<a id="routine-c3d10_bmat_mat-1598"></a>
## `c3d10_bmat_mat`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1598` through line 1653. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_bmat_mat(shg, bmat_mat, F, iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8), dimension(nsd, nen, nint) :: shg` | `not declared` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat_mat` | `real(8), dimension(nstr, nsd*nen) :: bmat_mat` | `not declared` | `(nstr, nsd*nen)` | required / not marked OPTIONAL | the b-matrix for TL formulation |
| `F` | `real(8), dimension(nsd, nsd) :: F` | `not declared` | `(nsd, nsd)` | required / not marked OPTIONAL | deformation gradient |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d10_bmat_nl-1663"></a>
## `c3d10_bmat_NL`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1663` through line 1688. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_bmat_NL(shl, bmat_NL, iint)
```

**Purpose (source comment):** Calculate the nonlinear strain-displacement (b_NL-matrix) at a

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shl` | `real(8), dimension(nsd, nen, nint), intent(in) :: shl` | `in` | `(nsd, nen, nint)` | required / not marked OPTIONAL | derivatives of the shape functions with respect to local coordinates |
| `bmat_NL` | `real(8), dimension(9, nsd*nen), intent(out) :: bmat_NL` | `out` | `(9, nsd*nen)` | required / not marked OPTIONAL | the nonlinear b_NL-matrix |
| `iint` | `integer, intent(in) :: iint` | `in` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-c3d10_prebuild-1696"></a>
## `c3d10_prebuild`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1696` through line 1869. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_prebuild(elem)
```

**Purpose (source comment):** Create and store the jacobian, shape functions local and global derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d10_bmat`, `c3d10_bmat_NL`, `c3d10_shg`, `c3d10_shl`, `c3d10_shl_1`, `c3d10_shl_inv`, `c3d10_shl_lin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_build-1876"></a>
## `c3d10_build`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:1876` through line 2022. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_build(elem, constit_id, deltaT)
```

**Purpose (source comment):** Build a group of c3d10 elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Temperature change |

Direct `USE` dependencies: `fe_types`, `fe_utilities`, `file_io_m`.

Direct `CALL` targets: `c3d10_elstif`, `c3d10_elstif_NL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_elstif-2029"></a>
## `c3d10_elstif`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:2029` through line 2099. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_elstif(cmat0, bmat, gjh, eps0, elstif, id, isZero)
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

<a id="routine-c3d10_elstif_nl-2106"></a>
## `c3d10_elstif_NL`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:2106` through line 2258. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_elstif_NL(cmat0, bmat, bmat_mat, bmat_NL, gjh, sig_int, elstif, elstif_NL, force, id)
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

<a id="routine-c3d10_forcevector-2267"></a>
## `c3d10_forcevector`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:2267` through line 2328. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_forcevector(elem)
```

**Purpose (source comment):** Generate the element FORCE VECTOR Similar to elem%elstiff_NL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_types`.

<a id="routine-c3d10_results-2336"></a>
## `c3d10_results`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:2336` through line 2771. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_results(boundary_id, elem, constit_id, temp, disps, ksyst, eps_int, sig_int)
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

Direct `CALL` targets: `c3d10_deformation_gradient`, `c3d10_forcevector`, `c3d10_logarithmic_strain_calc`, `c3d10_strain_calc`, `c3d10_strain_NL_calc`, `c3d10_stress_calc`, `c3d10_update_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_allocate-2779"></a>
## `c3d10_allocate`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:2779` through line 2973. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_allocate(elem)
```

**Purpose (source comment):** Allocate memory for a c3d10 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |

<a id="routine-c3d10_deformation_gradient-2980"></a>
## `c3d10_deformation_gradient`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:2980` through line 3099. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_deformation_gradient(elem, disps, def_grad_center)
```

**Purpose (source comment):** Calculate the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `def_grad_center` | `real(8), intent(inout) :: def_grad_center(nsd, nsd)` | `inout` | `(nsd, nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `c3d10_shg_1`, `c3d10_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_strain_calc-3107"></a>
## `c3d10_strain_calc`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:3107` through line 3203. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_strain_calc(elem, disps, strain, strain_tot)
```

**Purpose (source comment):** Calculate strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr, nint)` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_strain_nl_calc-3211"></a>
## `c3d10_strain_NL_calc`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:3211` through line 3390. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_strain_NL_calc(elem, disps, strain, strain_tot)
```

**Purpose (source comment):** Calculate the global Green-Lagrange strains for the element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr, nint)` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `c3d10_bmat_mat`, `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_logarithmic_strain_calc-3397"></a>
## `c3d10_logarithmic_strain_calc`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:3397` through line 3510. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_logarithmic_strain_calc(elem, eps_log_int)
```

**Purpose (source comment):** Calculate logarithmic strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eps_log_int` | `real(8), dimension(nstr, nint) :: eps_log_int` | `not declared` | `(nstr, nint)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `dsyevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_stress_calc-3537"></a>
## `c3d10_stress_calc`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:3537` through line 3682. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_stress_calc(elem_in, constit_id, temp, nrgden, ksyst, nonlinear)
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

<a id="routine-c3d10_pk2_to_cauchy-3689"></a>
## `c3d10_pk2_to_cauchy`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:3689` through line 3729. Scope: `fe_elem_c3d10`. Kind: function.

```fortran
function c3d10_pk2_to_cauchy(pk2, def) result(sig)
```

**Purpose (source comment):** Calculate Cauhy stresses from Piola Kirchhoff 2 stress

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pk2` | `real(8) :: pk2(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | pk2 stress in compacted form at integration point |
| `def` | `real(8) :: def(:, :)` | `not declared` | `(:, :)` | required / not marked OPTIONAL | deformation gradient at integration point |

Return: `sig`. Declaration: `real(8) :: sig(size(pk2))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `fe_utilities`.

<a id="routine-c3d10_failure-3738"></a>
## `c3d10_failure`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:3738` through line 4037. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_failure(boundary_id,elem,constit_id,failure_mode,temp,nsize,fill_count,max_fail,all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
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
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to c3d10_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

<a id="routine-c3d10_failure_cfv-4046"></a>
## `c3d10_failure_cfv`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4046` through line 4178. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_failure_cfv(boundary_id,elem,constit_id,temp,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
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
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this call to c3d10_failure is used to evaluate the  CFV |
| `at_center` | `logical :: at_center` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating whether the failure occurs at the center or at the integration points |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `c3d10_failure_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_failure_calc-4185"></a>
## `c3d10_failure_calc`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4185` through line 4372. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_failure_calc(boundary_id, elem, constit_id, fatigue,  Dtemp)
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

<a id="routine-c3d10_cfv_damage-4379"></a>
## `c3d10_CFV_damage`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4379` through line 4427. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_CFV_damage(elem, output_id, fe_CFV_out)
```

**Purpose (curated from implementation):** Apply CFV-threshold-controlled integration-point damage settings and update each fiber history by its maximum with current damage. Stop if the selected CFV output record is not CFV-enabled.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working element whose dmg and fiber_histi arrays are changed. (curated from implementation at the stated source location) |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output-record index supplying damage and fiber settings. (curated from implementation at the stated source location) |
| `fe_CFV_out` | `integer :: fe_CFV_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | CFV output-record index supplying critical-volume thresholds; not a Boolean. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `material_m`, `output_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_update-4434"></a>
## `c3d10_update`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4434` through line 4498. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_update(boundary_id, elem)
```

**Purpose (source comment):** Stores current damage variable (elem%dmg) into the fiber history

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `boundary_m`.

<a id="routine-c3d10_initialize_mcs-4505"></a>
## `c3d10_initialize_mcs`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4505` through line 4585. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_initialize_mcs(elem)
```

**Purpose (source comment):** Initializes the elements MCSi and MCSu arrays

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `CALL` targets: `c3d10_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_update_mcs-4592"></a>
## `c3d10_update_mcs`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4592` through line 4616. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_update_mcs(elem, def_grad_center)
```

**Purpose (source comment):** Update the dynamic MCS using the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `def_grad_center` | `real(8), optional :: def_grad_center(:, :)` | `not declared` | `(:, :)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `decompose_deformation_gradient`, `deform_mcs_using_F`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-c3d10_standardize_orientations-4627"></a>
## `c3d10_standardize_orientations`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4627` through line 4682. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_standardize_orientations(elem, constit_id)
```

**Purpose (source comment):** standardize the elements orientations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive id |

Direct `USE` dependencies: `fe_utilities`, `trans_utils`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-determinant4x4matrix-4684"></a>
## `determinant4x4Matrix`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4684` through line 4731. Scope: `fe_elem_c3d10`. Kind: function.

```fortran
function determinant4x4Matrix(A)
```

**Purpose (curated from implementation):** Evaluate the explicit scalar determinant expansion of a 4-by-4 matrix stored as 16 entries.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `A` | `real(8), dimension(16) :: A` | `not declared` | `(16)` | required / not marked OPTIONAL | Real array of 16 matrix entries in the sequential layout used by the tetrahedral coordinate tests. (curated from implementation at the stated source location) |

Return: `determinant4x4Matrix`. Declaration: `real(8) :: determinant4x4Matrix`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d10_point_in_element-4733"></a>
## `c3d10_point_in_element`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4733` through line 4922. Scope: `fe_elem_c3d10`. Kind: function.

```fortran
function c3d10_point_in_element(elem, point, tolerance)
```

**Purpose (curated from implementation):** Classify a spatial point using determinants formed from the four corner vertices: -1 outside, 0 interior, 1-4 face cases, 5-10 edge cases, and 11-14 corner cases. Quadratic midside geometry is not included in this corner test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Tetrahedral element supplying the first four corner coordinates. (curated from implementation at the stated source location) |
| `point` | `real(8), dimension(3) :: point` | `not declared` | `(3)` | required / not marked OPTIONAL | Three-component spatial coordinate in model length units. (curated from implementation at the stated source location) |
| `tolerance` | `real(8) :: tolerance` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Absolute threshold for determinant magnitudes in this test; determinant scale follows coordinate cubed, rather than a dimensionless parametric tolerance. (curated from implementation at the stated source location) |

Return: `c3d10_point_in_element`. Declaration: `integer :: c3d10_point_in_element`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-determinant3x3matrix-4924"></a>
## `determinant3x3Matrix`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4924` through line 4946. Scope: `fe_elem_c3d10`. Kind: function.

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

<a id="routine-areatriangle-4948"></a>
## `areaTriangle`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4948` through line 4962. Scope: `fe_elem_c3d10`. Kind: function.

```fortran
function areaTriangle(v1, v2)
```

**Purpose (curated from implementation):** Evaluate the coded half-cross-product area expression from two edge vectors. The local formula sums squared cross components 1,2,1 instead of 1,2,3, so it is not a generally correct triangle area for arbitrary vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v1` | `real(8), dimension(3) :: v1` | `not declared` | `(3)` | required / not marked OPTIONAL | First length-valued triangle edge vector. (curated from implementation at the stated source location) |
| `v2` | `real(8), dimension(3) :: v2` | `not declared` | `(3)` | required / not marked OPTIONAL | Second length-valued triangle edge vector. (curated from implementation at the stated source location) |

Return: `areaTriangle`. Declaration: `real(8) :: areaTriangle`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d10_on_face_of_element-4964"></a>
## `c3d10_on_face_of_element`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:4964` through line 5093. Scope: `fe_elem_c3d10`. Kind: function.

```fortran
function c3d10_on_face_of_element(elem, point, tolerance)
```

**Purpose (curated from implementation):** Identify whether a point lies on one of the four corner-defined tetrahedral faces using determinant coplanarity and triangle-area checks; return face code 1-4 or zero. Accuracy inherits the local areaTriangle formula concern.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element supplying its four corner coordinates. (curated from implementation at the stated source location) |
| `point` | `real(8), dimension(3) :: point` | `not declared` | `(3)` | required / not marked OPTIONAL | Three-component spatial point. (curated from implementation at the stated source location) |
| `tolerance` | `real(8) :: tolerance` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Threshold applied to determinant/area comparisons in this implementation; inspect dimensional scaling before reuse. (curated from implementation at the stated source location) |

Return: `c3d10_on_face_of_element`. Declaration: `integer :: c3d10_on_face_of_element`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d10_face_reverse_locate-5102"></a>
## `c3d10_face_reverse_locate`

Source: `source/libbsam/mod_fe_elem_c3d10.f90:5102` through line 5285. Scope: `fe_elem_c3d10`. Kind: subroutine.

```fortran
subroutine c3d10_face_reverse_locate(elem, coord, xip, shp, tol, iter, ifacet)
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

Direct `CALL` targets: `c3d10_surface_shl_1`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
