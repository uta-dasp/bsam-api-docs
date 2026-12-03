# `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `a43aa8e4a603e8cedc13afdefc10c30865eae393183abb89f453a8468b6dae5a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [BSAMConnectionState](#routine-bsamconnectionstate-30) | `connection::detail::BSAMConnectionState` | 30 |
| [BSAMConnectionState](#routine-bsamconnectionstate-31) | `connection::detail::BSAMConnectionState` | 31 |
| [BSAMConnectionState](#routine-bsamconnectionstate-32) | `connection::detail::BSAMConnectionState` | 32 |
| [initialize_secondary_data](#routine-initialize_secondary_data-40) | `connection::detail` | 40 |
| [set_sheff_debug](#routine-set_sheff_debug-118) | `connection` | 118 |
| [create_state_from_mesh_info](#routine-create_state_from_mesh_info-123) | `connection` | 123 |
| [create_surface_quadrature](#routine-create_surface_quadrature-185) | `connection` | 185 |
| [find_connections](#routine-find_connections-259) | `connection` | 259 |
| [find_unique_set](#routine-find_unique_set-373) | `connection` | 373 |
| [destruct_state](#routine-destruct_state-389) | `connection` | 389 |

<a id="routine-bsamconnectionstate-30"></a>
## `BSAMConnectionState`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:30` through line 30. Scope: `connection::detail::BSAMConnectionState`. Kind: C++ function/method.

```cpp
BSAMConnectionState()                               = default;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BSAMConnectionState. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-bsamconnectionstate-31"></a>
## `BSAMConnectionState`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:31` through line 31. Scope: `connection::detail::BSAMConnectionState`. Kind: C++ function/method.

```cpp
BSAMConnectionState(const BSAMConnectionState&)     = delete;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BSAMConnectionState. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `&` | `const BSAMConnectionState&` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `constructor/destructor or deduced return`.

<a id="routine-bsamconnectionstate-32"></a>
## `BSAMConnectionState`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:32` through line 32. Scope: `connection::detail::BSAMConnectionState`. Kind: C++ function/method.

```cpp
BSAMConnectionState(BSAMConnectionState&&) noexcept = default;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BSAMConnectionState. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `&&` | `BSAMConnectionState&&` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `constructor/destructor or deduced return`.

<a id="routine-initialize_secondary_data-40"></a>
## `initialize_secondary_data`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:40` through line 114. Scope: `connection::detail`. Kind: C++ function/method.

```cpp
void initialize_secondary_data(BSAMConnectionState& connection_state)
```

**Purpose (source comment):** Initializes the following from the meshes:

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `connection_state` | `BSAMConnectionState& connection_state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-set_sheff_debug-118"></a>
## `set_sheff_debug`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:118` through line 121. Scope: `connection`. Kind: C++ function/method.

```cpp
void set_sheff_debug(const BoolType is_debug)
```

**Purpose (curated from implementation):** Set the shared BSAM-SHEFF debug-file option. The Fortran-friendly wrapper converts LOGICAL to C_BOOL before calling the C interface.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `is_debug` | `const BoolType is_debug` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | True enables shared SHEFF connection debug output; false disables it. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-create_state_from_mesh_info-123"></a>
## `create_state_from_mesh_info`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:123` through line 183. Scope: `connection`. Kind: C++ function/method.

```cpp
void* create_state_from_mesh_info(const IndexType n_clusters,
                                  const IndexType* n_nodes_per_cluster,
                                  const FloatType* nodes,
                                  const IndexType* n_elements_per_cluster,
                                  const IndexType* element_connectivities,
                                  const IndexType* n_nodes_per_element_by_cluster)
```

**Purpose (curated from implementation):** Copy the supplied cluster meshes into an opaque SHEFF connection-search state and build search data. Coordinates are packed cluster by cluster in triples; connectivity uses one-based local node positions. Release the handle with destruct_state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_clusters` | `const IndexType n_clusters` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of clusters represented by the count arrays. (curated from implementation at the stated source location) |
| `n_nodes_per_cluster` | `const IndexType* n_nodes_per_cluster` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer array of n_clusters node counts; controls coordinate packing boundaries. (curated from implementation at the stated source location) |
| `nodes` | `const FloatType* nodes` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Double array of 3*sum(n_nodes_per_cluster) coordinates, ordered x,y,z for each node within successive clusters. (curated from implementation at the stated source location) |
| `n_elements_per_cluster` | `const IndexType* n_elements_per_cluster` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer array of n_clusters element counts. (curated from implementation at the stated source location) |
| `element_connectivities` | `const IndexType* element_connectivities` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Concatenated element connectivity for each cluster, with one-based local node positions; C++ subtracts one. Sparse user labels must be remapped before calling. (curated from implementation at the stated source location) |
| `n_nodes_per_element_by_cluster` | `const IndexType* n_nodes_per_element_by_cluster` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One topology/node count per cluster; C++ recognizes 4,8,10,20 and assumes that count for every element in the cluster. (curated from implementation at the stated source location) |

Return type: `void*`.

<a id="routine-create_surface_quadrature-185"></a>
## `create_surface_quadrature`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:185` through line 257. Scope: `connection`. Kind: C++ function/method.

```cpp
int create_surface_quadrature(
  const void* state,
  const IndexType surface_cluster_index,
  const IndexType n_nodes_in_surface_set,
  const IndexType* nodes_in_surface_set,
  IndexType& n_surface_quad_points,
  std::vector<IndexType>& parent_element_for_quad_points,
  std::vector<FloatType>& parent_element_parametric_coord_for_quad_points,
  std::vector<FloatType>& coordinates_for_quad_points,
  std::vector<FloatType>& jxw_term_for_quad_points,
  std::vector<FloatType>& normals_for_quad_points)
```

**Purpose (curated from implementation):** Generate surface quadrature on faces whose complete node list belongs to the supplied node set. Returns integer status and geometry arrays; Fortran-friendly wrapper allocates/copies outputs from temporary C++ vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `const void* state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque search-state handle from create_state_from_mesh_info. (curated from implementation at the stated source location) |
| `surface_cluster_index` | `const IndexType surface_cluster_index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based cluster position containing the selected surface. (curated from implementation at the stated source location) |
| `n_nodes_in_surface_set` | `const IndexType n_nodes_in_surface_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Length of nodes_in_surface_set. (curated from implementation at the stated source location) |
| `nodes_in_surface_set` | `const IndexType* nodes_in_surface_set` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based local node positions defining eligible complete element faces. (curated from implementation at the stated source location) |
| `n_surface_quad_points` | `IndexType& n_surface_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output quadrature count q. (curated from implementation at the stated source location) |
| `parent_element_for_quad_points` | `std::vector<IndexType>& parent_element_for_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | q one-based parent volume-element positions in the surface cluster. (curated from implementation at the stated source location) |
| `parent_element_parametric_coord_for_quad_points` | `std::vector<FloatType>& parent_element_parametric_coord_for_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | 3*q dimensionless natural coordinates, packed in triples. (curated from implementation at the stated source location) |
| `coordinates_for_quad_points` | `std::vector<FloatType>& coordinates_for_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | 3*q global length-valued coordinates, packed x,y,z per point. (curated from implementation at the stated source location) |
| `jxw_term_for_quad_points` | `std::vector<FloatType>& jxw_term_for_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | q surface Jacobian-times-quadrature-weight terms, with area units. (curated from implementation at the stated source location) |
| `normals_for_quad_points` | `std::vector<FloatType>& normals_for_quad_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | 3*q outward normal components, packed in triples. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-find_connections-259"></a>
## `find_connections`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:259` through line 371. Scope: `connection`. Kind: C++ function/method.

```cpp
int find_connections(const void* state,
                     const IndexType n_points,
                     const FloatType* points,
                     const IndexType n_clusters_to_check,
                     const IndexType* clusters_to_check,
                     const double search_tolerance,
                     std::vector<IndexType>& connection_cluster_offsets,
                     std::vector<IndexType>& connection_point_indices,
                     std::vector<IndexType>& connected_element_indices,
                     std::vector<FloatType>& parametric_coordinates_in_connected_elements)
```

**Purpose (curated from implementation):** Search point triples against selected clusters and return every matching element/point association plus natural coordinates. The current implementation uses one-based indices and cluster offsets of length n_clusters_to_check+1, correcting an older shorter count in the header comment.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `const void* state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Opaque search state containing cluster geometry and acceleration structures. (curated from implementation at the stated source location) |
| `n_points` | `const IndexType n_points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of spatial points to search. (curated from implementation at the stated source location) |
| `points` | `const FloatType* points` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | 3*n_points double coordinates in x,y,z triples, in model length units. (curated from implementation at the stated source location) |
| `n_clusters_to_check` | `const IndexType n_clusters_to_check` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Number of target clusters listed in clusters_to_check. (curated from implementation at the stated source location) |
| `clusters_to_check` | `const IndexType* clusters_to_check` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | n_clusters_to_check one-based cluster positions. (curated from implementation at the stated source location) |
| `search_tolerance` | `const double search_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Dimensionless tolerance in element natural/parametric coordinates, rather than a universal physical gap distance. (curated from implementation at the stated source location) |
| `connection_cluster_offsets` | `std::vector<IndexType>& connection_cluster_offsets` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output one-based starts of connection ranges, length n_clusters_to_check+1; final sentinel is total_connections+1. (curated from implementation at the stated source location) |
| `connection_point_indices` | `std::vector<IndexType>& connection_point_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based original point index for each returned connection; multiple entries for one point are possible. (curated from implementation at the stated source location) |
| `connected_element_indices` | `std::vector<IndexType>& connected_element_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | One-based element position in the target cluster for each connection. (curated from implementation at the stated source location) |
| `parametric_coordinates_in_connected_elements` | `std::vector<FloatType>& parametric_coordinates_in_connected_elements` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three natural-coordinate values per returned connection. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-find_unique_set-373"></a>
## `find_unique_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:373` through line 387. Scope: `connection`. Kind: C++ function/method.

```cpp
int find_unique_set(const IndexType n_values,
                    const IndexType* values,
                    IndexType& n_unique_values,
                    std::vector<IndexType>& unique_values)
```

**Purpose (curated from implementation):** Return a sorted distinct subset of integer values, its count and integer status; the shown C++ implementation returns zero on success. This does not resolve or validate mesh references.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_values` | `const IndexType n_values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input integer count. (curated from implementation at the stated source location) |
| `values` | `const IndexType* values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input integer array of n_values entries. (curated from implementation at the stated source location) |
| `n_unique_values` | `IndexType& n_unique_values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output number of distinct values. (curated from implementation at the stated source location) |
| `unique_values` | `std::vector<IndexType>& unique_values` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output sorted integer values; the Fortran wrapper allocates/copies this array. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-destruct_state-389"></a>
## `destruct_state`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp:389` through line 393. Scope: `connection`. Kind: C++ function/method.

```cpp
void destruct_state(void* state)
```

**Purpose (curated from implementation):** Delete the opaque SHEFF connection-search state created by create_state_from_mesh_info. The caller must not use the handle after destruction.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `void* state` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Search-state pointer being destroyed in the C++ implementation. (curated from implementation at the stated source location) |

Return type: `void`.
