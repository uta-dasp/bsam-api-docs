# `source/libbsam/mod_fe_elem_lc3d8.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `abc159e4cbe23e9509d0fc72c55f40dfbaa93cb0ad78357a33ebd22ac6dcfe44`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [lc3d8_size](#routine-lc3d8_size-70) | `fe_elem_lc3d8` | 70 |
| [lc3d8_getip](#routine-lc3d8_getip-88) | `fe_elem_lc3d8` | 88 |
| [lc3d8_shl](#routine-lc3d8_shl-118) | `fe_elem_lc3d8` | 118 |
| [lc3d8_shl_inv](#routine-lc3d8_shl_inv-160) | `fe_elem_lc3d8` | 160 |
| [lc3d8_shl_1](#routine-lc3d8_shl_1-192) | `fe_elem_lc3d8` | 192 |
| [lc3d8_shg](#routine-lc3d8_shg-225) | `fe_elem_lc3d8` | 225 |
| [lc3d8_shg_1](#routine-lc3d8_shg_1-322) | `fe_elem_lc3d8` | 322 |
| [lc3d8_bmat](#routine-lc3d8_bmat-412) | `fe_elem_lc3d8` | 412 |
| [Lc3d8_bmat_NL](#routine-lc3d8_bmat_nl-448) | `fe_elem_lc3d8` | 448 |
| [lc3d8_bmat_1](#routine-lc3d8_bmat_1-481) | `fe_elem_lc3d8` | 481 |
| [lc3d8_prebuild](#routine-lc3d8_prebuild-514) | `fe_elem_lc3d8` | 514 |
| [lc3d8_build](#routine-lc3d8_build-676) | `fe_elem_lc3d8` | 676 |
| [lc3d8_elstif](#routine-lc3d8_elstif-800) | `fe_elem_lc3d8` | 800 |
| [lc3d8_results](#routine-lc3d8_results-894) | `fe_elem_lc3d8` | 894 |
| [lc3d8_allocate](#routine-lc3d8_allocate-984) | `fe_elem_lc3d8` | 984 |
| [lc3d8_facet](#routine-lc3d8_facet-1073) | `fe_elem_lc3d8` | 1073 |
| [lc3d8_surface](#routine-lc3d8_surface-1105) | `fe_elem_lc3d8` | 1105 |
| [paraplus](#routine-paraplus-1415) | `fe_elem_lc3d8` | 1415 |
| [lc3d8_reverse_locate](#routine-lc3d8_reverse_locate-1435) | `fe_elem_lc3d8` | 1435 |
| [lc3d8_failure](#routine-lc3d8_failure-1558) | `fe_elem_lc3d8` | 1558 |
| [lc3d8_failure_calc](#routine-lc3d8_failure_calc-1729) | `fe_elem_lc3d8` | 1729 |
| [lc3d8_stress_calc](#routine-lc3d8_stress_calc-1821) | `fe_elem_lc3d8` | 1821 |
| [lc3d8_apply_section](#routine-lc3d8_apply_section-1980) | `fe_elem_lc3d8` | 1980 |
| [lc3d8_size_integration_arrays](#routine-lc3d8_size_integration_arrays-2036) | `fe_elem_lc3d8` | 2036 |
| [lc3d8_set_integration_point](#routine-lc3d8_set_integration_point-2151) | `fe_elem_lc3d8` | 2151 |
| [lc3d8_update](#routine-lc3d8_update-2176) | `fe_elem_lc3d8` | 2176 |
| [lc3d8_deformation_gradient](#routine-lc3d8_deformation_gradient-2196) | `fe_elem_lc3d8` | 2196 |
| [Lc3d8_bmat_mat](#routine-lc3d8_bmat_mat-2271) | `fe_elem_lc3d8` | 2271 |
| [Lc3d8_forcevector](#routine-lc3d8_forcevector-2334) | `fe_elem_lc3d8` | 2334 |
| [lc3d8_standardize_orientations](#routine-lc3d8_standardize_orientations-2381) | `fe_elem_lc3d8` | 2381 |

<a id="routine-lc3d8_size-70"></a>
## `lc3d8_size`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:70` through line 79. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_size(nsize)
```

**Purpose (source comment):** Return the sizes of various arrays for a general element of this type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nsize` | `integer :: nsize(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-lc3d8_getip-88"></a>
## `lc3d8_getip`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:88` through line 107. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_getip(elem,nint,loci)
```

**Purpose (source comment):** Gets the integration point spatial locations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `loci` | `real(8), dimension(nsd,nint) :: loci` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | (spatial) locations of integration points |

<a id="routine-lc3d8_shl-118"></a>
## `lc3d8_shl`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:118` through line 143. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_shl(nint,isoa,isop,shp,shl)
```

**Purpose (source comment):** Calculates local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |
| `isoa` | `real(8), dimension(nsd,nen) :: isoa` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | parameteric locations of nodes |
| `isop` | `real(8), dimension(nsd,nint) :: isop` | `not declared` | `(nsd,nint)` | required / not marked OPTIONAL | parametric locations of elements |
| `shp` | `real(8), dimension(nen,nint) :: shp` | `not declared` | `(nen,nint)` | required / not marked OPTIONAL | values of each shape function at integration point |
| `shl` | `real(8), dimension(nsd,nen,nint) :: shl` | `not declared` | `(nsd,nen,nint)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |

<a id="routine-lc3d8_shl_inv-160"></a>
## `lc3d8_shl_inv`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:160` through line 179. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_shl_inv(nint,shp_inv)
```

**Purpose (source comment):** Calculates the inverse shape functions that map values at

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shp_inv` | `real(8), dimension(nint,nen) :: shp_inv` | `not declared` | `(nint,nen)` | required / not marked OPTIONAL | values of each shape function at integration point |

<a id="routine-lc3d8_shl_1-192"></a>
## `lc3d8_shl_1`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:192` through line 212. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_shl_1(xi_1,isoa,shp,shl)
```

**Purpose (source comment):** Calculates local (wrt parameters) derivatives of the shape

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xi_1` | `real(8), dimension(nsd) :: xi_1` | `not declared` | `(nsd)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `isoa` | `real(8), dimension(nsd,nen) :: isoa` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | parameteric locations of nodes |
| `shp` | `real(8), dimension(nen) :: shp` | `not declared` | `(nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-lc3d8_shg-225"></a>
## `lc3d8_shg`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:225` through line 310. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_shg(elem,nint,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculates global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |
| `shl` | `real(8), dimension(nsd,nen,*) :: shl` | `not declared` | `(nsd,nen,*)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen,*) :: shg` | `not declared` | `(nsd,nen,*)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8), dimension(*) :: jac` | `not declared` | `(*)` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-lc3d8_shg_1-322"></a>
## `lc3d8_shg_1`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:322` through line 401. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_shg_1(elem,shl,shg,jac,okay)
```

**Purpose (source comment):** Calculates global (wrt coordinate system) derivatives of the

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element) :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element |
| `shl` | `real(8), dimension(nsd,nen) :: shl` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt xi, eta, zeta |
| `shg` | `real(8), dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions wrt x, y, z |
| `jac` | `real(8) :: jac` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | determinant of the jacobian |
| `okay` | `logical :: okay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | false if jacobian is zero or negative |

<a id="routine-lc3d8_bmat-412"></a>
## `lc3d8_bmat`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:412` through line 437. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_bmat(shg,bmat,iint)
```

**Purpose (source comment):** Calculates the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen,*) :: shg` | `not declared` | `(nsd,nen,*)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |
| `iint` | `integer :: iint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-lc3d8_bmat_nl-448"></a>
## `Lc3d8_bmat_NL`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:448` through line 471. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine Lc3d8_bmat_NL(shl,bmat_NL,iint)
```

**Purpose (source comment):** Calculate the nonlinear strain-displacement (b_NL-matrix) at a

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shl` | `real(8),dimension(nsd,nen,*),intent(in) :: shl` | `in` | `(nsd,nen,*)` | required / not marked OPTIONAL | derivatives of the shape functions with respect to local coordinates |
| `bmat_NL` | `real(8),dimension(9,nsd*nen),intent(out) :: bmat_NL` | `out` | `(9,nsd*nen)` | required / not marked OPTIONAL | the nonlinear b_NL-matrix |
| `iint` | `integer,intent(in) :: iint` | `in` | `scalar / see type` | required / not marked OPTIONAL | integration point to evaluate |

<a id="routine-lc3d8_bmat_1-481"></a>
## `lc3d8_bmat_1`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:481` through line 505. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_bmat_1(shg,bmat)
```

**Purpose (source comment):** Calculates the strain-displacement (b-matrix) at one point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `shg` | `real(8),dimension(nsd,nen) :: shg` | `not declared` | `(nsd,nen)` | required / not marked OPTIONAL | derivatives of the shape functions |
| `bmat` | `real(8),dimension(nstr,nsd*nen) :: bmat` | `not declared` | `(nstr,nsd*nen)` | required / not marked OPTIONAL | the b-matrix |

<a id="routine-lc3d8_prebuild-514"></a>
## `lc3d8_prebuild`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:514` through line 667. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_prebuild(elem)
```

**Purpose (source comment):** Prebuild a single lc3d8 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `Lc3d8_bmat_NL`, `lc3d8_shg`, `lc3d8_shl`, `lc3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_build-676"></a>
## `lc3d8_build`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:676` through line 790. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_build(elem,constit_id)
```

**Purpose (source comment):** Build a single lc3d8 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `lc3d8_elstif`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_elstif-800"></a>
## `lc3d8_elstif`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:800` through line 884. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_elstif(cmat,ip1,ip8,elem)
```

**Purpose (source comment):** Generate the element stiffness matrix for a single element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cmat` | `real(8), dimension(nstr,nstr) :: cmat` | `not declared` | `(nstr,nstr)` | required / not marked OPTIONAL | the "raw" constitutive matrix |
| `ip1` | `integer :: ip1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | bounds on the integration points |
| `ip8` | `integer :: ip8` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | bounds on the integration points |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

Direct `USE` dependencies: `material_m`.

<a id="routine-lc3d8_results-894"></a>
## `lc3d8_results`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:894` through line 973. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_results(elem,constit_id,temp,disps)
```

**Purpose (source comment):** Get the stress and strain results for all the elements in a group of elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the temperature |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |

Direct `CALL` targets: `Lc3d8_bmat_mat`, `Lc3d8_deformation_gradient`, `Lc3d8_forcevector`, `lc3d8_stress_calc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_allocate-984"></a>
## `lc3d8_allocate`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:984` through line 1062. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_allocate(elem)
```

**Purpose (source comment):** Allocate memory for a lc3d8 element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element),pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to allocate |

Direct `CALL` targets: `lc3d8_size_integration_arrays`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_facet-1073"></a>
## `lc3d8_facet`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1073` through line 1097. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_facet(elem,ifacet,jnode,node_out)
```

**Purpose (source comment):** Get the global node index from a particular node on a particular facet

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element),pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifacet` | `integer :: ifacet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jnode` | `integer :: jnode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_out` | `integer :: node_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_surface-1105"></a>
## `lc3d8_surface`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1105` through line 1406. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_surface(elem,ref_int,nint_surf,nnd_surf,nsd_surf,ifacet,inodes,locx,shpi,jaci,norm)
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

Direct `CALL` targets: `fe_norm3`, `lc3d8_shl_1`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-paraplus-1415"></a>
## `paraplus`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1415` through line 1425. Scope: `fe_elem_lc3d8`. Kind: function.

```fortran
function paraplus(i,ref)
```

**Purpose (curated from implementation):** Map integer subdivision position i to the parent coordinate 2*i/ref-1. This is an arithmetic helper for layered-element interpolation, not a material law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Subdivision position; i=0 maps to -1 and i=ref maps to +1. (curated from implementation at the stated source location) |
| `ref` | `integer :: ref` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Nonzero reference subdivision count used as the divisor. (curated from implementation at the stated source location) |

Return: `paraplus`. Declaration: `real(8) :: paraplus`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-lc3d8_reverse_locate-1435"></a>
## `lc3d8_reverse_locate`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1435` through line 1548. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_reverse_locate(elem,coord,xip,shp,tol)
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

Direct `CALL` targets: `lc3d8_shl_1`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_failure-1558"></a>
## `lc3d8_failure`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1558` through line 1720. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_failure(elem,nint,         nsize,fill_count,all_fail,location,elist,flev,fmod,vnew,vold,vvll,maxfai,volendel,cwv,output_code)
```

**Purpose (source comment):** Calculate the failure variables at the integration points and

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |
| `nsize` | `integer :: nsize` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | size of the arrays for calculating the failure locations |
| `fill_count` | `INTEGER :: fill_count` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the total number of filled positions in the sorted list all_fail |
| `all_fail` | `REAL(8) :: all_fail(nsize)` | `not declared` | `(nsize)` | required / not marked OPTIONAL | all values of the failure criteria (sorted from largest to smallest) |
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
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | an optional flag indicating that this call to c3d8_failure is used to evaluate the  CFV |

<a id="routine-lc3d8_failure_calc-1729"></a>
## `lc3d8_failure_calc`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1729` through line 1812. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_failure_calc(elem,constit_id,output_code,temp)
```

**Purpose (source comment):** Calculate the failure criteria at integration points

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fatigue=1 |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |

Direct `CALL` targets: `CON_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_stress_calc-1821"></a>
## `lc3d8_stress_calc`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1821` through line 1971. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_stress_calc(nint,elem,constit_id,disps,temp,strain,stress,strain_tot,stress_tot)
```

**Purpose (source comment):** Calculate the stresses and strains at the specified integration points

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nint` | `integer :: nint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of integration points |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `strain` | `real(8) :: strain(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the strains (in global coordinates) at each integration point |
| `stress` | `real(8) :: stress(nstr,nint)` | `not declared` | `(nstr,nint)` | required / not marked OPTIONAL | calculation of the stesses (in global coordinates) at each integration point |
| `strain_tot` | `real(8) :: strain_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the strain over the element |
| `stress_tot` | `real(8) :: stress_tot(nstr)` | `not declared` | `(nstr)` | required / not marked OPTIONAL | integral of the stress over the element |

Direct `CALL` targets: `con_initial`, `dgemv`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_apply_section-1980"></a>
## `lc3d8_apply_section`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:1980` through line 2025. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_apply_section(elem)
```

**Purpose (curated from implementation):** Allocate eight integration points per layered section layer and map 2x2x2 Gaussian locations into each layer's thickness fraction on parent z in [-1,1]. Assumes elem%section is associated and its thickness fractions define the layering.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), target :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Layered solid element receiving integration-array allocation and layer-mapped integration points. (curated from implementation at the stated source location) |

Direct `CALL` targets: `lc3d8_set_integration_point`, `lc3d8_size_integration_arrays`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-lc3d8_size_integration_arrays-2036"></a>
## `lc3d8_size_integration_arrays`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2036` through line 2141. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_size_integration_arrays(elem,number_gp)
```

**Purpose (source comment):** Allocate the sizes of the arrays for the integration scheme

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), target :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `number_gp` | `integer :: number_gp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-lc3d8_set_integration_point-2151"></a>
## `lc3d8_set_integration_point`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2151` through line 2167. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_set_integration_point(elem,ipt,p1,p2,p3,gwt)
```

**Purpose (source comment):** Set a single point in the integration scheme for an lc3d8

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), target :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element to use |
| `ipt` | `integer :: ipt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration point number |
| `p1` | `real(8) :: p1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `p2` | `real(8) :: p2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `p3` | `real(8) :: p3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | locations of the integration point |
| `gwt` | `real(8) :: gwt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | gauss weighting function |

<a id="routine-lc3d8_update-2176"></a>
## `lc3d8_update`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2176` through line 2188. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_update(elem)
```

**Purpose (curated from implementation):** Assign elem%dmg at each integration point to elem%fiber_histi. This copies current damage directly; this particular routine does not independently enforce a maximum history.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Working layered element whose fiber damage history is overwritten from current damage. (curated from implementation at the stated source location) |

<a id="routine-lc3d8_deformation_gradient-2196"></a>
## `lc3d8_deformation_gradient`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2196` through line 2260. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_deformation_gradient(elem,disps)
```

**Purpose (source comment):** Calculate the deformation gradient

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disps` | `real(8) :: disps(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | array containing the "displacements" |

<a id="routine-lc3d8_bmat_mat-2271"></a>
## `Lc3d8_bmat_mat`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2271` through line 2324. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine Lc3d8_bmat_mat(elem)
```

**Purpose (source comment):** Calculate the strain-displacement (b-matrix) at a particular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-lc3d8_forcevector-2334"></a>
## `Lc3d8_forcevector`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2334` through line 2368. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine  Lc3d8_forcevector(elem)
```

**Purpose (source comment):** Generate the element FORCE VECTOR Similar to elem%elstiff_NL

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |

<a id="routine-lc3d8_standardize_orientations-2381"></a>
## `lc3d8_standardize_orientations`

Source: `source/libbsam/mod_fe_elem_lc3d8.f90:2381` through line 2444. Scope: `fe_elem_lc3d8`. Kind: subroutine.

```fortran
subroutine lc3d8_standardize_orientations(elem, constit_id)
```

**Purpose (source comment):** standardize the elements orientations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working element |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the constitutive id |

Direct `USE` dependencies: `fe_utilities`, `trans_utils`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
