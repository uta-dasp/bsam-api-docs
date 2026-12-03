# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `703bf980d949194acee9b8b9806f31f43565676d198dbe2db5169961f0b89690`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SHE_connection_set_sheff_debug](#routine-she_connection_set_sheff_debug-16) | `external` | 16 |
| [SHE_connection_create_state_from_mesh_info](#routine-she_connection_create_state_from_mesh_info-23) | `external` | 23 |
| [SHE_connection_create_surface_quadrature_bufferify](#routine-she_connection_create_surface_quadrature_bufferify-37) | `external` | 37 |
| [SHE_connection_find_connections_bufferify](#routine-she_connection_find_connections_bufferify-110) | `external` | 110 |
| [SHE_connection_find_unique_set_bufferify](#routine-she_connection_find_unique_set_bufferify-170) | `external` | 170 |
| [SHE_connection_destruct_state](#routine-she_connection_destruct_state-190) | `external` | 190 |

<a id="routine-she_connection_set_sheff_debug-16"></a>
## `SHE_connection_set_sheff_debug`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp:16` through line 21. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_connection_set_sheff_debug(const bool is_debug)
```

**Purpose (source comment):** splicer begin namespace.connection.C_definitions splicer end namespace.connection.C_definitions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `is_debug` | `const bool is_debug` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-she_connection_create_state_from_mesh_info-23"></a>
## `SHE_connection_create_state_from_mesh_info`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp:23` through line 35. Scope: `external`. Kind: C++ function/method.

```cpp
void * SHE_connection_create_state_from_mesh_info(const int n_clusters,
    const int * n_nodes_per_cluster, const double * nodes,
    const int * n_elements_per_cluster,
    const int * element_connectivities,
    const int * n_nodes_per_element_by_cluster)
```

**Purpose (curated from implementation):** C interoperability adapter for connection::create_state_from_mesh_info. Copy the supplied cluster meshes into an opaque SHEFF connection-search state and build search data. Coordinates are packed cluster by cluster in triples; connectivity uses one-based local node positions. Release the handle with destruct_state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_clusters` | `const int n_clusters` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of clusters represented by the count arrays. (curated from implementation at the stated source location) |
| `n_nodes_per_cluster` | `const int * n_nodes_per_cluster` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer array of n_clusters node counts; controls coordinate packing boundaries. (curated from implementation at the stated source location) |
| `nodes` | `const double * nodes` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Double array of 3*sum(n_nodes_per_cluster) coordinates, ordered x,y,z for each node within successive clusters. (curated from implementation at the stated source location) |
| `n_elements_per_cluster` | `const int * n_elements_per_cluster` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer array of n_clusters element counts. (curated from implementation at the stated source location) |
| `element_connectivities` | `const int * element_connectivities` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Concatenated element connectivity for each cluster, with one-based local node positions; C++ subtracts one. Sparse user labels must be remapped before calling. (curated from implementation at the stated source location) |
| `n_nodes_per_element_by_cluster` | `const int * n_nodes_per_element_by_cluster` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One topology/node count per cluster; C++ recognizes 4,8,10,20 and assumes that count for every element in the cluster. (curated from implementation at the stated source location) |

Return type: `void *`.

<a id="routine-she_connection_create_surface_quadrature_bufferify-37"></a>
## `SHE_connection_create_surface_quadrature_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp:37` through line 108. Scope: `external`. Kind: C++ function/method.

```cpp
int SHE_connection_create_surface_quadrature_bufferify(
    const void * state, const int surface_cluster_index,
    const int n_nodes_in_surface_set, const int * nodes_in_surface_set,
    int * n_surface_quad_points,
    SHE_SHROUD_array *SHT_parent_element_for_quad_points_cdesc,
    SHE_SHROUD_array *SHT_parent_element_parametric_coord_for_quad_points_cdesc,
    SHE_SHROUD_array *SHT_coordinates_for_quad_points_cdesc,
    SHE_SHROUD_array *SHT_jxw_term_for_quad_points_cdesc,
    SHE_SHROUD_array *SHT_normals_for_quad_points_cdesc)
```

**Purpose (curated from implementation):** C interoperability adapter for connection::create_surface_quadrature. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Generate surface quadrature on faces whose complete node list belongs to the supplied node set. Returns integer status and geometry arrays; Fortran-friendly wrapper allocates/copies outputs from temporary C++ vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `const void * state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque search-state handle from create_state_from_mesh_info. (curated from implementation at the stated source location) |
| `surface_cluster_index` | `const int surface_cluster_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based cluster position containing the selected surface. (curated from implementation at the stated source location) |
| `n_nodes_in_surface_set` | `const int n_nodes_in_surface_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Length of nodes_in_surface_set. (curated from implementation at the stated source location) |
| `nodes_in_surface_set` | `const int * nodes_in_surface_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local node positions defining eligible complete element faces. (curated from implementation at the stated source location) |
| `n_surface_quad_points` | `int * n_surface_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output quadrature count q. (curated from implementation at the stated source location) |
| `SHT_parent_element_for_quad_points_cdesc` | `SHE_SHROUD_array *SHT_parent_element_for_quad_points_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for parent element for quad points. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_parent_element_parametric_coord_for_quad_points_cdesc` | `SHE_SHROUD_array *SHT_parent_element_parametric_coord_for_quad_points_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for parent element parametric coord for quad points. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_coordinates_for_quad_points_cdesc` | `SHE_SHROUD_array *SHT_coordinates_for_quad_points_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for coordinates for quad points. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_jxw_term_for_quad_points_cdesc` | `SHE_SHROUD_array *SHT_jxw_term_for_quad_points_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for jxw term for quad points. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_normals_for_quad_points_cdesc` | `SHE_SHROUD_array *SHT_normals_for_quad_points_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for normals for quad points. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-she_connection_find_connections_bufferify-110"></a>
## `SHE_connection_find_connections_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp:110` through line 168. Scope: `external`. Kind: C++ function/method.

```cpp
int SHE_connection_find_connections_bufferify(const void * state,
    const int n_points, const double * points,
    const int n_clusters_to_check, const int * clusters_to_check,
    const double search_tolerance,
    SHE_SHROUD_array *SHT_connection_cluster_offsets_cdesc,
    SHE_SHROUD_array *SHT_connection_point_indices_cdesc,
    SHE_SHROUD_array *SHT_connected_element_indices_cdesc,
    SHE_SHROUD_array *SHT_parametric_coordinates_in_connected_elements_cdesc)
```

**Purpose (curated from implementation):** C interoperability adapter for connection::find_connections. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Search point triples against selected clusters and return every matching element/point association plus natural coordinates. The current implementation uses one-based indices and cluster offsets of length n_clusters_to_check+1, correcting an older shorter count in the header comment.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `const void * state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque search state containing cluster geometry and acceleration structures. (curated from implementation at the stated source location) |
| `n_points` | `const int n_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of spatial points to search. (curated from implementation at the stated source location) |
| `points` | `const double * points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | 3*n_points double coordinates in x,y,z triples, in model length units. (curated from implementation at the stated source location) |
| `n_clusters_to_check` | `const int n_clusters_to_check` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of target clusters listed in clusters_to_check. (curated from implementation at the stated source location) |
| `clusters_to_check` | `const int * clusters_to_check` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | n_clusters_to_check one-based cluster positions. (curated from implementation at the stated source location) |
| `search_tolerance` | `const double search_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Dimensionless tolerance in element natural/parametric coordinates, rather than a universal physical gap distance. (curated from implementation at the stated source location) |
| `SHT_connection_cluster_offsets_cdesc` | `SHE_SHROUD_array *SHT_connection_cluster_offsets_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for connection cluster offsets. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_connection_point_indices_cdesc` | `SHE_SHROUD_array *SHT_connection_point_indices_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for connection point indices. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_connected_element_indices_cdesc` | `SHE_SHROUD_array *SHT_connected_element_indices_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for connected element indices. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |
| `SHT_parametric_coordinates_in_connected_elements_cdesc` | `SHE_SHROUD_array *SHT_parametric_coordinates_in_connected_elements_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for parametric coordinates in connected elements. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-she_connection_find_unique_set_bufferify-170"></a>
## `SHE_connection_find_unique_set_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp:170` through line 188. Scope: `external`. Kind: C++ function/method.

```cpp
int SHE_connection_find_unique_set_bufferify(const int n_values,
    const int * values, int * n_unique_values,
    SHE_SHROUD_array *SHT_unique_values_cdesc)
```

**Purpose (curated from implementation):** C interoperability adapter for connection::find_unique_set. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Return a sorted distinct subset of integer values, its count and integer status; the shown C++ implementation returns zero on success. This does not resolve or validate mesh references.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_values` | `const int n_values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input integer count. (curated from implementation at the stated source location) |
| `values` | `const int * values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input integer array of n_values entries. (curated from implementation at the stated source location) |
| `n_unique_values` | `int * n_unique_values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output number of distinct values. (curated from implementation at the stated source location) |
| `SHT_unique_values_cdesc` | `SHE_SHROUD_array *SHT_unique_values_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Shroud array descriptor containing data address, size, type and C++ ownership capsule for unique values. Use the matching copy/free helpers to release the vector. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-she_connection_destruct_state-190"></a>
## `SHE_connection_destruct_state`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp:190` through line 195. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_connection_destruct_state(void * connection_state)
```

**Purpose (curated from implementation):** C interoperability adapter for connection::destruct_state. Delete the opaque SHEFF connection-search state created by create_state_from_mesh_info. The caller must not use the handle after destruction.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `connection_state` | `void * connection_state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Search-state C_PTR/void pointer being destroyed. (curated from implementation at the stated source location) |

Return type: `void`.
