# `source/libbsam/mod_fe_twins.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `86479a5add4e355c11291d6db829f6ed642e179404c9a6724ff8c0141799d4e6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_check_twins_s](#routine-fe_check_twins_s-86) | `fe_twins` | 86 |
| [fe_twin_pair_node](#routine-fe_twin_pair_node-301) | `fe_twins` | 301 |
| [fe_twin_pair_element](#routine-fe_twin_pair_element-399) | `fe_twins` | 399 |
| [fe_check_twins_s_1](#routine-fe_check_twins_s_1-672) | `fe_twins` | 672 |
| [fe_check_twins_s_1_v2](#routine-fe_check_twins_s_1_v2-857) | `fe_twins` | 857 |
| [fe_twin_pair_node_1](#routine-fe_twin_pair_node_1-1034) | `fe_twins` | 1034 |
| [fe_twin_pair_element_1](#routine-fe_twin_pair_element_1-1171) | `fe_twins` | 1171 |
| [fe_twin_pair_element_1_v2](#routine-fe_twin_pair_element_1_v2-1701) | `fe_twins` | 1701 |
| [fe_check_twins](#routine-fe_check_twins-2216) | `fe_twins` | 2216 |
| [fe_check_crack](#routine-fe_check_crack-2494) | `fe_twins` | 2494 |
| [fe_create_twins](#routine-fe_create_twins-2522) | `fe_twins` | 2522 |
| [fe_get_twinzones](#routine-fe_get_twinzones-2580) | `fe_twins` | 2580 |
| [fe_twin_a_node](#routine-fe_twin_a_node-2635) | `fe_twins` | 2635 |
| [fe_twin_an_element](#routine-fe_twin_an_element-2706) | `fe_twins` | 2706 |
| [fe_nodal_weights](#routine-fe_nodal_weights-2931) | `fe_twins` | 2931 |
| [fe_nodal_step_function](#routine-fe_nodal_step_function-3272) | `fe_twins` | 3272 |
| [fe_get_element_h](#routine-fe_get_element_h-3677) | `fe_twins` | 3677 |
| [fe_get_element_h_c3d10](#routine-fe_get_element_h_c3d10-3771) | `fe_twins` | 3771 |
| [fe_getzone](#routine-fe_getzone-3919) | `fe_twins` | 3919 |
| [fe_map_dof_s](#routine-fe_map_dof_s-4113) | `fe_twins` | 4113 |
| [fe_map_dof](#routine-fe_map_dof-4172) | `fe_twins` | 4172 |

<a id="routine-fe_check_twins_s-86"></a>
## `fe_check_twins_s`

Source: `source/libbsam/mod_fe_twins.f90:86` through line 293. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_check_twins_s(group, crack_id)
```

**Purpose (source comment):** Query nodes and assign zone numbers / label all cracked elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `fe_twin_pair_element`, `fe_twin_pair_node`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_twin_pair_node-301"></a>
## `fe_twin_pair_node`

Source: `source/libbsam/mod_fe_twins.f90:301` through line 391. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_pair_node(group,node,zone,hi,norm,istwinned)
```

**Purpose (source comment):** Create a pair of of twins for a node

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof         |
| `node` | `type(fe_node), pointer :: node` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins         |
| `zone` | `integer :: zone` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the pair is created so that first twin has the same zone and the second  |
| `hi` | `real(8) :: hi` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | step function in the first twin |
| `norm` | `real(8) :: norm(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `istwinned` | `logical :: istwinned` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Allocate_Ntwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_twin_pair_element-399"></a>
## `fe_twin_pair_element`

Source: `source/libbsam/mod_fe_twins.f90:399` through line 664. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_pair_element(group,elem, zone, istwinned)
```

**Purpose (source comment):** Create the element twins for a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins |
| `zone` | `integer :: zone` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `istwinned` | `logical :: istwinned` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Allocate_Etwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_check_twins_s_1-672"></a>
## `fe_check_twins_s_1`

Source: `source/libbsam/mod_fe_twins.f90:672` through line 843. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_check_twins_s_1(group, crack_id)
```

**Purpose (source comment):** Query nodes and assign zone numbers / label all cracked elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `fe_twin_pair_element_1_v2`, `fe_twin_pair_node_1`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_check_twins_s_1_v2-857"></a>
## `fe_check_twins_s_1_v2`

Source: `source/libbsam/mod_fe_twins.f90:857` through line 1028. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_check_twins_s_1_v2(group, crack_id)
```

**Purpose (source comment):** Query nodes and assign zone numbers / label all cracked elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `fe_twin_pair_element_1`, `fe_twin_pair_node_1`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_twin_pair_node_1-1034"></a>
## `fe_twin_pair_node_1`

Source: `source/libbsam/mod_fe_twins.f90:1034` through line 1164. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_pair_node_1(group,node,zt,istwinned)
```

**Purpose (source comment):** Create new set of twins. It doubles the number of twins.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof         |
| `node` | `type(fe_node), pointer :: node` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins         |
| `zt` | `integer :: zt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | order of the newly added zone, it allows for zone#, hi and norm access through the node |
| `istwinned` | `logical :: istwinned` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Allocate_Ntwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_twin_pair_element_1-1171"></a>
## `fe_twin_pair_element_1`

Source: `source/libbsam/mod_fe_twins.f90:1171` through line 1692. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_pair_element_1(group,elem, istwinned)
```

**Purpose (source comment):** Create the element twins for a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins |
| `istwinned` | `logical :: istwinned` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Allocate_Etwin`, `Deallocate_Etwin`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_twin_pair_element_1_v2-1701"></a>
## `fe_twin_pair_element_1_v2`

Source: `source/libbsam/mod_fe_twins.f90:1701` through line 2207. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_pair_element_1_v2(group,elem, istwinned)
```

**Purpose (source comment):** Create the element twins for a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins |
| `istwinned` | `logical :: istwinned` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Allocate_Etwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_check_twins-2216"></a>
## `fe_check_twins`

Source: `source/libbsam/mod_fe_twins.f90:2216` through line 2485. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_check_twins(group, crack_id, def_option)
```

**Purpose (source comment):** Query nodes and assign zone numbers / label all cracked elements

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `def_option` | `integer, optional :: def_option` | `not declared` | `scalar / see type` | optional; see declaration | used for future interface |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `fe_getzone`, `fe_nodal_weights`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_check_crack-2494"></a>
## `fe_check_crack`

Source: `source/libbsam/mod_fe_twins.f90:2494` through line 2512. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_check_crack(group,flag)
```

**Purpose (source comment):** Check to see if there is a crack in the group

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `flag` | `integer :: flag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_create_twins-2522"></a>
## `fe_create_twins`

Source: `source/libbsam/mod_fe_twins.f90:2522` through line 2571. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_create_twins(group)
```

**Purpose (source comment):** Create all the twins

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `fe_twin_a_node`, `fe_twin_an_element`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_get_twinzones-2580"></a>
## `fe_get_twinzones`

Source: `source/libbsam/mod_fe_twins.f90:2580` through line 2626. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_get_twinzones(elem,ntz,twinzones)
```

**Purpose (source comment):** Determine zone numbers of a particular element from zone numbers of the nodes

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins |
| `ntz` | `integer :: ntz` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of twin zones on this element |
| `twinzones` | `integer, dimension(20) :: twinzones` | `not declared` | `(20)` | required / not marked OPTIONAL | an array to store all the twin zones of an element |

<a id="routine-fe_twin_a_node-2635"></a>
## `fe_twin_a_node`

Source: `source/libbsam/mod_fe_twins.f90:2635` through line 2697. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_a_node(group,node)
```

**Purpose (source comment):** Create the node twins for a particular node/element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof         |
| `node` | `type(fe_node), pointer :: node` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins         |

Direct `CALL` targets: `Allocate_Ntwin`, `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_twin_an_element-2706"></a>
## `fe_twin_an_element`

Source: `source/libbsam/mod_fe_twins.f90:2706` through line 2796. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_twin_an_element(group,elem)
```

**Purpose (source comment):** Create the element twins for a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element to look for twins |

Direct `CALL` targets: `Allocate_Etwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_nodal_weights-2931"></a>
## `fe_nodal_weights`

Source: `source/libbsam/mod_fe_twins.f90:2931` through line 3262. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_nodal_weights(group, crack_id, def_option)
```

**Purpose (source comment):** Create all the element twins of a particular element

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `def_option` | `integer, optional :: def_option` | `not declared` | `scalar / see type` | optional; see declaration | used for future interface |

Direct `CALL` targets: `fe_get_element_h`, `fe_get_element_h_c3d10`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_nodal_step_function-3272"></a>
## `fe_nodal_step_function`

Source: `source/libbsam/mod_fe_twins.f90:3272` through line 3666. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_nodal_step_function(group, crack_id)
```

**Purpose (source comment):** Compute nodal weights

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the finite element group storing all the nodes and elements and dof |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `connections_m`.

<a id="routine-fe_get_element_h-3677"></a>
## `fe_get_element_h`

Source: `source/libbsam/mod_fe_twins.f90:3677` through line 3769. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_get_element_h(elem,num,den,crack_id,gamf)
```

**Purpose (source comment):** Calculate numerator and denominator of weight funtion

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `num` | `real(8) :: num(20,20)` | `not declared` | `(20,20)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `den` | `real(8) :: den(20)` | `not declared` | `(20)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `gamf` | `logical :: gamf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `fe_getzone`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_get_element_h_c3d10-3771"></a>
## `fe_get_element_h_c3d10`

Source: `source/libbsam/mod_fe_twins.f90:3771` through line 3835. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_get_element_h_c3d10(elem,num,den,crack_id,gamf)
```

**Purpose (source comment):** tetrahedral /bmv/

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `num` | `real(8) :: num(20,20)` | `not declared` | `(20,20)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `den` | `real(8) :: den(20)` | `not declared` | `(20)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `gamf` | `logical :: gamf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_getzone`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_getzone-3919"></a>
## `fe_getzone`

Source: `source/libbsam/mod_fe_twins.f90:3919` through line 4103. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_getzone(crack_id,x_gl,dist,gam,z,out,node,element,inp,shp,inodes,shpi,ki,shp_lin)
```

**Purpose (source comment):** Find zone number and unsigned distance function of a point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `crack_id` | `integer :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | id of the particular crack |
| `x_gl` | `real(8) :: x_gl(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | global coordinates of a point |
| `dist` | `real(8) :: dist` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the distance to the nearest crack (unsigned) |
| `gam` | `real(8) :: gam` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the unsigned distance function |
| `z` | `integer :: z` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the zone number |
| `out` | `logical :: out` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag indicating that the point is beyond the crack |
| `node` | `type(fe_node), pointer, optional :: node` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `element` | `type(fe_element), pointer, optional :: element` | `not declared` | `scalar / see type` | optional; see declaration | a particular element in the group |
| `inp` | `integer, optional :: inp` | `not declared` | `scalar / see type` | optional; see declaration | integration point index number    |
| `shp` | `real(8), dimension(1:), optional :: shp` | `not declared` | `(1:)` | optional; see declaration | values of shape functions at a point (for arbitrary point) |
| `inodes` | `integer, dimension(1:),optional,intent(in) :: inodes` | `in` | `(1:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `shpi` | `real(8), dimension(1:,1:),optional,intent(in) :: shpi` | `in` | `(1:,1:)` | optional; see declaration | value of each shape function at each surface integration point (int #, node) for each component |
| `ki` | `integer, optional,intent(in) :: ki` | `in` | `scalar / see type` | optional; see declaration | the surafce integration point # for which the function is called |
| `shp_lin` | `real(8), dimension(1:), optional :: shp_lin` | `not declared` | `(1:)` | optional; see declaration | values of linear shape functions at a point (for arbitrary point) |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_map_dof_s-4113"></a>
## `fe_map_dof_s`

Source: `source/libbsam/mod_fe_twins.f90:4113` through line 4163. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_map_dof_s(group, dof)
```

**Purpose (source comment):** Map existing dof vector onto a new dof vector with additional

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dof` | `integer :: dof(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_map_dof-4172"></a>
## `fe_map_dof`

Source: `source/libbsam/mod_fe_twins.f90:4172` through line 4223. Scope: `fe_twins`. Kind: subroutine.

```fortran
subroutine fe_map_dof(group, dof)
```

**Purpose (source comment):** Map existing dof vector onto a new dof vector with additional

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dof` | `integer :: dof(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
