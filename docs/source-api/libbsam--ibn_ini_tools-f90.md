# `source/libbsam/ibn_ini_tools.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `18238e3fe6e691fd5ccf1b013000b2e9043585dfd08c5edce9299315a10f5389`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [write_ibn_ini](#routine-write_ibn_ini-12) | `ibn_ini_tools_m` | 12 |
| [identify_nel_sets](#routine-identify_nel_sets-448) | `ibn_ini_tools_m` | 448 |
| [component2id](#routine-component2id-754) | `ibn_ini_tools_m` | 754 |
| [id2component](#routine-id2component-786) | `ibn_ini_tools_m` | 786 |
| [Find_Clusters](#routine-find_clusters-817) | `ibn_ini_tools_m` | 817 |

<a id="routine-write_ibn_ini-12"></a>
## `write_ibn_ini`

Source: `source/libbsam/ibn_ini_tools.f90:12` through line 439. Scope: `ibn_ini_tools_m`. Kind: subroutine.

```fortran
subroutine write_ibn_ini(i)
```

**Purpose (inferred):** Write ibn ini (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i` | `integer :: i` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `fe_input`, `fe_types`, `file_io_m`, `strings`.

Direct `CALL` targets: `fe_Find_NSET_label`, `id2component`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-identify_nel_sets-448"></a>
## `identify_nel_sets`

Source: `source/libbsam/ibn_ini_tools.f90:448` through line 743. Scope: `ibn_ini_tools_m`. Kind: subroutine.

```fortran
subroutine identify_nel_sets(boundary_id,t_string,line2,norel,select2)
```

**Purpose (source comment):** Find a node/element set from the linked list by label

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `t_string` | `character(len=80) :: t_string` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `line2` | `character(len=80),dimension(:) :: line2` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `norel` | `integer :: norel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG set ID |
| `select2` | `integer,dimension(:,:),allocatable :: select2` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `fe_input`, `fe_types`, `sys`.

Direct `CALL` targets: `fe_FindELSET`, `fe_FindNSET`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-component2id-754"></a>
## `component2id`

Source: `source/libbsam/ibn_ini_tools.f90:754` through line 776. Scope: `ibn_ini_tools_m`. Kind: subroutine.

```fortran
subroutine component2id(t_string,id)
```

**Purpose (source comment):** assign a compoment ID number based on input file

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `t_string` | `character(len=3) :: t_string` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | : component identifier |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | : component ID ======================================================================= |

<a id="routine-id2component-786"></a>
## `id2component`

Source: `source/libbsam/ibn_ini_tools.f90:786` through line 808. Scope: `ibn_ini_tools_m`. Kind: subroutine.

```fortran
subroutine id2component(id,t_string)
```

**Purpose (source comment):** Retrieve the component label based on the component ID

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | : component ID |
| `t_string` | `character(len=3) :: t_string` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | : component identifier ======================================================================= |

<a id="routine-find_clusters-817"></a>
## `Find_Clusters`

Source: `source/libbsam/ibn_ini_tools.f90:817` through line 906. Scope: `ibn_ini_tools_m`. Kind: subroutine.

```fortran
subroutine Find_Clusters(boundary_id,t_string,line2,ktp,select)
```

**Purpose (source comment):** Find ID for the selected clusters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `t_string` | `character(len=80) :: t_string` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `line2` | `character(len=80),dimension(:) :: line2` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ktp` | `integer :: ktp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `select` | `integer,dimension(:),allocatable :: select` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `sys`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
