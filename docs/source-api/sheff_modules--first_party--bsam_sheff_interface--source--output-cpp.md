# `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `d90a8e27a9416ef9a59672c1c1a4feb246fc739ae25ce77656e8548749c05742`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [serialize](#routine-serialize-27) | `output::detail::BSAMOutputData` | 27 |
| [deserialize](#routine-deserialize-39) | `output::detail::BSAMOutputData` | 39 |
| [BSAMOutputState](#routine-bsamoutputstate-65) | `output::detail::BSAMOutputState` | 65 |
| [BSAMOutputState](#routine-bsamoutputstate-66) | `output::detail::BSAMOutputState` | 66 |
| [BSAMOutputState](#routine-bsamoutputstate-67) | `output::detail::BSAMOutputState` | 67 |
| [init_output](#routine-init_output-76) | `output` | 76 |
| [finalize_output](#routine-finalize_output-89) | `output` | 89 |
| [init_cluster](#routine-init_cluster-163) | `output` | 163 |
| [end_init_cluster](#routine-end_init_cluster-202) | `output` | 202 |
| [add_node_set](#routine-add_node_set-222) | `output` | 222 |
| [add_element_set](#routine-add_element_set-241) | `output` | 241 |
| [set_node_twin_info](#routine-set_node_twin_info-260) | `output` | 260 |
| [set_element_twin_info](#routine-set_element_twin_info-290) | `output` | 290 |
| [init_float_node_data](#routine-init_float_node_data-317) | `output` | 317 |
| [set_float_node_data](#routine-set_float_node_data-340) | `output` | 340 |
| [init_int_node_data](#routine-init_int_node_data-359) | `output` | 359 |
| [set_int_node_data](#routine-set_int_node_data-381) | `output` | 381 |
| [init_float_element_data](#routine-init_float_element_data-400) | `output` | 400 |
| [set_float_element_data](#routine-set_float_element_data-422) | `output` | 422 |

<a id="routine-serialize-27"></a>
## `serialize`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:27` through line 36. Scope: `output::detail::BSAMOutputData`. Kind: C++ function/method.

```cpp
void serialize(SerializerType& s) const
```

**Purpose (curated from implementation):** Write cluster count, each cluster mesh, and each cluster-associated result dataset through the supplied serializer.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `s` | `SerializerType& s` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Serializer receiving named mesh and mesh-data fields in cluster order. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-deserialize-39"></a>
## `deserialize`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:39` through line 51. Scope: `output::detail::BSAMOutputData`. Kind: C++ function/method.

```cpp
void deserialize(SerializerType& s)
```

**Purpose (curated from implementation):** Read cluster count, resize mesh/result arrays, then read each mesh and dataset in the serializer stream order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `s` | `SerializerType& s` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Deserializer containing the matching serialized cluster structure. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-bsamoutputstate-65"></a>
## `BSAMOutputState`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:65` through line 65. Scope: `output::detail::BSAMOutputState`. Kind: C++ function/method.

```cpp
BSAMOutputState()                           = default;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BSAMOutputState. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-bsamoutputstate-66"></a>
## `BSAMOutputState`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:66` through line 66. Scope: `output::detail::BSAMOutputState`. Kind: C++ function/method.

```cpp
BSAMOutputState(const BSAMOutputState&)     = delete;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BSAMOutputState. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `&` | `const BSAMOutputState&` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `constructor/destructor or deduced return`.

<a id="routine-bsamoutputstate-67"></a>
## `BSAMOutputState`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:67` through line 67. Scope: `output::detail::BSAMOutputState`. Kind: C++ function/method.

```cpp
BSAMOutputState(BSAMOutputState&&) noexcept = default;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BSAMOutputState. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `&&` | `BSAMOutputState&&` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `constructor/destructor or deduced return`.

<a id="routine-init_output-76"></a>
## `init_output`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:76` through line 87. Scope: `output`. Kind: C++ function/method.

```cpp
void* init_output(const IndexType n_clusters, const std::string filepath)
```

**Purpose (curated from implementation):** Create an opaque enriched-mesh output object for a declared cluster count and destination path. Cluster initialization, geometry/data transfer and finalize_output must follow.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_clusters` | `const IndexType n_clusters` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of output clusters, establishing per-cluster storage. (curated from implementation at the stated source location) |
| `filepath` | `const std::string filepath` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output destination/stem string; the Fortran wrapper supplies its character length explicitly. (curated from implementation at the stated source location) |

Return type: `void*`.

<a id="routine-finalize_output-89"></a>
## `finalize_output`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:89` through line 158. Scope: `output`. Kind: C++ function/method.

```cpp
void finalize_output(void* sheff_output_file)
```

**Purpose (curated from implementation):** Perform actual output file I/O after all enriched geometry, sets and field values have been transferred. The implementation sanitizes the destination stem and writes the configured output formats.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Completed output object returned by init_output; all required fields/geometry must have been supplied. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_cluster-163"></a>
## `init_cluster`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:163` through line 200. Scope: `output`. Kind: C++ function/method.

```cpp
void init_cluster(void* sheff_output_file,
                  const IndexType cluster_id,
                  const IndexType n_node_twins,
                  const IndexType n_element_twins,
                  const IndexType n_nodes_per_element)
```

**Purpose (curated from implementation):** Allocate one output cluster's enriched nodes/elements before transferring geometry or data. This initialization operation is serial/thread-unsafe. Call end_init_cluster after all clusters are initialized.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object returned by init_output. (curated from implementation at the stated source location) |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `n_node_twins` | `const IndexType n_node_twins` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of output nodes including enriched twins and ordinary nodes. (curated from implementation at the stated source location) |
| `n_element_twins` | `const IndexType n_element_twins` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | C++ interface name for the number of output enriched element records. (curated from implementation at the stated source location) |
| `n_nodes_per_element` | `const IndexType n_nodes_per_element` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Common output element connectivity count; implementation maps 4,8,10,20 to supported geometry. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-end_init_cluster-202"></a>
## `end_init_cluster`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:202` through line 220. Scope: `output`. Kind: C++ function/method.

```cpp
void end_init_cluster(void* sheff_output_file)
```

**Purpose (curated from implementation):** Compute cross-cluster global node/element offsets after all output cluster capacities have been initialized, before geometry/set/data transfer.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Initialized output object whose per-cluster counts are complete. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-add_node_set-222"></a>
## `add_node_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:222` through line 239. Scope: `output`. Kind: C++ function/method.

```cpp
void add_node_set(void* sheff_output_file,
                  const IndexType cluster_id,
                  const std::string set_name,
                  const IndexType n_node_twins_in_set,
                  const IndexType* node_twin_ids)
```

**Purpose (curated from implementation):** Add a named node set to an output cluster using output twin IDs. This is serial/thread-unsafe; an enriched set must contain applicable twins, not only parent ordinary-node IDs.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object after cluster initialization. (curated from implementation at the stated source location) |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based cluster position. (curated from implementation at the stated source location) |
| `set_name` | `const std::string set_name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `n_node_twins_in_set` | `const IndexType n_node_twins_in_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Length of the output node ID list. (curated from implementation at the stated source location) |
| `node_twin_ids` | `const IndexType* node_twin_ids` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin IDs. C++ subtracts one for set membership. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-add_element_set-241"></a>
## `add_element_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:241` through line 258. Scope: `output`. Kind: C++ function/method.

```cpp
void add_element_set(void* sheff_output_file,
                     const IndexType cluster_id,
                     const std::string set_name,
                     const IndexType n_element_twins_in_set,
                     const IndexType* element_twin_ids)
```

**Purpose (curated from implementation):** Add an output element set from enriched element IDs. Serial/thread-unsafe. The local C++ implementation subtracts global_element_index_offsets_by_cluster[i] using the membership-loop index i, which is a source-visible indexing concern; do not infer a validated arbitrary multi-cluster set conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object after all cluster capacities are initialized. (curated from implementation at the stated source location) |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `set_name` | `const std::string set_name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Set label unique within the output cluster. (curated from implementation at the stated source location) |
| `n_element_twins_in_set` | `const IndexType n_element_twins_in_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of supplied enriched element IDs. (curated from implementation at the stated source location) |
| `element_twin_ids` | `const IndexType* element_twin_ids` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element/twin ID list. Header describes one-based twin IDs; the shown C++ body additionally subtracts cluster offsets with a suspect loop index. Follow verified call-site conventions. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-set_node_twin_info-260"></a>
## `set_node_twin_info`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:260` through line 288. Scope: `output`. Kind: C++ function/method.

```cpp
void set_node_twin_info(void* sheff_output_file,
                        const IndexType cluster_id,
                        const IndexType node_twin_id,
                        const IndexType parent_node_id,
                        const double* coordinate)
```

**Purpose (curated from implementation):** Transfer one enriched or ordinary output node's geometry and parent relationship after output cluster initialization. Documented thread-safe after the serial setup phase.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object. (curated from implementation at the stated source location) |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster index. (curated from implementation at the stated source location) |
| `node_twin_id` | `const IndexType node_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin ID; C++ stores at position id-1. (curated from implementation at the stated source location) |
| `parent_node_id` | `const IndexType parent_node_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based parent ordinary-node identity; equal to twin ID for an unenriched node under the documented convention. (curated from implementation at the stated source location) |
| `coordinate` | `const double* coordinate` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three double coordinate values x,y,z in model length units. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-set_element_twin_info-290"></a>
## `set_element_twin_info`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:290` through line 314. Scope: `output`. Kind: C++ function/method.

```cpp
void set_element_twin_info(void* sheff_output_file,
                           const IndexType cluster_id,
                           const IndexType element_twin_id,
                           const IndexType parent_element_id,
                           const IndexType* connectivity)
```

**Purpose (curated from implementation):** Transfer one enriched or ordinary output element's connectivity and parent relationship. Connectivity references output twin node IDs, preserving crack discontinuities.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object after cluster initialization. (curated from implementation at the stated source location) |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster index. (curated from implementation at the stated source location) |
| `element_twin_id` | `const IndexType element_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output element/twin ID. (curated from implementation at the stated source location) |
| `parent_element_id` | `const IndexType parent_element_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parent ordinary-element identity stored as original_id. (curated from implementation at the stated source location) |
| `connectivity` | `const IndexType* connectivity` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin IDs, length equal to the cluster's nodes-per-element count; C++ subtracts one. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_float_node_data-317"></a>
## `init_float_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:317` through line 338. Scope: `output`. Kind: C++ function/method.

```cpp
IndexType init_float_node_data(void* sheff_output_file,
                               const std::string data_label,
                               const std::vector<std::string>& component_names,
                               const IndexType n_components)
```

**Purpose (curated from implementation):** Register a double-valued nodal field on every output cluster and return its zero-based data index. Field registration is serial/thread-unsafe.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output object with cluster node/twin capacities established. (curated from implementation at the stated source location) |
| `data_label` | `const std::string data_label` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Human-readable field label. (curated from implementation at the stated source location) |
| `component_names` | `const std::vector<std::string>& component_names` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Character/string array naming field components; Fortran wrapper forwards count and fixed character length. (curated from implementation at the stated source location) |
| `n_components` | `const IndexType n_components` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of values per output node/twin; one denotes a scalar field. (curated from implementation at the stated source location) |

Return type: `IndexType`.

<a id="routine-set_float_node_data-340"></a>
## `set_float_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:340` through line 357. Scope: `output`. Kind: C++ function/method.

```cpp
void set_float_node_data(void* sheff_output_file,
                         const IndexType data_index,
                         const IndexType cluster_id,
                         const IndexType node_twin_id,
                         const double* data)
```

**Purpose (curated from implementation):** Set one output node/twin's registered floating-point field values. The data index is zero-based while cluster/node IDs are one-based; documented thread-safe after setup.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque output object. (curated from implementation at the stated source location) |
| `data_index` | `const IndexType data_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based index returned by init_float_node_data. (curated from implementation at the stated source location) |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based output cluster position. (curated from implementation at the stated source location) |
| `node_twin_id` | `const IndexType node_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local output node/twin ID. (curated from implementation at the stated source location) |
| `data` | `const double* data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Double array with the n_components length used during field registration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_int_node_data-359"></a>
## `init_int_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:359` through line 379. Scope: `output`. Kind: C++ function/method.

```cpp
IndexType init_int_node_data(void* sheff_output_file,
                             const std::string data_label,
                             const std::vector<std::string>& component_names,
                             const IndexType n_components)
```

**Purpose (inferred):** Initialize int node data (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_label` | `const std::string data_label` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `component_names` | `const std::vector<std::string>& component_names` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `n_components` | `const IndexType n_components` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `IndexType`.

<a id="routine-set_int_node_data-381"></a>
## `set_int_node_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:381` through line 398. Scope: `output`. Kind: C++ function/method.

```cpp
void set_int_node_data(void* sheff_output_file,
                       const IndexType data_index,
                       const IndexType cluster_id,
                       const IndexType node_twin_id,
                       const IndexType* data)
```

**Purpose (inferred):** Set int node data (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_index` | `const IndexType data_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `node_twin_id` | `const IndexType node_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data` | `const IndexType* data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-init_float_element_data-400"></a>
## `init_float_element_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:400` through line 420. Scope: `output`. Kind: C++ function/method.

```cpp
IndexType init_float_element_data(void* sheff_output_file,
                                  const std::string data_label,
                                  const std::vector<std::string>& component_names,
                                  const IndexType n_components)
```

**Purpose (inferred):** Initialize float element data (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_label` | `const std::string data_label` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `component_names` | `const std::vector<std::string>& component_names` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `n_components` | `const IndexType n_components` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `IndexType`.

<a id="routine-set_float_element_data-422"></a>
## `set_float_element_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp:422` through line 440. Scope: `output`. Kind: C++ function/method.

```cpp
void set_float_element_data(void* sheff_output_file,
                            const IndexType data_index,
                            const IndexType cluster_id,
                            const IndexType element_twin_id,
                            const double* data)
```

**Purpose (inferred):** Set float element data (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `sheff_output_file` | `void* sheff_output_file` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data_index` | `const IndexType data_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `cluster_id` | `const IndexType cluster_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `element_twin_id` | `const IndexType element_twin_id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `data` | `const double* data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
