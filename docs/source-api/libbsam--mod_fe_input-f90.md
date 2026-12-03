# `source/libbsam/mod_fe_input.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `fe5e316673674841e3e63dd7ef238ee25ae21b02b656d33d976cf2023c36bd8e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 58 | `private                         ::  applycommand` |
| 59 | `private                         ::  read_exclusion_block, read_include_block, read_dimensions_block, read_node_block` |
| 60 | `private                         ::  read_ngen_block, read_ncopy_block, read_element_block, read_elgen_block` |
| 61 | `private                         ::  read_nset_block, read_elset_block, read_boundary_block, read_load_block` |
| 62 | `private                         ::  read_field_block, read_crack_block, read_selection_block, read_shift_block` |
| 63 | `private                         ::  read_tolerance_block, read_scale_block, read_flip_block, read_integration_block` |
| 64 | `private                         ::  read_orientation_block, read_section_block, read_build_block, read_transform_block` |
| 65 | `private                         ::  center_group, get_inertial_frame, transform_group` |
| 66 | `private                         ::  ucase, breakapart, CRACK_SPACING_INPUT, CRACK_REGION_INPUT` |
| 67 | `private                         ::  ClearKeywordList` |
| 68 | `private                         ::  Node_in_a_box, Element_in_a_box` |
| 69 | `private                         ::  update_elements` |
| 72 | `private                         ::  findnode, findelement, parselist, parsestring` |
| 73 | `private                         ::  poly` |
| 75 | `type linkedword` |
| 81 | `private                         ::  linkedword` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `linkedword`

Declaration at line 75: `type linkedword`.

| Line | Member declaration | Source comment |
|---|---|---|
| 76 | `character(len=20)           ::  keyword` | the keyword itself, for example "GENERATE" |
| 77 | `character(len=240)          ::  val` | the value (beyond the = sign) for example in NSET=SETNAME, SETNAME is the value of the keyword |
| 78 | `type(linkedword), pointer   ::  nextword` | in a list of keywords, this is the next in the list |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_read_inputfile](#routine-fe_read_inputfile-94) | `fe_input` | 94 |
| [applycommand](#routine-applycommand-157) | `fe_input` | 157 |
| [fe_prelim_size](#routine-fe_prelim_size-1204) | `fe_input` | 1204 |
| [fe_apply_exclusions](#routine-fe_apply_exclusions-1307) | `fe_input` | 1307 |
| [fe_apply_exclusion](#routine-fe_apply_exclusion-1329) | `fe_input` | 1329 |
| [read_exclusion_block](#routine-read_exclusion_block-1441) | `fe_input` | 1441 |
| [read_include_block](#routine-read_include_block-1531) | `fe_input` | 1531 |
| [read_dimensions_block](#routine-read_dimensions_block-1556) | `fe_input` | 1556 |
| [read_cluster_name](#routine-read_cluster_name-1588) | `fe_input` | 1588 |
| [read_cluster_type](#routine-read_cluster_type-1631) | `fe_input` | 1631 |
| [read_model_ID](#routine-read_model_id-1654) | `fe_input` | 1654 |
| [read_constitutive_ID](#routine-read_constitutive_id-1677) | `fe_input` | 1677 |
| [read_node_block](#routine-read_node_block-1700) | `fe_input` | 1700 |
| [read_ngen_block](#routine-read_ngen_block-1807) | `fe_input` | 1807 |
| [read_ncopy_block](#routine-read_ncopy_block-2135) | `fe_input` | 2135 |
| [read_element_block](#routine-read_element_block-2264) | `fe_input` | 2264 |
| [read_elgen_block](#routine-read_elgen_block-2363) | `fe_input` | 2363 |
| [read_nset_block](#routine-read_nset_block-2482) | `fe_input` | 2482 |
| [read_elset_block](#routine-read_elset_block-2589) | `fe_input` | 2589 |
| [read_boundary_block](#routine-read_boundary_block-2661) | `fe_input` | 2661 |
| [read_load_block](#routine-read_load_block-2889) | `fe_input` | 2889 |
| [read_field_block](#routine-read_field_block-2985) | `fe_input` | 2985 |
| [read_crack_block](#routine-read_crack_block-3091) | `fe_input` | 3091 |
| [read_selection_block](#routine-read_selection_block-3207) | `fe_input` | 3207 |
| [read_shift_block](#routine-read_shift_block-3350) | `fe_input` | 3350 |
| [read_tolerance_block](#routine-read_tolerance_block-3439) | `fe_input` | 3439 |
| [read_scale_block](#routine-read_scale_block-3509) | `fe_input` | 3509 |
| [read_flip_block](#routine-read_flip_block-3610) | `fe_input` | 3610 |
| [read_integration_block](#routine-read_integration_block-3696) | `fe_input` | 3696 |
| [read_orientation_block](#routine-read_orientation_block-3762) | `fe_input` | 3762 |
| [read_orientation_block_ele](#routine-read_orientation_block_ele-3868) | `fe_input` | 3868 |
| [read_section_block](#routine-read_section_block-4003) | `fe_input` | 4003 |
| [read_build_block](#routine-read_build_block-4111) | `fe_input` | 4111 |
| [read_transform_block](#routine-read_transform_block-4148) | `fe_input` | 4148 |
| [calculate_geometric_properties](#routine-calculate_geometric_properties-4186) | `fe_input` | 4186 |
| [center_group](#routine-center_group-4222) | `fe_input` | 4222 |
| [get_inertial_frame](#routine-get_inertial_frame-4270) | `fe_input` | 4270 |
| [transform_group](#routine-transform_group-4316) | `fe_input` | 4316 |
| [update_elements](#routine-update_elements-4384) | `fe_input` | 4384 |
| [update_def_elements](#routine-update_def_elements-4463) | `fe_input` | 4463 |
| [Create_NodeSet](#routine-create_nodeset-4518) | `fe_input` | 4518 |
| [Create_ElementSet](#routine-create_elementset-4555) | `fe_input` | 4555 |
| [fe_Find_NSET_label](#routine-fe_find_nset_label-4591) | `fe_input` | 4591 |
| [fe_FindNSET](#routine-fe_findnset-4629) | `fe_input` | 4629 |
| [fe_FindELSET](#routine-fe_findelset-4667) | `fe_input` | 4667 |
| [findnode](#routine-findnode-4701) | `fe_input` | 4701 |
| [findelement](#routine-findelement-4725) | `fe_input` | 4725 |
| [parselist](#routine-parselist-4751) | `fe_input` | 4751 |
| [parsestring](#routine-parsestring-4810) | `fe_input` | 4810 |
| [ucase](#routine-ucase-4847) | `fe_input` | 4847 |
| [breakapart](#routine-breakapart-4868) | `fe_input` | 4868 |
| [ClearKeywordList](#routine-clearkeywordlist-4925) | `fe_input` | 4925 |
| [CRACK_SPACING_INPUT](#routine-crack_spacing_input-4952) | `fe_input` | 4952 |
| [CRACK_INITIATION_INPUT](#routine-crack_initiation_input-5008) | `fe_input` | 5008 |
| [CRACK_REGION_INPUT](#routine-crack_region_input-5068) | `fe_input` | 5068 |
| [Node_In_a_Box](#routine-node_in_a_box-5241) | `fe_input` | 5241 |
| [Element_In_a_Box](#routine-element_in_a_box-5289) | `fe_input` | 5289 |
| [Element_In_a_Sphere](#routine-element_in_a_sphere-5344) | `fe_input` | 5344 |
| [Element_In_a_Cylinder](#routine-element_in_a_cylinder-5414) | `fe_input` | 5414 |
| [poly](#routine-poly-5521) | `fe_input` | 5521 |

<a id="routine-fe_read_inputfile-94"></a>
## `fe_read_inputfile`

Source: `source/libbsam/mod_fe_input.f90:94` through line 137. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_read_inputfile(cl_id,iUnit,group,orient_flag,cluster_name,cl_const)
```

**Purpose (curated from implementation):** Read the cluster FE command stream into group, including mesh records, sets, optional names/laws, transforms and crack-region controls; then assign preliminary DOF/equation sizes.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cl_id` | `integer :: cl_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current 1-based cluster index used in parser diagnostics and mesh context. (curated from implementation at the stated source location) |
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Already opened Fortran input file unit positioned at the cluster mesh commands. (curated from implementation at the stated source location) |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Finite-element group populated/mutated by the mesh reader. (curated from implementation at the stated source location) |
| `orient_flag` | `logical, optional :: orient_flag` | `not declared` | `scalar / see type` | optional; see declaration | Optional logical receiving whether element-based orientation was specified; normal driver supplies it. Some downstream use is unguarded, so OPTIONAL is not proof omission is safe. (curated from implementation at the stated source location) |
| `cluster_name` | `CHARACTER(LEN=80),optional :: cluster_name` | `not declared` | `scalar / see type` | optional; see declaration | Optional character value updated by *NAME; normal driver supplies storage. It is metadata for hierarchical references, not a file path. (curated from implementation at the stated source location) |
| `cl_const` | `integer,OPTIONAL :: cl_const` | `not declared` | `scalar / see type` | optional; see declaration | Optional integer updated by *CONSTITUTIVE to identify the cluster's bulk constitutive definition; normal driver supplies it. (curated from implementation at the stated source location) |

Direct `CALL` targets: `applycommand`, `fe_prelim_size`, `readfileline`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-applycommand-157"></a>
## `applycommand`

Source: `source/libbsam/mod_fe_input.f90:157` through line 1191. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine applycommand(cl_id,kUnit,group,thisline,eof,err,jUnit,orient_flag,cluster_name,cl_const)
```

**Purpose (source comment):** Interpret a command line and call the appropriate 'read' block

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cl_id` | `integer :: cl_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `kUnit` | `integer :: kUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | default input file unit number |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | current (working) finite elemet group |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | in as command line, returned as next command line |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jUnit` | `integer :: jUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | alternative input file unit number |
| `orient_flag` | `logical, optional :: orient_flag` | `not declared` | `scalar / see type` | optional; see declaration | orient_flag added by /bmv/ 5/11/2018 |
| `cluster_name` | `CHARACTER(LEN=80),optional :: cluster_name` | `not declared` | `scalar / see type` | optional; see declaration | ZG |
| `cl_const` | `integer,optional :: cl_const` | `not declared` | `scalar / see type` | optional; see declaration | ZG |

Direct `USE` dependencies: `approx_m`, `file_io_m`, `strings`.

Direct `CALL` targets: `AllocateExclusion`, `AllocMem1D`, `breakapart`, `CRACK_INITIATION_INPUT`, `CRACK_REGION_INPUT`, `CRACK_SPACING_INPUT`, `Create_ElementSet`, `Create_NodeSet`, `DeAllocMem1D`, `fe_FindELSET`, `fe_FindNSET`, `get_date_time`, `num2str`, `pause`, `read_boundary_block`, `read_build_block`, `read_cluster_name`, `read_constitutive_ID`, `read_crack_block`, `read_dimensions_block`, `read_element_block`, `read_elgen_block`, `read_elset_block`, `read_exclusion_block`, `read_field_block`, `read_flip_block`, `read_include_block`, `read_integration_block`, `read_load_block`, `read_ncopy_block`, `read_ngen_block`, `read_node_block`, `read_nset_block`, `read_orientation_block`, `read_orientation_block_ele`, `read_scale_block`, `read_section_block`, `read_selection_block`, `read_shift_block`, `read_tolerance_block`, `read_transform_block`, `ucase`, `update_elements`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_prelim_size-1204"></a>
## `fe_prelim_size`

Source: `source/libbsam/mod_fe_input.f90:1204` through line 1300. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_prelim_size(group)
```

**Purpose (source comment):** Set the preliminary sizes of the model (# dof and # equations)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be evaluated |

Direct `CALL` targets: `fe_apply_exclusions`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_apply_exclusions-1307"></a>
## `fe_apply_exclusions`

Source: `source/libbsam/mod_fe_input.f90:1307` through line 1322. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_apply_exclusions(group)
```

**Purpose (curated from implementation):** Walk the group's linked exclusion list in order and apply every rule through fe_apply_exclusion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Mesh group whose element eligibility flags and previous-crack exclusion setting are mutated. (curated from implementation at the stated source location) |

Direct `CALL` targets: `fe_apply_exclusion`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_apply_exclusion-1329"></a>
## `fe_apply_exclusion`

Source: `source/libbsam/mod_fe_input.f90:1329` through line 1433. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_apply_exclusion(group,exclusion)
```

**Purpose (source comment):** Apply an exclusion to the elements of the specified group

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `exclusion` | `type(fe_exclusion) :: exclusion` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_exclusion_block-1441"></a>
## `read_exclusion_block`

Source: `source/libbsam/mod_fe_input.f90:1441` through line 1522. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_exclusion_block(iUnit,thisline,err,eof,exclusion,iopt1,iopt2)
```

**Purpose (inferred):** Read exclusion block (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `exclusion` | `type(fe_exclusion) :: exclusion` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iopt1` | `integer :: iopt1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag to determine whether to use BOX (1) or PLANE (2) |
| `iopt2` | `integer :: iopt2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a flag to determine whether to use INSIDE (1) or OUTSIDE (2) |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_include_block-1531"></a>
## `read_include_block`

Source: `source/libbsam/mod_fe_input.f90:1531` through line 1548. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_include_block(iUnit,thisline,err,eof)
```

**Purpose (source comment):** Switch file input to another file

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |

<a id="routine-read_dimensions_block-1556"></a>
## `read_dimensions_block`

Source: `source/libbsam/mod_fe_input.f90:1556` through line 1579. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_dimensions_block(iUnit,group,thisline)
```

**Purpose (source comment):** Read problem dimensions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |

Direct `CALL` targets: `AllocateGroup`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_cluster_name-1588"></a>
## `read_cluster_name`

Source: `source/libbsam/mod_fe_input.f90:1588` through line 1623. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_cluster_name(iUnit,thisline,cluster_name)
```

**Purpose (source comment):** Read Cluster name

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |
| `cluster_name` | `CHARACTER(LEN=80) :: cluster_name` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_cluster_type-1631"></a>
## `read_cluster_type`

Source: `source/libbsam/mod_fe_input.f90:1631` through line 1646. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_cluster_type(iUnit,thisline,cl_type)
```

**Purpose (source comment):** Read Cluster type

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |
| `cl_type` | `integer :: cl_type` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

<a id="routine-read_model_id-1654"></a>
## `read_model_ID`

Source: `source/libbsam/mod_fe_input.f90:1654` through line 1669. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_model_ID(iUnit,thisline,cl_model)
```

**Purpose (source comment):** Read model ID

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |
| `cl_model` | `integer :: cl_model` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

<a id="routine-read_constitutive_id-1677"></a>
## `read_constitutive_ID`

Source: `source/libbsam/mod_fe_input.f90:1677` through line 1692. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_constitutive_ID(iUnit,thisline,cl_const)
```

**Purpose (source comment):** Read constitutive ID

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file |
| `cl_const` | `integer :: cl_const` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

<a id="routine-read_node_block-1700"></a>
## `read_node_block`

Source: `source/libbsam/mod_fe_input.f90:1700` through line 1798. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_node_block(iUnit,group,nextline,eof,err,nset)
```

**Purpose (source comment):** Read in node information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AddToList`, `AllocateNode`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_ngen_block-1807"></a>
## `read_ngen_block`

Source: `source/libbsam/mod_fe_input.f90:1807` through line 2126. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_ngen_block(iUnit, group, thisline, eof, err, nset, bias, arcopt)
```

**Purpose (source comment):** Generate nodes along a straight line

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bias` | `real(8) :: bias` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `arcopt` | `integer :: arcopt` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AddToList`, `AllocateNode`, `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_ncopy_block-2135"></a>
## `read_ncopy_block`

Source: `source/libbsam/mod_fe_input.f90:2135` through line 2255. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_ncopy_block(iUnit, group, thisline, eof, err, nset)
```

**Purpose (source comment):** Copy a node set and perform a translation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | (in) the command line, (out) the next command line |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | name of the node set to add the nodes to |

Direct `CALL` targets: `AddToList`, `AllocateNode`, `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_element_block-2264"></a>
## `read_element_block`

Source: `source/libbsam/mod_fe_input.f90:2264` through line 2354. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_element_block(iUnit,group,etype,nextline,eof,err,elset)
```

**Purpose (source comment):** Read in element information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `etype` | `character(len=6) :: etype` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the type of element |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elset` | `type(fe_elset), pointer :: elset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AddToList`, `AllocateElement`, `GetElementSize`, `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_elgen_block-2363"></a>
## `read_elgen_block`

Source: `source/libbsam/mod_fe_input.f90:2363` through line 2472. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_elgen_block(iUnit,group,etype,nextline,eof,err)
```

**Purpose (source comment):** Generate elements by shifting node labels

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `etype` | `character(len=6) :: etype` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the type of element |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocateElement`, `GetElementSize`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_nset_block-2482"></a>
## `read_nset_block`

Source: `source/libbsam/mod_fe_input.f90:2482` through line 2579. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_nset_block(iUnit,group,nset,FindNodeLabel,nextline,optFlag,eof,err)
```

**Purpose (source comment):** Read in node set information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset) :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the nset to work with |
| `FindNodeLabel` | `integer, pointer,dimension (:) :: FindNodeLabel` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `optFlag` | `integer :: optFlag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AddToList`, `Node_In_a_Box`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_elset_block-2589"></a>
## `read_elset_block`

Source: `source/libbsam/mod_fe_input.f90:2589` through line 2651. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_elset_block(iUnit,group,elset,nextline,optFlag,eof,err)
```

**Purpose (source comment):** Read in an element set block

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `elset` | `type(fe_elset) :: elset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the elset to work with |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `optFlag` | `integer :: optFlag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AddToList`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_boundary_block-2661"></a>
## `read_boundary_block`

Source: `source/libbsam/mod_fe_input.f90:2661` through line 2879. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_boundary_block(iUnit,group,nextline,optflag,eof,err)
```

**Purpose (source comment):** Read in boundary condition information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `optflag` | `integer :: optflag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | an optional flag indicating ABAQUS style input (0) or list input (1) |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_load_block-2889"></a>
## `read_load_block`

Source: `source/libbsam/mod_fe_input.f90:2889` through line 2975. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_load_block(iUnit,group,nextline,eof,err)
```

**Purpose (source comment):** Read in nodal loads

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_field_block-2985"></a>
## `read_field_block`

Source: `source/libbsam/mod_fe_input.f90:2985` through line 3082. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_field_block(iUnit,group,nextline,nfield,eof,err)
```

**Purpose (source comment):** Read in field data

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `nfield` | `integer :: nfield` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of field variables |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_crack_block-3091"></a>
## `read_crack_block`

Source: `source/libbsam/mod_fe_input.f90:3091` through line 3197. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_crack_block(iUnit,group,nextline,option,eof,err)
```

**Purpose (source comment):** Reads in crack information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `option` | `character(len=5) :: option` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the type of crack definition |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_selection_block-3207"></a>
## `read_selection_block`

Source: `source/libbsam/mod_fe_input.f90:3207` through line 3341. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_selection_block(iUnit,group,nextline,selection,eof,err)
```

**Purpose (source comment):** Read in boundary condition information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `selection` | `type(fe_selection), pointer :: selection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the selection |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AddToList`, `fe_FindELSET`, `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_shift_block-3350"></a>
## `read_shift_block`

Source: `source/libbsam/mod_fe_input.f90:3350` through line 3430. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_shift_block(iUnit,group,nextline,option,nset,err,eof)
```

**Purpose (source comment):** Read data that shifts the position of all the nodes

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `option` | `integer :: option` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the nset to work with         |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_tolerance_block-3439"></a>
## `read_tolerance_block`

Source: `source/libbsam/mod_fe_input.f90:3439` through line 3500. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_tolerance_block(iUnit,group,nextline,option,eof,err)
```

**Purpose (inferred):** Read tolerance block (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `option` | `integer :: option` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_scale_block-3509"></a>
## `read_scale_block`

Source: `source/libbsam/mod_fe_input.f90:3509` through line 3601. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_scale_block(iUnit,group,nextline,option,nset,err,eof)
```

**Purpose (source comment):** Scales a model in the x, y, and z directions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `option` | `integer :: option` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the nset to work with         |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_flip_block-3610"></a>
## `read_flip_block`

Source: `source/libbsam/mod_fe_input.f90:3610` through line 3687. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_flip_block(iUnit,group,nextline,option,err,eof)
```

**Purpose (inferred):** Read flip block (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `option` | `integer :: option` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-read_integration_block-3696"></a>
## `read_integration_block`

Source: `source/libbsam/mod_fe_input.f90:3696` through line 3753. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_integration_block(iUnit,group,nextline,eof,err)
```

**Purpose (source comment):** Read data for integration scheme (works only for x3d8 elements)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_set_integration_point`, `fe_size_integration_arrays`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_orientation_block-3762"></a>
## `read_orientation_block`

Source: `source/libbsam/mod_fe_input.f90:3762` through line 3858. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_orientation_block(iUnit,group,thisline,eof,err)
```

**Purpose (source comment):** Read orientation data assigned for individual elements or elsets

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_orientation_block_ele-3868"></a>
## `read_orientation_block_ele`

Source: `source/libbsam/mod_fe_input.f90:3868` through line 3994. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_orientation_block_ele(iUnit,group,thisline,eof,err)
```

**Purpose (source comment):** Read orientation data assigned for individual elements or elsets

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group |
| `thisline` | `character(len=240) :: thisline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the line that ends the group         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a (retured) flag indicating whether the end of file has been reached |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_FindELSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_section_block-4003"></a>
## `read_section_block`

Source: `source/libbsam/mod_fe_input.f90:4003` through line 4102. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_section_block(iUnit,group,elset,nextline,nlay,const,eof,err)
```

**Purpose (inferred):** Read section block (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `elset` | `type(fe_elset) :: elset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the elset to work with         |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `nlay` | `integer :: nlay` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | number of layers |
| `const` | `logical :: const` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `AllocateSection`, `fe_apply_section`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_build_block-4111"></a>
## `read_build_block`

Source: `source/libbsam/mod_fe_input.f90:4111` through line 4139. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_build_block(iUnit,group,nextline,eof,err)
```

**Purpose (inferred):** Read build block (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_createtopology`, `update_elements`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_transform_block-4148"></a>
## `read_transform_block`

Source: `source/libbsam/mod_fe_input.f90:4148` through line 4177. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine read_transform_block(iUnit,group,nextline,eof,err)
```

**Purpose (inferred):** Read transform block (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unit number of file |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group  |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | data line in file         |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `calculate_geometric_properties`, `center_group`, `get_inertial_frame`, `transform_group`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-calculate_geometric_properties-4186"></a>
## `calculate_geometric_properties`

Source: `source/libbsam/mod_fe_input.f90:4186` through line 4211. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine calculate_geometric_properties(group)
```

**Purpose (source comment):** Determines the geometric properties for the group

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search     |

<a id="routine-center_group-4222"></a>
## `center_group`

Source: `source/libbsam/mod_fe_input.f90:4222` through line 4261. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine center_group(group)
```

**Purpose (source comment):** Center a group's center of mass at the origin

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search     |

<a id="routine-get_inertial_frame-4270"></a>
## `get_inertial_frame`

Source: `source/libbsam/mod_fe_input.f90:4270` through line 4307. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine get_inertial_frame(group, trm)
```

**Purpose (source comment):** Determines the principal inertial coordinate system of a group

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search     |
| `trm` | `real(8), dimension(3,3) :: trm` | `not declared` | `(3,3)` | required / not marked OPTIONAL | the inertial coordinate system |

Direct `CALL` targets: `fe_norm3`, `sym_eigen`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-transform_group-4316"></a>
## `transform_group`

Source: `source/libbsam/mod_fe_input.f90:4316` through line 4366. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine transform_group(group,trm)
```

**Purpose (source comment):** Rotates all the nodes of a group by the specified rotation matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to search     |
| `trm` | `real(8), dimension(3,3) :: trm` | `not declared` | `(3,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-update_elements-4384"></a>
## `update_elements`

Source: `source/libbsam/mod_fe_input.f90:4384` through line 4452. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine update_elements(group)
```

**Purpose (source comment):** Transfer the nodal coordinate data to the element coordinate data

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `fe_prebuild_elements`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-update_def_elements-4463"></a>
## `update_def_elements`

Source: `source/libbsam/mod_fe_input.f90:4463` through line 4508. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine update_def_elements(group)
```

**Purpose (source comment):** Update the element deformed coordinate data

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-create_nodeset-4518"></a>
## `Create_NodeSet`

Source: `source/libbsam/mod_fe_input.f90:4518` through line 4545. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine Create_NodeSet(group,Label,nset)
```

**Purpose (source comment):** Create a new node set and add it to the linked list

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Label` | `character(len=20) :: label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-create_elementset-4555"></a>
## `Create_ElementSet`

Source: `source/libbsam/mod_fe_input.f90:4555` through line 4582. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine Create_ElementSet(group,Label,elset)
```

**Purpose (source comment):** Create a new element set and add it to the linked list

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Label` | `character(len=20) :: label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elset` | `type(fe_elset), pointer :: elset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-fe_find_nset_label-4591"></a>
## `fe_Find_NSET_label`

Source: `source/libbsam/mod_fe_input.f90:4591` through line 4618. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_Find_NSET_label(group,label,nsetid)
```

**Purpose (source comment):** Find a node set label from the linked list by nsetid

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be searched |
| `label` | `character(len=20) :: label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the label to be searched for |
| `nsetid` | `integer, intent(in) :: nsetid` | `in` | `scalar / see type` | required / not marked OPTIONAL | ZG index for the node set |

Direct `CALL` targets: `ucase`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_findnset-4629"></a>
## `fe_FindNSET`

Source: `source/libbsam/mod_fe_input.f90:4629` through line 4656. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_FindNSET(group,label,nset,setid)
```

**Purpose (curated from implementation):** Search the linked list of named node sets case-insensitively and return its pointer, plus optional stored ID. The ID comes from nset%id and can represent a numbered selection mapping; do not assume list position.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Group whose linked node-set list is searched. (curated from implementation at the stated source location) |
| `label` | `character(len=20) :: label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Node-set name, compared in uppercase with the stored label. (curated from implementation at the stated source location) |
| `nset` | `type(fe_nset), pointer :: nset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pointer to matching entry, null if traversal finds no match. (curated from implementation at the stated source location) |
| `setid` | `integer,optional :: setid` | `not declared` | `scalar / see type` | optional; see declaration | Optional output initialized to zero and changed to the matched nset%id; ID must have been established by a valid selection mapping. (curated from implementation at the stated source location) |

Direct `CALL` targets: `ucase`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_findelset-4667"></a>
## `fe_FindELSET`

Source: `source/libbsam/mod_fe_input.f90:4667` through line 4692. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine fe_FindELSET(group,label,elset,setid)
```

**Purpose (curated from implementation):** Search a group's linked element-set list case-insensitively and return its pointer, optionally the stored element-set ID.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Group whose element-set list is searched. (curated from implementation at the stated source location) |
| `label` | `character(len=20) :: label` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element-set name to resolve. (curated from implementation at the stated source location) |
| `elset` | `type(fe_elset), pointer :: elset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pointer to matching element set, null if no match exists. (curated from implementation at the stated source location) |
| `setid` | `integer,optional :: setid` | `not declared` | `scalar / see type` | optional; see declaration | Optional output for the matched stored elset%id, initialized to zero. (curated from implementation at the stated source location) |

Direct `CALL` targets: `ucase`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-findnode-4701"></a>
## `findnode`

Source: `source/libbsam/mod_fe_input.f90:4701` through line 4716. Scope: `fe_input`. Kind: function.

```fortran
integer function findnode(group,iLabel)
```

**Purpose (source comment):** Find a node index by the node label

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be searched |
| `iLabel` | `integer :: iLabel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | label to look for |

Return: `findnode`. Declaration: `integer from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-findelement-4725"></a>
## `findelement`

Source: `source/libbsam/mod_fe_input.f90:4725` through line 4741. Scope: `fe_input`. Kind: function.

```fortran
integer function findelement(group,iLabel)
```

**Purpose (source comment):** Find an element by the element label

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the group to be searched |
| `iLabel` | `integer :: iLabel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | label to look for |

Return: `findelement`. Declaration: `integer from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-parselist-4751"></a>
## `parselist`

Source: `source/libbsam/mod_fe_input.f90:4751` through line 4795. Scope: `fe_input`. Kind: function.

```fortran
integer function parselist(dataline,err)
```

**Purpose (source comment):** Split a comma-separated list and return the first field as an integer

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `dataline` | `character(len=240) :: dataline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `parselist`. Declaration: `integer from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-parsestring-4810"></a>
## `parsestring`

Source: `source/libbsam/mod_fe_input.f90:4810` through line 4838. Scope: `fe_input`. Kind: function.

```fortran
function parsestring(dataline,delim,err)
```

**Purpose (source comment):** Split a delim-separated list and return the first field as a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `dataline` | `character(len=240) :: dataline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `delim` | `character(len=1) :: delim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `err` | `integer :: err` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `parsestring`. Declaration: `character(80) :: parsestring`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-ucase-4847"></a>
## `ucase`

Source: `source/libbsam/mod_fe_input.f90:4847` through line 4859. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine ucase(cstring)
```

**Purpose (source comment):** Convert a character string to upper case

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cstring` | `character(*) :: cstring` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-breakapart-4868"></a>
## `breakapart`

Source: `source/libbsam/mod_fe_input.f90:4868` through line 4916. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine breakapart(cstring,firstword)
```

**Purpose (source comment):** Break apart a string into individual keywords

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cstring` | `character(len=240) :: cstring` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `firstword` | `type(linkedword), target :: firstword` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-clearkeywordlist-4925"></a>
## `ClearKeywordList`

Source: `source/libbsam/mod_fe_input.f90:4925` through line 4943. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine ClearKeywordList(firstword)
```

**Purpose (source comment):** Clears an entire keyword list and remove it from memory

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `firstword` | `type(linkedword),target :: firstword` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-crack_spacing_input-4952"></a>
## `CRACK_SPACING_INPUT`

Source: `source/libbsam/mod_fe_input.f90:4952` through line 4999. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine CRACK_SPACING_INPUT(iunit, group, firstword, nextline, eof)
```

**Purpose (curated from implementation):** Parse mesh-local STRICT, RELAXED or positive VALUE spacing controls and assign group%spacing, then read the next command line.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iunit` | `integer :: iunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Already open Fortran input unit. (curated from implementation at the stated source location) |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current FE group receiving crack-control/eligibility settings. (curated from implementation at the stated source location) |
| `firstword` | `type(linkedword), pointer :: firstword` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Linked keyword/value list for this command; reader advances its pointer while consuming parameters. (curated from implementation at the stated source location) |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output buffer containing the next input command after this block. (curated from implementation at the stated source location) |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output logical indicating end-of-file while reading the next line. (curated from implementation at the stated source location) |

Direct `CALL` targets: `pause`, `ucase`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-crack_initiation_input-5008"></a>
## `CRACK_INITIATION_INPUT`

Source: `source/libbsam/mod_fe_input.f90:5008` through line 5059. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine CRACK_INITIATION_INPUT(iunit, group, firstword, nextline, eof)
```

**Purpose (curated from implementation):** Parse LOCATION and set group%crack_initation to integration points(0), nodes(1) or center(2), then read the next command.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iunit` | `integer :: iunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Already open Fortran input unit. (curated from implementation at the stated source location) |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current FE group receiving crack-control/eligibility settings. (curated from implementation at the stated source location) |
| `firstword` | `type(linkedword), pointer :: firstword` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Linked keyword/value list for this command; reader advances its pointer while consuming parameters. (curated from implementation at the stated source location) |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output buffer containing the next input command after this block. (curated from implementation at the stated source location) |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output logical indicating end-of-file while reading the next line. (curated from implementation at the stated source location) |

Direct `CALL` targets: `pause`, `ucase`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-crack_region_input-5068"></a>
## `CRACK_REGION_INPUT`

Source: `source/libbsam/mod_fe_input.f90:5068` through line 5229. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine CRACK_REGION_INPUT(iunit, group, firstword, nextline, eof)
```

**Purpose (curated from implementation):** Set element allow_cracks flags by REPLACE/ADD/REMOVE and element set, box, sphere or finite cylinder selection; geometric payloads are read from the input stream.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iunit` | `integer :: iunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Already open Fortran input unit. (curated from implementation at the stated source location) |
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current FE group receiving crack-control/eligibility settings. (curated from implementation at the stated source location) |
| `firstword` | `type(linkedword), pointer :: firstword` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Linked keyword/value list for this command; reader advances its pointer while consuming parameters. (curated from implementation at the stated source location) |
| `nextline` | `character(len=240) :: nextline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output buffer containing the next input command after this block. (curated from implementation at the stated source location) |
| `eof` | `logical :: eof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output logical indicating end-of-file while reading the next line. (curated from implementation at the stated source location) |

Direct `CALL` targets: `Element_In_a_Box`, `Element_In_a_Cylinder`, `Element_In_a_Sphere`, `fe_FindELSET`, `pause`, `ucase`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-node_in_a_box-5241"></a>
## `Node_In_a_Box`

Source: `source/libbsam/mod_fe_input.f90:5241` through line 5277. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine Node_In_a_Box(group,cmin,cmax,iStart)
```

**Purpose (source comment):** Find next group element with a node in the given box

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | group to search |
| `cmin` | `real(8), dimension(3) :: cmin` | `not declared` | `(3)` | required / not marked OPTIONAL | the corner of minimums and the corner of maximums |
| `cmax` | `real(8), dimension(3) :: cmax` | `not declared` | `(3)` | required / not marked OPTIONAL | the corner of minimums and the corner of maximums |
| `iStart` | `integer :: iStart` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | starting position for the element / position of next element in the box |

<a id="routine-element_in_a_box-5289"></a>
## `Element_In_a_Box`

Source: `source/libbsam/mod_fe_input.f90:5289` through line 5332. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine Element_In_a_Box(group,cmin,cmax,iStart)
```

**Purpose (source comment):** Find next group element with a node in the given box

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | group to search |
| `cmin` | `real(8), dimension(3) :: cmin` | `not declared` | `(3)` | required / not marked OPTIONAL | the corner of minimums and the corner of maximums |
| `cmax` | `real(8), dimension(3) :: cmax` | `not declared` | `(3)` | required / not marked OPTIONAL | the corner of minimums and the corner of maximums |
| `iStart` | `integer :: iStart` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | starting position for the element / position of next element in the box |

<a id="routine-element_in_a_sphere-5344"></a>
## `Element_In_a_Sphere`

Source: `source/libbsam/mod_fe_input.f90:5344` through line 5402. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine Element_In_a_Sphere(group,x1,y1,z1,rad,iStart)
```

**Purpose (source comment):** Find next group element with a node in the given sphere

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | group to search |
| `x1` | `real(8) :: X1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `y1` | `real(8) :: Y1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `z1` | `real(8) :: Z1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rad` | `real(8) :: RAD` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iStart` | `integer :: iStart` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | starting position for the element / position of next element in the box |

<a id="routine-element_in_a_cylinder-5414"></a>
## `Element_In_a_Cylinder`

Source: `source/libbsam/mod_fe_input.f90:5414` through line 5512. Scope: `fe_input`. Kind: subroutine.

```fortran
subroutine Element_In_a_Cylinder(group,x1,y1,z1,x2,y2,z2,rad,iStart)
```

**Purpose (source comment):** Find next group element with a node in the given cylinder

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | group to search |
| `x1` | `real(8) :: x1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `y1` | `real(8) :: y1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `z1` | `real(8) :: z1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `x2` | `real(8) :: x2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `y2` | `real(8) :: y2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `z2` | `real(8) :: z2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rad` | `real(8) :: rad` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iStart` | `integer :: iStart` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | starting position for the element / position of next element in the box |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-poly-5521"></a>
## `poly`

Source: `source/libbsam/mod_fe_input.f90:5521` through line 5536. Scope: `fe_input`. Kind: function.

```fortran
function poly(x,n,a)
```

**Purpose (curated from implementation):** Evaluate polynomial a(1)+a(2)*x+...+a(n+1)*x**n by direct powers.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `x` | `real(8) :: x` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Real independent variable. (curated from implementation at the stated source location) |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Polynomial degree, requiring n+1 coefficient entries. (curated from implementation at the stated source location) |
| `a` | `real(8) :: a(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Coefficient array ordered constant through degree-n term. (curated from implementation at the stated source location) |

Return: `poly`. Declaration: `real(8) :: poly`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
