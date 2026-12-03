# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `1ce2ff158c565d4f35c829193940ab482704cf77fe2dbead864e0dc787169f48`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ShroudLenTrim](#routine-shroudlentrim-18) | `external` | 18 |
| [SHE_output_init_output](#routine-she_output_init_output-33) | `external` | 33 |
| [SHE_output_init_output_bufferify](#routine-she_output_init_output_bufferify-41) | `external` | 41 |
| [SHE_output_finalize_output](#routine-she_output_finalize_output-52) | `external` | 52 |
| [SHE_output_init_cluster](#routine-she_output_init_cluster-59) | `external` | 59 |
| [SHE_output_end_init_cluster](#routine-she_output_end_init_cluster-69) | `external` | 69 |
| [SHE_output_add_node_set](#routine-she_output_add_node_set-76) | `external` | 76 |
| [SHE_output_add_node_set_bufferify](#routine-she_output_add_node_set_bufferify-86) | `external` | 86 |
| [SHE_output_add_element_set](#routine-she_output_add_element_set-98) | `external` | 98 |
| [SHE_output_add_element_set_bufferify](#routine-she_output_add_element_set_bufferify-108) | `external` | 108 |
| [SHE_output_set_node_twin_info](#routine-she_output_set_node_twin_info-120) | `external` | 120 |
| [SHE_output_set_element_twin_info](#routine-she_output_set_element_twin_info-130) | `external` | 130 |
| [SHE_output_init_float_node_data_bufferify](#routine-she_output_init_float_node_data_bufferify-140) | `external` | 140 |
| [SHE_output_set_float_node_data](#routine-she_output_set_float_node_data-167) | `external` | 167 |
| [SHE_output_init_int_node_data_bufferify](#routine-she_output_init_int_node_data_bufferify-177) | `external` | 177 |
| [SHE_output_set_int_node_data](#routine-she_output_set_int_node_data-204) | `external` | 204 |
| [SHE_output_init_float_element_data_bufferify](#routine-she_output_init_float_element_data_bufferify-214) | `external` | 214 |
| [SHE_output_set_float_element_data](#routine-she_output_set_float_element_data-241) | `external` | 241 |

<a id="routine-shroudlentrim-18"></a>
## `ShroudLenTrim`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:18` through line 28. Scope: `external`. Kind: C++ function/method.

```cpp
static int ShroudLenTrim(const char *src, int nsrc)
```

**Purpose (source comment):** helper ShroudLenTrim Returns the length of character string src with length nsrc, ignoring any trailing blanks.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `src` | `const char *src` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `nsrc` | `int nsrc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `static int`.

<a id="routine-she_output_init_output-33"></a>
## `SHE_output_init_output`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:33` through line 39. Scope: `external`. Kind: C++ function/method.

```cpp
void * SHE_output_init_output(const int n_clusters, char *filepath)
```

**Purpose (source comment):** splicer begin namespace.output.C_definitions splicer end namespace.output.C_definitions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_clusters` | `const int n_clusters` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `filepath` | `char *filepath` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void *`.

<a id="routine-she_output_init_output_bufferify-41"></a>
## `SHE_output_init_output_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:41` through line 50. Scope: `external`. Kind: C++ function/method.

```cpp
void * SHE_output_init_output_bufferify(const int n_clusters,
    char *filepath, int SHT_filepath_len)
```

**Purpose (curated from implementation):** C interoperability adapter for output::init_output. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Create an opaque enriched-mesh output object for a declared cluster count and destination path. Cluster initialization, geometry/data transfer and finalize_output must follow.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_clusters` | `const int n_clusters` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of output clusters, establishing per-cluster storage. (curated from implementation at the stated source location) |
| `filepath` | `char *filepath` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output destination/stem string; the Fortran wrapper supplies its character length explicitly. (curated from implementation at the stated source location) |
| `SHT_filepath_len` | `int SHT_filepath_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |

Return type: `void *`.

<a id="routine-she_output_finalize_output-52"></a>
## `SHE_output_finalize_output`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:52` through line 57. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_finalize_output(void * sheff_output_file)
```

**Purpose (curated from implementation):** C interoperability adapter for output::finalize_output. Perform actual output file I/O after all enriched geometry, sets and field values have been transferred. The implementation sanitizes the destination stem and writes the configured output formats.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Completed output object returned by init_output; all required fields/geometry must have been supplied. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_init_cluster-59"></a>
## `SHE_output_init_cluster`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:59` through line 67. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_init_cluster(void * sheff_output_file,
    const int cluster_id, const int n_node_twins, const int n_elements,
    const int n_nodes_per_element)
```

**Purpose (curated from implementation):** C interoperability adapter for output::init_cluster. Allocate one output cluster's enriched nodes/elements before transferring geometry or data. This initialization operation is serial/thread-unsafe. Call end_init_cluster after all clusters are initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object returned by init_output. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `n_node_twins` | `const int n_node_twins` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of output nodes including enriched twins and ordinary nodes. (curated from implementation at the stated source location) |
| `n_elements` | `const int n_elements` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fortran interface name for the number of output element twins/ordinary elements. (curated from implementation at the stated source location) |
| `n_nodes_per_element` | `const int n_nodes_per_element` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Common output element connectivity count; implementation maps 4,8,10,20 to supported geometry. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_end_init_cluster-69"></a>
## `SHE_output_end_init_cluster`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:69` through line 74. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_end_init_cluster(void * sheff_output_file)
```

**Purpose (curated from implementation):** C interoperability adapter for output::end_init_cluster. Compute cross-cluster global node/element offsets after all output cluster capacities have been initialized, before geometry/set/data transfer.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Initialized output object whose per-cluster counts are complete. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_add_node_set-76"></a>
## `SHE_output_add_node_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:76` through line 84. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_add_node_set(void * sheff_output_file,
    const int cluster_id, char *set_name, const int n_node_twins_in_set,
    const int * node_twin_ids)
```

**Purpose (curated from implementation):** C interoperability adapter for output::add_node_set. Add a named node set to an output cluster using output twin IDs. This is serial/thread-unsafe; an enriched set must contain applicable twins, not only parent ordinary-node IDs.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object after cluster initialization. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based cluster position. (curated from implementation at the stated source location) |
| `set_name` | `char *set_name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `n_node_twins_in_set` | `const int n_node_twins_in_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Length of the output node ID list. (curated from implementation at the stated source location) |
| `node_twin_ids` | `const int * node_twin_ids` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin IDs. C++ subtracts one for set membership. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_add_node_set_bufferify-86"></a>
## `SHE_output_add_node_set_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:86` through line 96. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_add_node_set_bufferify(void * sheff_output_file,
    const int cluster_id, char *set_name, int SHT_set_name_len,
    const int n_node_twins_in_set, const int * node_twin_ids)
```

**Purpose (curated from implementation):** C interoperability adapter for output::add_node_set. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Add a named node set to an output cluster using output twin IDs. This is serial/thread-unsafe; an enriched set must contain applicable twins, not only parent ordinary-node IDs.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object after cluster initialization. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based cluster position. (curated from implementation at the stated source location) |
| `set_name` | `char *set_name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `SHT_set_name_len` | `int SHT_set_name_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `n_node_twins_in_set` | `const int n_node_twins_in_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Length of the output node ID list. (curated from implementation at the stated source location) |
| `node_twin_ids` | `const int * node_twin_ids` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin IDs. C++ subtracts one for set membership. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_add_element_set-98"></a>
## `SHE_output_add_element_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:98` through line 106. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_add_element_set(void * sheff_output_file,
    const int cluster_id, char *set_name,
    const int n_element_twins_in_set, const int * element_twin_ids)
```

**Purpose (curated from implementation):** C interoperability adapter for output::add_element_set. Add an output element set from enriched element IDs. Serial/thread-unsafe. The local C++ implementation subtracts global_element_index_offsets_by_cluster[i] using the membership-loop index i, which is a source-visible indexing concern; do not infer a validated arbitrary multi-cluster set conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object after all cluster capacities are initialized. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `set_name` | `char *set_name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `n_element_twins_in_set` | `const int n_element_twins_in_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of supplied enriched element IDs. (curated from implementation at the stated source location) |
| `element_twin_ids` | `const int * element_twin_ids` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element/twin ID list. Header describes one-based twin IDs; the shown C++ body additionally subtracts cluster offsets with a suspect loop index. Follow verified call-site conventions. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_add_element_set_bufferify-108"></a>
## `SHE_output_add_element_set_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:108` through line 118. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_add_element_set_bufferify(void * sheff_output_file,
    const int cluster_id, char *set_name, int SHT_set_name_len,
    const int n_element_twins_in_set, const int * element_twin_ids)
```

**Purpose (curated from implementation):** C interoperability adapter for output::add_element_set. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Add an output element set from enriched element IDs. Serial/thread-unsafe. The local C++ implementation subtracts global_element_index_offsets_by_cluster[i] using the membership-loop index i, which is a source-visible indexing concern; do not infer a validated arbitrary multi-cluster set conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object after all cluster capacities are initialized. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `set_name` | `char *set_name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `SHT_set_name_len` | `int SHT_set_name_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `n_element_twins_in_set` | `const int n_element_twins_in_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of supplied enriched element IDs. (curated from implementation at the stated source location) |
| `element_twin_ids` | `const int * element_twin_ids` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element/twin ID list. Header describes one-based twin IDs; the shown C++ body additionally subtracts cluster offsets with a suspect loop index. Follow verified call-site conventions. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_set_node_twin_info-120"></a>
## `SHE_output_set_node_twin_info`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:120` through line 128. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_set_node_twin_info(void * sheff_output_file,
    const int cluster_id, const int node_twin_id,
    const int parent_node_id, const double * coordinate)
```

**Purpose (curated from implementation):** C interoperability adapter for output::set_node_twin_info. Transfer one enriched or ordinary output node's geometry and parent relationship after output cluster initialization. Documented thread-safe after the serial setup phase.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster index. (curated from implementation at the stated source location) |
| `node_twin_id` | `const int node_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin ID; C++ stores at position id-1. (curated from implementation at the stated source location) |
| `parent_node_id` | `const int parent_node_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based parent ordinary-node identity; equal to twin ID for an unenriched node under the documented convention. (curated from implementation at the stated source location) |
| `coordinate` | `const double * coordinate` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three double coordinate values x,y,z in model length units. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_set_element_twin_info-130"></a>
## `SHE_output_set_element_twin_info`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:130` through line 138. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_set_element_twin_info(void * sheff_output_file,
    const int cluster_id, const int element_twin_id,
    const int parent_element_id, const int * connectivity)
```

**Purpose (curated from implementation):** C interoperability adapter for output::set_element_twin_info. Transfer one enriched or ordinary output element's connectivity and parent relationship. Connectivity references output twin node IDs, preserving crack discontinuities.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object after cluster initialization. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster index. (curated from implementation at the stated source location) |
| `element_twin_id` | `const int element_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output element/twin ID. (curated from implementation at the stated source location) |
| `parent_element_id` | `const int parent_element_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parent ordinary-element identity stored as original_id. (curated from implementation at the stated source location) |
| `connectivity` | `const int * connectivity` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin IDs, length equal to the cluster's nodes-per-element count; C++ subtracts one. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_init_float_node_data_bufferify-140"></a>
## `SHE_output_init_float_node_data_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:140` through line 165. Scope: `external`. Kind: C++ function/method.

```cpp
int SHE_output_init_float_node_data_bufferify(void * sheff_output_file,
    char *data_label, int SHT_data_label_len,
    const char *component_names, size_t SHT_component_names_size,
    int SHT_component_names_len, const int n_components)
```

**Purpose (curated from implementation):** C interoperability adapter for output::init_float_node_data. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Register a double-valued nodal field on every output cluster and return its zero-based data index. Field registration is serial/thread-unsafe.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object with cluster node/twin capacities established. (curated from implementation at the stated source location) |
| `data_label` | `char *data_label` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Human-readable field label. (curated from implementation at the stated source location) |
| `SHT_data_label_len` | `int SHT_data_label_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `component_names` | `const char *component_names` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Character/string array naming field components; Fortran wrapper forwards count and fixed character length. (curated from implementation at the stated source location) |
| `SHT_component_names_size` | `size_t SHT_component_names_size` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of fixed-width string entries packed in the corresponding character buffer. (curated from implementation at the stated source location) |
| `SHT_component_names_len` | `int SHT_component_names_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `n_components` | `const int n_components` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of values per output node/twin; one denotes a scalar field. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-she_output_set_float_node_data-167"></a>
## `SHE_output_set_float_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:167` through line 175. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_set_float_node_data(void * sheff_output_file,
    const int data_index, const int cluster_id, const int node_twin_id,
    const double * data)
```

**Purpose (curated from implementation):** C interoperability adapter for output::set_float_node_data. Set one output node/twin's registered floating-point field values. The data index is zero-based while cluster/node IDs are one-based; documented thread-safe after setup.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object. (curated from implementation at the stated source location) |
| `data_index` | `const int data_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based index returned by init_float_node_data. (curated from implementation at the stated source location) |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `node_twin_id` | `const int node_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin ID. (curated from implementation at the stated source location) |
| `data` | `const double * data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Double array with the n_components length used during field registration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_output_init_int_node_data_bufferify-177"></a>
## `SHE_output_init_int_node_data_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:177` through line 202. Scope: `external`. Kind: C++ function/method.

```cpp
int SHE_output_init_int_node_data_bufferify(void * sheff_output_file,
    char *data_label, int SHT_data_label_len,
    const char *component_names, size_t SHT_component_names_size,
    int SHT_component_names_len, const int n_components)
```

**Purpose (curated from implementation):** C interoperability adapter for output::init_int_node_data. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Invoke the init int node data operation in the output implementation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_label` | `char *data_label` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_data_label_len` | `int SHT_data_label_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `component_names` | `const char *component_names` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_component_names_size` | `size_t SHT_component_names_size` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of fixed-width string entries packed in the corresponding character buffer. (curated from implementation at the stated source location) |
| `SHT_component_names_len` | `int SHT_component_names_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `n_components` | `const int n_components` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `int`.

<a id="routine-she_output_set_int_node_data-204"></a>
## `SHE_output_set_int_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:204` through line 212. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_set_int_node_data(void * sheff_output_file,
    const int data_index, const int cluster_id, const int node_twin_id,
    const int * data)
```

**Purpose (curated from implementation):** C interoperability adapter for output::set_int_node_data. Invoke the set int node data operation in the output implementation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_index` | `const int data_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `node_twin_id` | `const int node_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data` | `const int * data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-she_output_init_float_element_data_bufferify-214"></a>
## `SHE_output_init_float_element_data_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:214` through line 239. Scope: `external`. Kind: C++ function/method.

```cpp
int SHE_output_init_float_element_data_bufferify(
    void * sheff_output_file, char *data_label, int SHT_data_label_len,
    const char *component_names, size_t SHT_component_names_size,
    int SHT_component_names_len, const int n_components)
```

**Purpose (curated from implementation):** C interoperability adapter for output::init_float_element_data. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Invoke the init float element data operation in the output implementation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_label` | `char *data_label` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_data_label_len` | `int SHT_data_label_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `component_names` | `const char *component_names` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_component_names_size` | `size_t SHT_component_names_size` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of fixed-width string entries packed in the corresponding character buffer. (curated from implementation at the stated source location) |
| `SHT_component_names_len` | `int SHT_component_names_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `n_components` | `const int n_components` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `int`.

<a id="routine-she_output_set_float_element_data-241"></a>
## `SHE_output_set_float_element_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp:241` through line 249. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_output_set_float_element_data(void * sheff_output_file,
    const int data_index, const int cluster_id,
    const int element_twin_id, const double * data)
```

**Purpose (curated from implementation):** C interoperability adapter for output::set_float_element_data. Invoke the set float element data operation in the output implementation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void * sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_index` | `const int data_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `cluster_id` | `const int cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `element_twin_id` | `const int element_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data` | `const double * data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
