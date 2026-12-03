# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90`

Language: Fortran. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `582910926521554aca81810a82d5d46cf5525ae424e196198eb70ea9f2b5a633`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 17 | `interface` |

## Fortran interface declarations

These declare external callable contracts, including C interoperability. They are declarations, not additional implementation definitions.

### `c_init_output` at line 19

```fortran
function c_init_output(n_clusters, filepath)                 result(SHT_rv)                 bind(C, name="SHE_output_init_output")
```

| Argument | Declaration | Intent |
|---|---|---|
| `n_clusters` | `integer(C_INT), value, intent(IN) :: n_clusters` | `IN` |
| `filepath` | `character(kind=C_CHAR), intent(IN) :: filepath(*)` | `IN` |

### `c_init_output_bufferify` at line 29

```fortran
function c_init_output_bufferify(n_clusters, filepath,                 SHT_filepath_len)                 result(SHT_rv)                 bind(C, name="SHE_output_init_output_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `n_clusters` | `integer(C_INT), value, intent(IN) :: n_clusters` | `IN` |
| `filepath` | `character(kind=C_CHAR), intent(IN) :: filepath(*)` | `IN` |
| `SHT_filepath_len` | `integer(C_INT), value, intent(IN) :: SHT_filepath_len` | `IN` |

### `finalize_output` at line 41

```fortran
subroutine finalize_output(sheff_output_file)                 bind(C, name="SHE_output_finalize_output")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |

### `init_cluster` at line 48

```fortran
subroutine init_cluster(sheff_output_file, cluster_id,                 n_node_twins, n_elements, n_nodes_per_element)                 bind(C, name="SHE_output_init_cluster")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `n_node_twins` | `integer(C_INT), value, intent(IN) :: n_node_twins` | `IN` |
| `n_elements` | `integer(C_INT), value, intent(IN) :: n_elements` | `IN` |
| `n_nodes_per_element` | `integer(C_INT), value, intent(IN) :: n_nodes_per_element` | `IN` |

### `end_init_cluster` at line 60

```fortran
subroutine end_init_cluster(sheff_output_file)                 bind(C, name="SHE_output_end_init_cluster")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |

### `c_add_node_set` at line 67

```fortran
subroutine c_add_node_set(sheff_output_file, cluster_id,                 set_name, n_node_twins_in_set, node_twin_ids)                 bind(C, name="SHE_output_add_node_set")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `set_name` | `character(kind=C_CHAR), intent(IN) :: set_name(*)` | `IN` |
| `n_node_twins_in_set` | `integer(C_INT), value, intent(IN) :: n_node_twins_in_set` | `IN` |
| `node_twin_ids` | `integer(C_INT), intent(IN) :: node_twin_ids(*)` | `IN` |

### `c_add_node_set_bufferify` at line 79

```fortran
subroutine c_add_node_set_bufferify(sheff_output_file,                 cluster_id, set_name, SHT_set_name_len,                 n_node_twins_in_set, node_twin_ids)                 bind(C, name="SHE_output_add_node_set_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `set_name` | `character(kind=C_CHAR), intent(IN) :: set_name(*)` | `IN` |
| `SHT_set_name_len` | `integer(C_INT), value, intent(IN) :: SHT_set_name_len` | `IN` |
| `n_node_twins_in_set` | `integer(C_INT), value, intent(IN) :: n_node_twins_in_set` | `IN` |
| `node_twin_ids` | `integer(C_INT), intent(IN) :: node_twin_ids(*)` | `IN` |

### `c_add_element_set` at line 93

```fortran
subroutine c_add_element_set(sheff_output_file, cluster_id,                 set_name, n_element_twins_in_set, element_twin_ids)                 bind(C, name="SHE_output_add_element_set")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `set_name` | `character(kind=C_CHAR), intent(IN) :: set_name(*)` | `IN` |
| `n_element_twins_in_set` | `integer(C_INT), value, intent(IN) :: n_element_twins_in_set` | `IN` |
| `element_twin_ids` | `integer(C_INT), intent(IN) :: element_twin_ids(*)` | `IN` |

### `c_add_element_set_bufferify` at line 105

```fortran
subroutine c_add_element_set_bufferify(sheff_output_file,                 cluster_id, set_name, SHT_set_name_len,                 n_element_twins_in_set, element_twin_ids)                 bind(C, name="SHE_output_add_element_set_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `set_name` | `character(kind=C_CHAR), intent(IN) :: set_name(*)` | `IN` |
| `SHT_set_name_len` | `integer(C_INT), value, intent(IN) :: SHT_set_name_len` | `IN` |
| `n_element_twins_in_set` | `integer(C_INT), value, intent(IN) :: n_element_twins_in_set` | `IN` |
| `element_twin_ids` | `integer(C_INT), intent(IN) :: element_twin_ids(*)` | `IN` |

### `set_node_twin_info` at line 119

```fortran
subroutine set_node_twin_info(sheff_output_file, cluster_id,                 node_twin_id, parent_node_id, coordinate)                 bind(C, name="SHE_output_set_node_twin_info")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `node_twin_id` | `integer(C_INT), value, intent(IN) :: node_twin_id` | `IN` |
| `parent_node_id` | `integer(C_INT), value, intent(IN) :: parent_node_id` | `IN` |
| `coordinate` | `real(C_DOUBLE), intent(IN) :: coordinate(*)` | `IN` |

### `set_element_twin_info` at line 131

```fortran
subroutine set_element_twin_info(sheff_output_file, cluster_id,                 element_twin_id, parent_element_id, connectivity)                 bind(C, name="SHE_output_set_element_twin_info")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `element_twin_id` | `integer(C_INT), value, intent(IN) :: element_twin_id` | `IN` |
| `parent_element_id` | `integer(C_INT), value, intent(IN) :: parent_element_id` | `IN` |
| `connectivity` | `integer(C_INT), intent(IN) :: connectivity(*)` | `IN` |

### `c_init_float_node_data_bufferify` at line 143

```fortran
function c_init_float_node_data_bufferify(sheff_output_file,                 data_label, SHT_data_label_len, component_names,                 SHT_component_names_size, SHT_component_names_len,                 n_components)                 result(SHT_rv)                 bind(C, name="SHE_output_init_float_node_data_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `data_label` | `character(kind=C_CHAR), intent(IN) :: data_label(*)` | `IN` |
| `SHT_data_label_len` | `integer(C_INT), value, intent(IN) :: SHT_data_label_len` | `IN` |
| `component_names` | `character(kind=C_CHAR), intent(IN) :: component_names(*)` | `IN` |
| `SHT_component_names_size` | `integer(C_SIZE_T), intent(IN), value :: SHT_component_names_size` | `IN` |
| `SHT_component_names_len` | `integer(C_INT), intent(IN), value :: SHT_component_names_len` | `IN` |
| `n_components` | `integer(C_INT), value, intent(IN) :: n_components` | `IN` |

### `set_float_node_data` at line 161

```fortran
subroutine set_float_node_data(sheff_output_file, data_index,                 cluster_id, node_twin_id, data)                 bind(C, name="SHE_output_set_float_node_data")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `data_index` | `integer(C_INT), value, intent(IN) :: data_index` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `node_twin_id` | `integer(C_INT), value, intent(IN) :: node_twin_id` | `IN` |
| `data` | `real(C_DOUBLE), intent(IN) :: data(*)` | `IN` |

### `c_init_int_node_data_bufferify` at line 173

```fortran
function c_init_int_node_data_bufferify(sheff_output_file,                 data_label, SHT_data_label_len, component_names,                 SHT_component_names_size, SHT_component_names_len,                 n_components)                 result(SHT_rv)                 bind(C, name="SHE_output_init_int_node_data_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `data_label` | `character(kind=C_CHAR), intent(IN) :: data_label(*)` | `IN` |
| `SHT_data_label_len` | `integer(C_INT), value, intent(IN) :: SHT_data_label_len` | `IN` |
| `component_names` | `character(kind=C_CHAR), intent(IN) :: component_names(*)` | `IN` |
| `SHT_component_names_size` | `integer(C_SIZE_T), intent(IN), value :: SHT_component_names_size` | `IN` |
| `SHT_component_names_len` | `integer(C_INT), intent(IN), value :: SHT_component_names_len` | `IN` |
| `n_components` | `integer(C_INT), value, intent(IN) :: n_components` | `IN` |

### `set_int_node_data` at line 191

```fortran
subroutine set_int_node_data(sheff_output_file, data_index,                 cluster_id, node_twin_id, data)                 bind(C, name="SHE_output_set_int_node_data")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `data_index` | `integer(C_INT), value, intent(IN) :: data_index` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `node_twin_id` | `integer(C_INT), value, intent(IN) :: node_twin_id` | `IN` |
| `data` | `integer(C_INT), intent(IN) :: data(*)` | `IN` |

### `c_init_float_element_data_bufferify` at line 203

```fortran
function c_init_float_element_data_bufferify(sheff_output_file,                 data_label, SHT_data_label_len, component_names,                 SHT_component_names_size, SHT_component_names_len,                 n_components)                 result(SHT_rv)                 bind(C, name="SHE_output_init_float_element_data_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `data_label` | `character(kind=C_CHAR), intent(IN) :: data_label(*)` | `IN` |
| `SHT_data_label_len` | `integer(C_INT), value, intent(IN) :: SHT_data_label_len` | `IN` |
| `component_names` | `character(kind=C_CHAR), intent(IN) :: component_names(*)` | `IN` |
| `SHT_component_names_size` | `integer(C_SIZE_T), intent(IN), value :: SHT_component_names_size` | `IN` |
| `SHT_component_names_len` | `integer(C_INT), intent(IN), value :: SHT_component_names_len` | `IN` |
| `n_components` | `integer(C_INT), value, intent(IN) :: n_components` | `IN` |

### `set_float_element_data` at line 221

```fortran
subroutine set_float_element_data(sheff_output_file, data_index,                 cluster_id, element_twin_id, data)                 bind(C, name="SHE_output_set_float_element_data")
```

| Argument | Declaration | Intent |
|---|---|---|
| `sheff_output_file` | `type(C_PTR), value, intent(IN) :: sheff_output_file` | `IN` |
| `data_index` | `integer(C_INT), value, intent(IN) :: data_index` | `IN` |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` |
| `element_twin_id` | `integer(C_INT), value, intent(IN) :: element_twin_id` | `IN` |
| `data` | `real(C_DOUBLE), intent(IN) :: data(*)` | `IN` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init_output](#routine-init_output-239) | `sheff_output_mod` | 239 |
| [add_node_set](#routine-add_node_set-253) | `sheff_output_mod` | 253 |
| [add_element_set](#routine-add_element_set-270) | `sheff_output_mod` | 270 |
| [init_float_node_data](#routine-init_float_node_data-287) | `sheff_output_mod` | 287 |
| [init_int_node_data](#routine-init_int_node_data-306) | `sheff_output_mod` | 306 |
| [init_float_element_data](#routine-init_float_element_data-325) | `sheff_output_mod` | 325 |

<a id="routine-init_output-239"></a>
## `init_output`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90:239` through line 251. Scope: `sheff_output_mod`. Kind: function.

```fortran
function init_output(n_clusters, filepath)             result(SHT_rv)
```

**Purpose (curated from implementation):** Create an opaque enriched-mesh output object for a declared cluster count and destination path. Cluster initialization, geometry/data transfer and finalize_output must follow.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_clusters` | `integer(C_INT), value, intent(IN) :: n_clusters` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of output clusters, establishing per-cluster storage. (curated from implementation at the stated source location) |
| `filepath` | `character(len=*), intent(IN) :: filepath` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Output destination/stem string; the Fortran wrapper supplies its character length explicitly. (curated from implementation at the stated source location) |

Return: `SHT_rv`. Declaration: `type(C_PTR) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.

<a id="routine-add_node_set-253"></a>
## `add_node_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90:253` through line 268. Scope: `sheff_output_mod`. Kind: subroutine.

```fortran
subroutine add_node_set(sheff_output_file, cluster_id, set_name,             n_node_twins_in_set, node_twin_ids)
```

**Purpose (curated from implementation):** Add a named node set to an output cluster using output twin IDs. This is serial/thread-unsafe; an enriched set must contain applicable twins, not only parent ordinary-node IDs.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `type(C_PTR), intent(IN) :: sheff_output_file` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Output object after cluster initialization. (curated from implementation at the stated source location) |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | One-based cluster position. (curated from implementation at the stated source location) |
| `set_name` | `character(len=*), intent(IN) :: set_name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `n_node_twins_in_set` | `integer(C_INT), value, intent(IN) :: n_node_twins_in_set` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Length of the output node ID list. (curated from implementation at the stated source location) |
| `node_twin_ids` | `integer(C_INT), intent(IN) :: node_twin_ids(:)` | `IN` | `(:)` | required / not marked OPTIONAL | One-based local output node/twin IDs. C++ subtracts one for set membership. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `c_add_node_set_bufferify`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-add_element_set-270"></a>
## `add_element_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90:270` through line 285. Scope: `sheff_output_mod`. Kind: subroutine.

```fortran
subroutine add_element_set(sheff_output_file, cluster_id, set_name,             n_element_twins_in_set, element_twin_ids)
```

**Purpose (curated from implementation):** Add an output element set from enriched element IDs. Serial/thread-unsafe. The local C++ implementation subtracts global_element_index_offsets_by_cluster[i] using the membership-loop index i, which is a source-visible indexing concern; do not infer a validated arbitrary multi-cluster set conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `type(C_PTR), intent(IN) :: sheff_output_file` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Output object after all cluster capacities are initialized. (curated from implementation at the stated source location) |
| `cluster_id` | `integer(C_INT), value, intent(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `set_name` | `character(len=*), intent(IN) :: set_name` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `n_element_twins_in_set` | `integer(C_INT), value, intent(IN) :: n_element_twins_in_set` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of supplied enriched element IDs. (curated from implementation at the stated source location) |
| `element_twin_ids` | `integer(C_INT), intent(IN) :: element_twin_ids(:)` | `IN` | `(:)` | required / not marked OPTIONAL | Element/twin ID list. Header describes one-based twin IDs; the shown C++ body additionally subtracts cluster offsets with a suspect loop index. Follow verified call-site conventions. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `c_add_element_set_bufferify`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_float_node_data-287"></a>
## `init_float_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90:287` through line 304. Scope: `sheff_output_mod`. Kind: function.

```fortran
function init_float_node_data(sheff_output_file, data_label,             component_names, n_components)             result(SHT_rv)
```

**Purpose (curated from implementation):** Register a double-valued nodal field on every output cluster and return its zero-based data index. Field registration is serial/thread-unsafe.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `type(C_PTR), intent(IN) :: sheff_output_file` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Output object with cluster node/twin capacities established. (curated from implementation at the stated source location) |
| `data_label` | `character(len=*), intent(IN) :: data_label` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Human-readable field label. (curated from implementation at the stated source location) |
| `component_names` | `character(len=*), intent(IN) :: component_names(:)` | `IN` | `(:)` | required / not marked OPTIONAL | Character/string array naming field components; Fortran wrapper forwards count and fixed character length. (curated from implementation at the stated source location) |
| `n_components` | `integer(C_INT), value, intent(IN) :: n_components` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of values per output node/twin; one denotes a scalar field. (curated from implementation at the stated source location) |

Return: `SHT_rv`. Declaration: `integer(C_INT) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.

<a id="routine-init_int_node_data-306"></a>
## `init_int_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90:306` through line 323. Scope: `sheff_output_mod`. Kind: function.

```fortran
function init_int_node_data(sheff_output_file, data_label,             component_names, n_components)             result(SHT_rv)
```

**Purpose (inferred):** Initialize int node data (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `type(C_PTR), intent(IN) :: sheff_output_file` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `data_label` | `character(len=*), intent(IN) :: data_label` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `component_names` | `character(len=*), intent(IN) :: component_names(:)` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_components` | `integer(C_INT), value, intent(IN) :: n_components` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `SHT_rv`. Declaration: `integer(C_INT) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.

<a id="routine-init_float_element_data-325"></a>
## `init_float_element_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90:325` through line 342. Scope: `sheff_output_mod`. Kind: function.

```fortran
function init_float_element_data(sheff_output_file, data_label,             component_names, n_components)             result(SHT_rv)
```

**Purpose (inferred):** Initialize float element data (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `type(C_PTR), intent(IN) :: sheff_output_file` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `data_label` | `character(len=*), intent(IN) :: data_label` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `component_names` | `character(len=*), intent(IN) :: component_names(:)` | `IN` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_components` | `integer(C_INT), value, intent(IN) :: n_components` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `SHT_rv`. Declaration: `integer(C_INT) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.
