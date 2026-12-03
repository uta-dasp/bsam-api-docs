# `source/libbsam/mod_fe_module.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `e9b512c9fac6a1a150065a40611e406ce39c86611e24f1ec86f2092777d03072`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_build_element_results](#routine-fe_build_element_results-41) | `fe_module` | 41 |
| [fe_build_node_twin_results](#routine-fe_build_node_twin_results-77) | `fe_module` | 77 |
| [fe_build_nodal_results](#routine-fe_build_nodal_results-230) | `fe_module` | 230 |
| [fe_special_assemble](#routine-fe_special_assemble-516) | `fe_module` | 516 |
| [fe_nset_to_list](#routine-fe_nset_to_list-978) | `fe_module` | 978 |
| [fe_selection_to_doflist](#routine-fe_selection_to_doflist-1012) | `fe_module` | 1012 |
| [fe_selection_to_coordint](#routine-fe_selection_to_coordint-1182) | `fe_module` | 1182 |
| [fe_coordint_to_pf_sheff](#routine-fe_coordint_to_pf_sheff-1668) | `fe_module` | 1668 |
| [fe_vol_avg](#routine-fe_vol_avg-2197) | `fe_module` | 2197 |
| [fe_avg_traction](#routine-fe_avg_traction-2235) | `fe_module` | 2235 |
| [fe_elem_prox](#routine-fe_elem_prox-2391) | `fe_module` | 2391 |
| [fe_failure_cfv](#routine-fe_failure_cfv-2982) | `fe_module` | 2982 |
| [fe_crack_check](#routine-fe_crack_check-3143) | `fe_module` | 3143 |
| [fe_test_crack](#routine-fe_test_crack-3866) | `fe_module` | 3866 |
| [fe_pf_intpoints](#routine-fe_pf_intpoints-4036) | `fe_module` | 4036 |
| [fe_create_plane_exclusion](#routine-fe_create_plane_exclusion-4330) | `fe_module` | 4330 |
| [fe_update_elements](#routine-fe_update_elements-4382) | `fe_module` | 4382 |
| [fe_CFV_damage_elements](#routine-fe_cfv_damage_elements-4407) | `fe_module` | 4407 |
| [fe_point_to_box](#routine-fe_point_to_box-4432) | `fe_module` | 4432 |
| [fe_crack_area](#routine-fe_crack_area-4460) | `fe_module` | 4460 |
| [fe_sum_loads](#routine-fe_sum_loads-4515) | `fe_module` | 4515 |
| [fe_c3d8_reaction](#routine-fe_c3d8_reaction-4598) | `fe_module` | 4598 |
| [fe_initialize_elements_mcs](#routine-fe_initialize_elements_mcs-4676) | `fe_module` | 4676 |
| [fe_update_elements_mcs](#routine-fe_update_elements_mcs-4694) | `fe_module` | 4694 |
| [fe_standardize_elements_orientations](#routine-fe_standardize_elements_orientations-4716) | `fe_module` | 4716 |
| [fe_coordint_to_pf_vtms](#routine-fe_coordint_to_pf_vtms-4740) | `fe_module` | 4740 |
| [dot_fl](#routine-dot_fl-5203) | `fe_module` | 5203 |

<a id="routine-fe_build_element_results-41"></a>
## `fe_build_element_results`

Source: `source/libbsam/mod_fe_module.f90:41` through line 70. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_build_element_results(boundary_id, group, constit_id, temp, ksyst, Failure_calc)
```

**Purpose (curated from implementation):** Loop over a group's elements: with Failure_calc false evaluate stresses/strains; with it true evaluate element failure measures. The loop uses OpenMP and mutates element result fields.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary problem index forwarded to element calculations. (curated from implementation at the stated source location) |
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Group supplying its elements and DOF-indexed displacements. (curated from implementation at the stated source location) |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Constitutive-definition index used across the group's elements. (curated from implementation at the stated source location) |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Thermal parameter passed to constitutive/result evaluation. (curated from implementation at the stated source location) |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Coordinate-system/result mode passed to the stress/strain branch. (curated from implementation at the stated source location) |
| `Failure_calc` | `logical :: Failure_calc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | False selects fe_element_results; true selects fe_element_failure_calc. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `fe_element_library`.

Direct `CALL` targets: `fe_element_failure_calc`, `fe_element_results`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_build_node_twin_results-77"></a>
## `fe_build_node_twin_results`

Source: `source/libbsam/mod_fe_module.f90:77` through line 223. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_build_node_twin_results(group)
```

**Purpose (source comment):** Build results for the enriched mesh (node twins + nodes) from

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be built |

Direct `USE` dependencies: `fe_element_library`.

<a id="routine-fe_build_nodal_results-230"></a>
## `fe_build_nodal_results`

Source: `source/libbsam/mod_fe_module.f90:230` through line 505. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_build_nodal_results(group, ksyst)
```

**Purpose (source comment):** Build nodal results from elemant results. It is an output function and called once in ibn_outputs

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be built |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | coordinate system |

Direct `USE` dependencies: `boundary_m`, `crack_m`, `fe_element_library`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_special_assemble-516"></a>
## `fe_special_assemble`

Source: `source/libbsam/mod_fe_module.f90:516` through line 969. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_special_assemble(group)
```

**Purpose (source comment):** Assemble the stiffness matrix using Dirichlet boundary conditions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | turning on the target attribute lets us point to the stiffness matrix of the group |

Direct `USE` dependencies: `file_io_m`, `IFPORT`, `material_m`, `solve_m`.

Direct `CALL` targets: `AllSparseMat`, `DeAllSparseMat`, `fe_symtrans`, `SORTQQ`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_nset_to_list-978"></a>
## `fe_nset_to_list`

Source: `source/libbsam/mod_fe_module.f90:978` through line 1003. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_nset_to_list(group, nset_label, n, sel_list)
```

**Purpose (source comment):** Create an integer list from a node set

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nset_label` | `character(len=20) :: nset_label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the node set label |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | size of the selection list array |
| `sel_list` | `integer, dimension(n) :: sel_list` | `not declared` | `(n)` | required / not marked OPTIONAL | the selection list array |

Direct `CALL` targets: `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_selection_to_doflist-1012"></a>
## `fe_selection_to_doflist`

Source: `source/libbsam/mod_fe_module.f90:1012` through line 1173. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_selection_to_doflist(group, sel_label, icomp, sel_list, nsel, values)
```

**Purpose (source comment):** Retrieves an array of dof from a given selection and selection type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `sel_label` | `integer :: sel_label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the selection label |
| `icomp` | `integer :: icomp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | component code (0, 1, 2, 3, 12, 13, 23, or 123) |
| `sel_list` | `integer, dimension(*) :: sel_list` | `not declared` | `(*)` | required / not marked OPTIONAL | the selection list array |
| `nsel` | `integer :: nsel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the number of selections made |
| `values` | `real(8), dimension(*) :: values` | `not declared` | `(*)` | required / not marked OPTIONAL | returned only if icomp = -1 from values on the %bcvalue array |

Direct `USE` dependencies: `_boundary`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_selection_to_coordint-1182"></a>
## `fe_selection_to_coordint`

Source: `source/libbsam/mod_fe_module.f90:1182` through line 1658. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_selection_to_coordint(group, sel_label, coord_int, pf, nsip, ref_int, crack_id, phantom,defc)
```

**Purpose (source comment):** Retrieve arrays for integration points from a selection

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `sel_label` | `integer :: sel_label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the selection label |
| `coord_int` | `real(8), dimension(:, :), pointer :: coord_int` | `not declared` | `(:, :)` | required / not marked OPTIONAL | the surface integration point coordinate array |
| `pf` | `type(sparse_matrix_t), dimension(3) :: pf` | `not declared` | `(3)` | required / not marked OPTIONAL | the surface integration point matrix |
| `nsip` | `integer :: nsip` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the number of surface integration points found |
| `ref_int` | `integer :: ref_int` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integration refinement level (produce more integration points on surface) |
| `crack_id` | `integer, optional :: crack_id` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `phantom` | `logical :: phantom` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `defc` | `logical, optional :: defc` | `not declared` | `scalar / see type` | optional; see declaration | used to decide to use original or deformed coordinates |

Direct `USE` dependencies: `allocmem_m`, `fe_twins`.

Direct `CALL` targets: `AllocMem2D`, `AllSparseMat`, `fe_getfacet`, `fe_getsurface`, `fe_getzone`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_coordint_to_pf_sheff-1668"></a>
## `fe_coordint_to_pf_sheff`

Source: `source/libbsam/mod_fe_module.f90:1668` through line 2189. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_coordint_to_pf_sheff(group, sel_label,nci, coord_int, tol, pf,   elem_count, elset_conn,delta0,crack_id,defc)
```

**Purpose (source comment):** Create pf matrices from coordint matrices

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search |
| `sel_label` | `integer :: sel_label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the selection label         |
| `nci` | `integer :: nci` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Actual number of coordinate points in nci (nci &lt;= n) |
| `coord_int` | `real(8), dimension(12, nci) :: coord_int` | `not declared` | `(12, nci)` | required / not marked OPTIONAL | the surface integration point coordinate array |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a tolerance |
| `pf` | `type(sparse_matrix_t), dimension(3) :: pf` | `not declared` | `(3)` | required / not marked OPTIONAL | the surface integration point matrix |
| `elem_count` | `integer :: elem_count` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elset_conn` | `integer, dimension(elem_count) :: elset_conn` | `not declared` | `(elem_count)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `delta0` | `Real(8) :: delta0(3,nci)` | `not declared` | `(3,nci)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer, optional :: crack_id` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `defc` | `logical, optional :: defc` | `not declared` | `scalar / see type` | optional; see declaration | use the original coordinates of the deformed ones |

Direct `USE` dependencies: `boundary_m`, `fe_twins`, `file_io_m`.

Direct `CALL` targets: `AllSparseMat`, `c3d8_shl_1`, `contact_offsetsurf`, `fe_getfacet`, `fe_getzone`, `fe_reverse_locate`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_vol_avg-2197"></a>
## `fe_vol_avg`

Source: `source/libbsam/mod_fe_module.f90:2197` through line 2224. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_vol_avg(group, stress, strain, volume)
```

**Purpose (source comment):** Calculate the volume average stresses for the entire cluster

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search |
| `stress` | `real(8), dimension(6) :: stress` | `not declared` | `(6)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `strain` | `real(8), dimension(6) :: strain` | `not declared` | `(6)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `volume` | `real(8) :: volume` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_avg_traction-2235"></a>
## `fe_avg_traction`

Source: `source/libbsam/mod_fe_module.f90:2235` through line 2383. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_avg_traction(group, sel_label, tract, disp, area, crack_id)
```

**Purpose (source comment):** Compute the average traction vector on a selection

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search |
| `sel_label` | `integer :: sel_label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the selection label |
| `tract` | `real(8), dimension(3) :: tract` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `disp` | `real(8), dimension(3) :: disp` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `area` | `real(8) :: area` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer, optional :: crack_id` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllSparseMat`, `DeAllSparseMat`, `fe_selection_to_coordint`, `Sparse_mult`, `SpMat_transpose`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_elem_prox-2391"></a>
## `fe_elem_prox`

Source: `source/libbsam/mod_fe_module.f90:2391` through line 2412. Scope: `fe_module`. Kind: function.

```fortran
function fe_elem_prox(x, coord, rmax, tol)
```

**Purpose (source comment):** Determine whether a point is in the vicinity of another point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `x` | `real(8), dimension(3) :: x` | `not declared` | `(3)` | required / not marked OPTIONAL | center of an element in the group |
| `coord` | `real(8), dimension(3) :: coord` | `not declared` | `(3)` | required / not marked OPTIONAL | coordinate to determine whether it is in proximity |
| `rmax` | `real(8) :: rmax` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | radius of the element (max distanace from any node to the center of the element) |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | an additional tolerance |

Return: `fe_elem_prox`. Declaration: `logical :: fe_elem_prox`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_failure_cfv-2982"></a>
## `fe_failure_cfv`

Source: `source/libbsam/mod_fe_module.f90:2982` through line 3131. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_failure_cfv(boundary_id, group, constit_id, temp, flev, fmod, vold, maxfai, volendel)
```

**Purpose (source comment):** CFV calculation for generic element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `flev` | `integer :: flev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | failure levels and modes for cfv |
| `fmod` | `integer :: fmod` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | failure levels and modes for cfv |
| `vold` | `real(8) :: vold(flev + 1, fmod)` | `not declared` | `(flev + 1, fmod)` | required / not marked OPTIONAL | input/out of cfv max value and valome levels |
| `maxfai` | `real(8) :: maxfai(fmod)` | `not declared` | `(fmod)` | required / not marked OPTIONAL | input/out of cfv max value and valome levels |
| `volendel` | `REAL(8) :: volendel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `file_io_m`, `material_m`.

Direct `CALL` targets: `AllocMem2D`, `CON_FAI`, `DeAllocMem2D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_crack_check-3143"></a>
## `fe_crack_check`

Source: `source/libbsam/mod_fe_module.f90:3143` through line 3856. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_crack_check(boundary_id, group, failure_mode, constit_id, temp, coord, faimax, crack_id, output_id, output_code)
```

**Purpose (source comment):** : Crack insertion subroutine decoupled from other output and only for type 101 crack

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `failure_mode` | `integer :: faIlure_mode` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | - the crack insertion is performed for a failure mode |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | integer of constitutive id |
| `temp` | `real(8) :: temp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature |
| `coord` | `real(8), dimension(5) :: coord` | `not declared` | `(5)` | required / not marked OPTIONAL | location of maximum failure criteria |
| `faimax` | `real(8) :: faimax` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | maximum value of the failure criterian |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `output_code` | `integer :: output_code` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that this routine is used in the output steps |

Direct `USE` dependencies: `approx_m`, `CRACK_m`, `file_io_m`, `material_m`, `output_m`.

Direct `CALL` targets: `AllocMem2D`, `CRACK_NORMAL`, `fe_element_failure`, `GETELEVALUE`, `GETELEVALUE_S`, `GETELEVALUE_T`, `getelezt_s`, `GETNODALVALUE`, `GETNODALVALUE_S`, `GETNODALVALUE_T`, `getnodalzt_s`, `GROWCRACKS`, `GROWCRACKS_S`, `GROWCRACKS_T`, `INSERTCRACK`, `INSERTCRACK_S`, `INSERTCRACK_T`, `pause`, `PUTELEVALUE`, `PUTELEVALUE_S`, `PUTELEVALUE_T`, `PUTNODALDAMAGE`, `PUTNODALDAMAGE_S`, `PUTNODALDAMAGE_T`, `SETOPTION`, `SETOPTION_T`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_test_crack-3866"></a>
## `fe_test_crack`

Source: `source/libbsam/mod_fe_module.f90:3866` through line 4029. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_test_crack(group, x_gl, x_crk, ok)
```

**Purpose (source comment):** Check whether the potential crack location interferes with any

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | array containing all the eelements |
| `x_gl` | `real(8), dimension(3) :: X_gl` | `not declared` | `(3)` | required / not marked OPTIONAL | potential location of the crack |
| `x_crk` | `real(8), dimension(3) :: X_crk` | `not declared` | `(3)` | required / not marked OPTIONAL | normal to the crack |
| `ok` | `logical :: ok` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | flag to indicate whether the crack is acceptable (true if acceptable) |

<a id="routine-fe_pf_intpoints-4036"></a>
## `fe_pf_intpoints`

Source: `source/libbsam/mod_fe_module.f90:4036` through line 4322. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_pf_intpoints(group, crack_id, constit_id, pf, coef, boundary_id)
```

**Purpose (curated from implementation):** Build the MIC integration-point sparse interpolation/metadata structure and a 3-by-shape-function DOF map, including twin signs, normals, weighted regularization, constitutive ID and moisture. Also update boundary MIC point/element mappings; return early when no MIC law is attached.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current FE group with shape functions, twins, coordinates and DOF mapping initialized. (curated from implementation at the stated source location) |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Crack context argument retained by this implementation interface; current body uses element/twin crack normals directly. (curated from implementation at the stated source location) |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Bulk constitutive index used to resolve its MIC law. (curated from implementation at the stated source location) |
| `pf` | `type(sparse_matrix_t) :: pf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output sparse interpolation structure; rows are element integration points, metadata is encoded in additional row entries. (curated from implementation at the stated source location) |
| `coef` | `integer, dimension(:, :), pointer :: coef` | `not declared` | `(:, :)` | required / not marked OPTIONAL | Output allocated integer 3-by-nsp map from each node/twin shape identity to component DOFs. (curated from implementation at the stated source location) |
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary problem receiving P_coord_mic and P_e_mic mappings. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `boundary_m`.

Direct `CALL` targets: `AllocMem2D`, `AllocSMat`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_create_plane_exclusion-4330"></a>
## `fe_create_plane_exclusion`

Source: `source/libbsam/mod_fe_module.f90:4330` through line 4373. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_create_plane_exclusion(group, point, norm, distance)
```

**Purpose (source comment):** Create a plane exclusion from a point and a normal

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | group to add the exclusion too |
| `point` | `real(8), dimension(3) :: point` | `not declared` | `(3)` | required / not marked OPTIONAL | point through which to place the plane |
| `norm` | `real(8), dimension(3) :: norm` | `not declared` | `(3)` | required / not marked OPTIONAL | normal to define the plane |
| `distance` | `real(8) :: distance` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | distance out to which to exclude |

Direct `CALL` targets: `AllocateExclusion`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_update_elements-4382"></a>
## `fe_update_elements`

Source: `source/libbsam/mod_fe_module.f90:4382` through line 4398. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_update_elements(boundary_id, group)
```

**Purpose (source comment):** Update all the variables

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_update_element`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_cfv_damage_elements-4407"></a>
## `fe_CFV_damage_elements`

Source: `source/libbsam/mod_fe_module.f90:4407` through line 4425. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_CFV_damage_elements(group, output_id, fe_CFV_out)
```

**Purpose (source comment):** This routine may be run at the end of a load step to update all the variables and store values inside elements.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `output_id` | `integer :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | - output option for CFV |
| `fe_CFV_out` | `integer :: fe_cfv_out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | - output option for CFV |

Direct `USE` dependencies: `output_m`.

Direct `CALL` targets: `fe_CFV_damage_element`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_point_to_box-4432"></a>
## `fe_point_to_box`

Source: `source/libbsam/mod_fe_module.f90:4432` through line 4453. Scope: `fe_module`. Kind: function.

```fortran
real(8) function fe_point_to_box(pnt, boxmin, boxmax)
```

**Purpose (curated from implementation):** Return the largest coordinate-wise distance outside an axis-aligned box normalized by that axis's box extent; return zero for a point inside all bounds. Zero box extents can cause division by zero.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pnt` | `real(8), dimension(3) :: pnt` | `not declared` | `(3)` | required / not marked OPTIONAL | Three-component spatial point. (curated from implementation at the stated source location) |
| `boxmin` | `real(8), dimension(3) :: boxmin` | `not declared` | `(3)` | required / not marked OPTIONAL | Three lower coordinate bounds. (curated from implementation at the stated source location) |
| `boxmax` | `real(8), dimension(3) :: boxmax` | `not declared` | `(3)` | required / not marked OPTIONAL | Three upper bounds; upper-minus-lower scales each outside distance. (curated from implementation at the stated source location) |

Return: `fe_point_to_box`. Declaration: `real(8) from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_crack_area-4460"></a>
## `fe_crack_area`

Source: `source/libbsam/mod_fe_module.f90:4460` through line 4505. Scope: `fe_module`. Kind: function.

```fortran
function fe_crack_area(group)
```

**Purpose (source comment):** Calculate the total surface area of all cracks

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be evaluated |

Return: `fe_crack_area`. Declaration: `real*8 :: fe_crack_area`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_sum_loads-4515"></a>
## `fe_sum_loads`

Source: `source/libbsam/mod_fe_module.f90:4515` through line 4587. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_sum_loads(group, sel_label, tract, disp)
```

**Purpose (source comment):** Calculate the average tractions acting on a surface

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search |
| `sel_label` | `integer :: sel_label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the selection label |
| `tract` | `real(8), dimension(3) :: tract` | `not declared` | `(3)` | required / not marked OPTIONAL | the three summed traction forces |
| `disp` | `real(8), dimension(3) :: disp` | `not declared` | `(3)` | required / not marked OPTIONAL | the average displacement over these nodes |

<a id="routine-fe_c3d8_reaction-4598"></a>
## `fe_c3d8_reaction`

Source: `source/libbsam/mod_fe_module.f90:4598` through line 4668. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_c3d8_reaction(group)
```

**Purpose (source comment):** Calculate the reactions in elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search |

<a id="routine-fe_initialize_elements_mcs-4676"></a>
## `fe_initialize_elements_mcs`

Source: `source/libbsam/mod_fe_module.f90:4676` through line 4686. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_initialize_elements_mcs(group)
```

**Purpose (source comment):** initialize the elements integration point material orientation containers

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_initialize_element_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_update_elements_mcs-4694"></a>
## `fe_update_elements_mcs`

Source: `source/libbsam/mod_fe_module.f90:4694` through line 4707. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_update_elements_mcs(group)
```

**Purpose (source comment):** Update the element's dynamic material coordiante systems (MCSu)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_utilities`.

Direct `CALL` targets: `fe_update_element_mcs`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_standardize_elements_orientations-4716"></a>
## `fe_standardize_elements_orientations`

Source: `source/libbsam/mod_fe_module.f90:4716` through line 4731. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_standardize_elements_orientations(group, constit_id)
```

**Purpose (source comment):** Populate the element's material orientation containers

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `constit_id` | `integer :: constit_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_initialize_elements_mcs`, `fe_standardize_element_orientations`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_coordint_to_pf_vtms-4740"></a>
## `fe_coordint_to_pf_vtms`

Source: `source/libbsam/mod_fe_module.f90:4740` through line 5201. Scope: `fe_module`. Kind: subroutine.

```fortran
subroutine fe_coordint_to_pf_vtms(group, nci, coord_int, tol, pf, crack_id, set_name)
```

**Purpose (source comment):** Create pf matrices from coordint matrices

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search |
| `nci` | `integer :: nci` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Actual number of coordinate points in nci (nci &lt;= n) |
| `coord_int` | `real(8), dimension(12, nci) :: coord_int` | `not declared` | `(12, nci)` | required / not marked OPTIONAL | the surface integration point coordinate array |
| `tol` | `real(8) :: tol` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a tolerance |
| `pf` | `type(sparse_matrix_t), dimension(3) :: pf` | `not declared` | `(3)` | required / not marked OPTIONAL | the surface integration point matrix |
| `crack_id` | `integer, optional :: crack_id` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `set_name` | `character(30) :: set_name` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_twins`, `file_io_m`.

Direct `CALL` targets: `AllSparseMat`, `fe_FindElset`, `fe_getzone`, `fe_reverse_locate`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dot_fl-5203"></a>
## `dot_fl`

Source: `source/libbsam/mod_fe_module.f90:5203` through line 5225. Scope: `fe_module`. Kind: function.

```fortran
function dot_fl(a,b,n)
```

**Purpose (curated from implementation):** Return the ordinary double-precision dot product of the first n entries of a and b.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `real(8) :: a(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | First real array, length at least n. (curated from implementation at the stated source location) |
| `b` | `real(8) :: b(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Second real array, length at least n. (curated from implementation at the stated source location) |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of multiplied-and-summed entries. (curated from implementation at the stated source location) |

Return: `dot_fl`. Declaration: `real(8) :: dot_fl`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
