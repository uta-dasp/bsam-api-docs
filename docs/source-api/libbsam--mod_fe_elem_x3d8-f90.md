# `source/libbsam/mod_fe_elem_x3d8.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `3203735a93653cd2f4c2f68cdf18052c54c9afb4237f2199213fee634e4c3e30`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [x3d8_allocate](#routine-x3d8_allocate-88) | `fe_elem_x3d8` | 88 |
| [x3d8_size](#routine-x3d8_size-217) | `fe_elem_x3d8` | 217 |
| [x3d8_getip](#routine-x3d8_getip-235) | `fe_elem_x3d8` | 235 |
| [x3d8_facet](#routine-x3d8_facet-263) | `fe_elem_x3d8` | 263 |
| [x3d8_surface](#routine-x3d8_surface-296) | `fe_elem_x3d8` | 296 |
| [paraplus](#routine-paraplus-605) | `fe_elem_x3d8` | 605 |
| [x3d8_reverse_locate](#routine-x3d8_reverse_locate-625) | `fe_elem_x3d8` | 625 |
| [x3d8_shl](#routine-x3d8_shl-750) | `fe_elem_x3d8` | 750 |
| [x3d8_shl_inv](#routine-x3d8_shl_inv-793) | `fe_elem_x3d8` | 793 |
| [x3d8_shl_1](#routine-x3d8_shl_1-831) | `fe_elem_x3d8` | 831 |
| [x3d8_shg](#routine-x3d8_shg-864) | `fe_elem_x3d8` | 864 |
| [x3d8_shg_1](#routine-x3d8_shg_1-961) | `fe_elem_x3d8` | 961 |
| [x3d8_bmat](#routine-x3d8_bmat-1051) | `fe_elem_x3d8` | 1051 |
| [x3d8_bmat_1](#routine-x3d8_bmat_1-1088) | `fe_elem_x3d8` | 1088 |
| [x3d8_prebuild](#routine-x3d8_prebuild-1122) | `fe_elem_x3d8` | 1122 |
| [x3d8_build](#routine-x3d8_build-1270) | `fe_elem_x3d8` | 1270 |
| [x3d8_elstif](#routine-x3d8_elstif-1424) | `fe_elem_x3d8` | 1424 |
| [x3d8_results](#routine-x3d8_results-1474) | `fe_elem_x3d8` | 1474 |
| [x3d8_strain_calc](#routine-x3d8_strain_calc-1584) | `fe_elem_x3d8` | 1584 |
| [x3d8_forcevector](#routine-x3d8_forcevector-1680) | `fe_elem_x3d8` | 1680 |
| [x3d8_stress_calc](#routine-x3d8_stress_calc-1717) | `fe_elem_x3d8` | 1717 |
| [x3d8_failure](#routine-x3d8_failure-1820) | `fe_elem_x3d8` | 1820 |
| [x3d8_failure_calc](#routine-x3d8_failure_calc-2092) | `fe_elem_x3d8` | 2092 |
| [x3d8_CFV_damage](#routine-x3d8_cfv_damage-2176) | `fe_elem_x3d8` | 2176 |
| [x3d8_size_integration_arrays](#routine-x3d8_size_integration_arrays-2235) | `fe_elem_x3d8` | 2235 |
| [x3d8_set_integration_point](#routine-x3d8_set_integration_point-2359) | `fe_elem_x3d8` | 2359 |
| [x3d8_update](#routine-x3d8_update-2384) | `fe_elem_x3d8` | 2384 |
| [x3d8_initialize_mcs](#routine-x3d8_initialize_mcs-2403) | `fe_elem_x3d8` | 2403 |
| [x3d8_standardize_orientations](#routine-x3d8_standardize_orientations-2487) | `fe_elem_x3d8` | 2487 |

<a id="routine-x3d8_allocate-88"></a>
## `x3d8_allocate`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:88` through line 208. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_allocate(elem)
```

**Purpose (source comment):** Allocate memory for a x3d8 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element),pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to allocate |

Direct `CALL` targets: `x3d8_size_integration_arrays`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_size-217"></a>
## `x3d8_size`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:217` through line 226. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_size(nsize)
```

**Purpose (source comment):** Returns the sizes of various arrays for a general element of this type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-x3d8_getip-235"></a>
## `x3d8_getip`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:235` through line 252. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_getip(elem,nint,loci)
```

**Purpose (source comment):** Gets the integration point spatial locations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `loci` | `real(8), dimension(nsd,nint) :: loci` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | (spatial) locations of integration points |

<a id="routine-x3d8_facet-263"></a>
## `x3d8_facet`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:263` through line 287. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_facet(elem,ifacet,jnode,node_out)
```

**Purpose (source comment):** Get the global node index from a particular node on a particular facet

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element),pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_surface-296"></a>
## `x3d8_surface`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:296` through line 596. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_surface(elem,ref_int,nint_surf,nnd_surf,nsd_surf,ifacet,inodes,locx,shpi,jaci,norm)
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

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `fe_norm3`, `pause`, `x3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-paraplus-605"></a>
## `paraplus`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:605` through line 615. Scope: `fe_elem_x3d8`. Kind: function.

```fortran
function paraplus(i,ref)
```

**Purpose (curated from implementation):** Map integer subdivision position i to the parent coordinate 2*i/ref-1. This is an arithmetic helper for layered-element interpolation, not a material law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Subdivision position; i=0 maps to -1 and i=ref maps to +1. (curated from implementation at the stated source location) |
| `ref` | `integer :: ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonzero reference subdivision count used as the divisor. (curated from implementation at the stated source location) |

Return: `paraplus`. Declaration: `real(8) :: paraplus`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-x3d8_reverse_locate-625"></a>
## `x3d8_reverse_locate`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:625` through line 738. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_reverse_locate(elem,coord,xip,shp,tol)
```

**Purpose (source comment):** Determine Xi, Eta, and Zeta parameters for an element from

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `coord` | `real(8), dimension(nsd) :: coord` | `not declared` | `(nsd)` | required / not marked OPTIONAL | coordinates of point of interest |
| `xip` | `real(8), dimension(nsd) :: xip` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | value of the shape functions |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | tolerance |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `x3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_shl-750"></a>
## `x3d8_shl`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:750` through line 776. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_shl(nint,isoa,isop,shp,shl)
```

**Purpose (source comment):** Calculates local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |
| `isoa` | `real(8), dimension(nsd,nen) :: isoa` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | parameteric locations of nodes |
| `isop` | `real(8), dimension(nsd,nint) :: isop` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | parametric locations of elements |
| `shp` | `real(8), dimension(nen,nint) :: shp` | `not declared` | `(nen,nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl` | `real(8), dimension(nsd,nen,nint) :: shl` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-x3d8_shl_inv-793"></a>
## `x3d8_shl_inv`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:793` through line 818. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_shl_inv(nint,shp_inv)
```

**Purpose (source comment):** Calculate the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp_inv` | `real(8), dimension(nint,nen) :: shp_inv` | `not declared` | `(nint,nen)` | required / not marked OPTIONAL | values of each shape function at integration point |

<a id="routine-x3d8_shl_1-831"></a>
## `x3d8_shl_1`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:831` through line 851. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_shl_1(xi_1,isoa,shp,shl)
```

**Purpose (source comment):** Calculate local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isoa` | `real(8), dimension(nsd,nen) :: isoa` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | parameteric locations of nodes |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-x3d8_shg-864"></a>
## `x3d8_shg`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:864` through line 949. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_shg(elem,nint,shl,shg,jac,okay)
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

<a id="routine-x3d8_shg_1-961"></a>
## `x3d8_shg_1`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:961` through line 1040. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_shg_1(elem,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculates global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8) :: jac` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-x3d8_bmat-1051"></a>
## `x3d8_bmat`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1051` through line 1077. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_bmat(shg,bmat,iint)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen,*) :: shg` | `not declared` | `(nsd,nen,*)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-x3d8_bmat_1-1088"></a>
## `x3d8_bmat_1`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1088` through line 1112. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_bmat_1(shg,bmat)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |

<a id="routine-x3d8_prebuild-1122"></a>
## `x3d8_prebuild`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1122` through line 1261. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_prebuild(elem)
```

**Purpose (source comment):** Create and store the jacobian, shape functions local and global derivatives

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `x3d8_bmat`, `x3d8_shg`, `x3d8_shl`, `x3d8_shl_1`, `x3d8_shl_inv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_build-1270"></a>
## `x3d8_build`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1270` through line 1415. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_build(elem,constit_id)
```

**Purpose (source comment):** Build a group of x3d8 elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer, intent(in) :: constit_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`, `x3d8_elstif`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_elstif-1424"></a>
## `x3d8_elstif`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1424` through line 1464. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_elstif(cmat,nint,bmat,gjh,eps0,elstif,force)
```

**Purpose (source comment):** Generate the element stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cmat` | `real(8), dimension(nstr,nstr,nint) :: cmat` | `not declared` | `(nstr,nstr,nint)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `nint` | `integer, intent(in) :: nint` | `in` | `scalar / see type` | required / not marked OPTIONAL | the number of integration points |
| `bmat` | `real(8), dimension(nstr,nee,nint) :: bmat` | `not declared` | `(nstr,nee,nint)` | required / not marked OPTIONAL | the strain-displacement matrix |
| `gjh` | `real(8), dimension(nint) :: gjh` | `not declared` | `(nint)` | required / not marked OPTIONAL | the "weight" assigned to each integration point |
| `eps0` | `real(8), dimension(nstr,nint) :: eps0` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | initial strains at every integration point |
| `elstif` | `real(8), dimension(nee,nee) :: elstif` | `not declared` | `(nee,nee)` | required / not marked OPTIONAL | the (temporary) element stiffness matrix |
| `force` | `real(8), dimension(nee) :: force` | `not declared` | `(nee)` | required / not marked OPTIONAL | the force |

<a id="routine-x3d8_results-1474"></a>
## `x3d8_results`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1474` through line 1574. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_results(elem,constit_id,temp,disps,ksyst)
```

**Purpose (source comment):** Get the stress and strain results for all the elements in a group of elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer, intent(in) :: constit_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the temperature |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | coordinate system |

Direct `CALL` targets: `x3d8_forcevector`, `x3d8_strain_calc`, `x3d8_stress_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_strain_calc-1584"></a>
## `x3d8_strain_calc`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1584` through line 1671. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_strain_calc(elem, nint, disps, strain, strain_tot)
```

**Purpose (source comment):** Calculate strains

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the number of integration points |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `strain` | `real(8) :: strain(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the strains (in global system) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |

Direct `CALL` targets: `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_forcevector-1680"></a>
## `x3d8_forcevector`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1680` through line 1703. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine  x3d8_forcevector(elem)
```

**Purpose (source comment):** Generate the element FORCE VECTOR Similar to elem%elstiff_NL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

<a id="routine-x3d8_stress_calc-1717"></a>
## `x3d8_stress_calc`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1717` through line 1809. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_stress_calc(elem,nint,gj,orient,constit_id,temp,strain,stress,stress_tot,nrgden,ksyst)
```

**Purpose (source comment):** Calculate stresses

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the number of integration points |
| `gj` | `real(8) :: gj(nint)` | `not declared` | `(nint)` | required / not marked OPTIONAL | the integration point weight = gauss weight * jac |
| `orient` | `real(8) :: orient(nsd,nsd)` | `not declared` | `(nsd,nsd)` | required / not marked OPTIONAL | the orientation matrix |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `strain` | `real(8) :: strain(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the strains (in global coordinates) at each integration point |
| `stress` | `real(8) :: stress(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the stesses (in global coordinates) at each integration point |
| `stress_tot` | `real(8) :: stress_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the stress over the element |
| `nrgden` | `real(8) :: nrgden(nint)` | `not declared` | `(nint)` | required / not marked OPTIONAL | the energy density |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | coordinate system |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `con_damage`, `con_initial`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_failure-1820"></a>
## `x3d8_failure`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:1820` through line 2083. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_failure(elem,nint,constit_id,disps,failure_mode,temp,nsize,fill_count,max_fail,all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code,at_center)
```

**Purpose (source comment):** Check for failure based on various criteria

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the number of integration points |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `failure_mode` | `integer :: failure_mode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | This subroutine is not modyfied since its not meant for crack insertion or  |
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

Direct `CALL` targets: `x3d8_failure_calc`, `x3d8_strain_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_failure_calc-2092"></a>
## `x3d8_failure_calc`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2092` through line 2167. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_failure_calc(elem,constit_id,output_code,temp)
```

**Purpose (source comment):** Calculate failure criteria at integration points

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |

Direct `USE` dependencies: `material_m`.

Direct `CALL` targets: `CON_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_cfv_damage-2176"></a>
## `x3d8_CFV_damage`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2176` through line 2224. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_CFV_damage(elem, output_id, fe_CFV_out)
```

**Purpose (curated from implementation):** Apply CFV-controlled continuum-damage updates at this element type's integration points. Require a CFV output object, form the threshold from Qc_c0*CFV_max, update damage when the failure criterion exceeds it, and retain fiber damage history. Uses shared material/output state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working finite element whose damage/history fields are changed. (curated from implementation at the stated source location) |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output configuration supplying damage and fiber-degradation values. (curated from implementation at the stated source location) |
| `fe_CFV_out` | `integer :: fe_CFV_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output object with positive cwv, supplying CFV thresholds and load-control state. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `material_m`, `output_m`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_size_integration_arrays-2235"></a>
## `x3d8_size_integration_arrays`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2235` through line 2349. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_size_integration_arrays(elem,number_gp)
```

**Purpose (source comment):** Allocates the sizes of the arrays for the integration scheme

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `number_gp` | `integer :: number_gp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-x3d8_set_integration_point-2359"></a>
## `x3d8_set_integration_point`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2359` through line 2375. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_set_integration_point(elem,ipt,p1,p2,p3,gwt)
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

<a id="routine-x3d8_update-2384"></a>
## `x3d8_update`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2384` through line 2396. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_update(elem)
```

**Purpose (source comment):** Store current damage variable (elem%dmg) into the fiber history

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

<a id="routine-x3d8_initialize_mcs-2403"></a>
## `x3d8_initialize_mcs`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2403` through line 2476. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_initialize_mcs(elem)
```

**Purpose (source comment):** Initializes the elements MCSi and MCSu arrays

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `x3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-x3d8_standardize_orientations-2487"></a>
## `x3d8_standardize_orientations`

Source: `source/libbsam/mod_fe_elem_x3d8.f90:2487` through line 2541. Scope: `fe_elem_x3d8`. Kind: subroutine.

```fortran
subroutine x3d8_standardize_orientations(elem, constit_id)
```

**Purpose (source comment):** standardize the elements orientations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive id |

Direct `USE` dependencies: `fe_utilities`, `trans_utils`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
