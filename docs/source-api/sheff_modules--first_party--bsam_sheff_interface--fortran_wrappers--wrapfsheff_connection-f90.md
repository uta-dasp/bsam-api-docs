# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_connection.f90`

Language: Fortran. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `999142b05595c105f83e3284d04828c569a6c9aead5400873866686def8d2f3b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 19 | `type, bind(C) :: SHE_SHROUD_capsule_data` |
| 25 | `type, bind(C) :: SHE_SHROUD_array` |
| 41 | `interface` |
| 138 | `interface` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `SHE_SHROUD_capsule_data`

Declaration at line 19: `type, bind(C) :: SHE_SHROUD_capsule_data`.

| Line | Member declaration | Source comment |
|---|---|---|
| 20 | `type(C_PTR) :: addr = C_NULL_PTR` | address of C++ memory |
| 21 | `integer(C_INT) :: idtor = 0` | index of destructor |

### `SHE_SHROUD_array`

Declaration at line 25: `type, bind(C) :: SHE_SHROUD_array`.

| Line | Member declaration | Source comment |
|---|---|---|
| 27 | `type(SHE_SHROUD_capsule_data) :: cxx` | Not documented. |
| 29 | `type(C_PTR) :: base_addr = C_NULL_PTR` | Not documented. |
| 31 | `integer(C_INT) :: type` | Not documented. |
| 33 | `integer(C_SIZE_T) :: elem_len = 0_C_SIZE_T` | Not documented. |
| 35 | `integer(C_SIZE_T) :: size = 0_C_SIZE_T` | Not documented. |
| 37 | `integer(C_INT) :: rank = -1` | Not documented. |
| 38 | `integer(C_LONG) :: shape(7) = 0` | Not documented. |

## Fortran interface declarations

These declare external callable contracts, including C interoperability. They are declarations, not additional implementation definitions.

### `c_set_sheff_debug` at line 43

```fortran
subroutine c_set_sheff_debug(is_debug)                 bind(C, name="SHE_connection_set_sheff_debug")
```

| Argument | Declaration | Intent |
|---|---|---|
| `is_debug` | `logical(C_BOOL), value, intent(IN) :: is_debug` | `IN` |

### `create_state_from_mesh_info` at line 50

```fortran
function create_state_from_mesh_info(n_clusters,                 n_nodes_per_cluster, nodes, n_elements_per_cluster,                 element_connectivities, n_nodes_per_element_by_cluster)                 result(SHT_rv)                 bind(C, name="SHE_connection_create_state_from_mesh_info")
```

| Argument | Declaration | Intent |
|---|---|---|
| `n_clusters` | `integer(C_INT), value, intent(IN) :: n_clusters` | `IN` |
| `n_nodes_per_cluster` | `integer(C_INT), intent(IN) :: n_nodes_per_cluster(*)` | `IN` |
| `nodes` | `real(C_DOUBLE), intent(IN) :: nodes(*)` | `IN` |
| `n_elements_per_cluster` | `integer(C_INT), intent(IN) :: n_elements_per_cluster(*)` | `IN` |
| `element_connectivities` | `integer(C_INT), intent(IN) :: element_connectivities(*)` | `IN` |
| `n_nodes_per_element_by_cluster` | `integer(C_INT), intent(IN) :: n_nodes_per_element_by_cluster(*)` | `IN` |

### `c_create_surface_quadrature_bufferify` at line 66

```fortran
function c_create_surface_quadrature_bufferify(state,                 surface_cluster_index, n_nodes_in_surface_set,                 nodes_in_surface_set, n_surface_quad_points,                 SHT_parent_element_for_quad_points_cdesc,                 SHT_parent_element_parametric_coord_for_quad_points_cdesc,                 SHT_coordinates_for_quad_points_cdesc,                 SHT_jxw_term_for_quad_points_cdesc,                 SHT_normals_for_quad_points_cdesc)                 result(SHT_rv)                 bind(C, name="SHE_connection_create_surface_quadrature_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `state` | `type(C_PTR), value, intent(IN) :: state` | `IN` |
| `surface_cluster_index` | `integer(C_INT), value, intent(IN) :: surface_cluster_index` | `IN` |
| `n_nodes_in_surface_set` | `integer(C_INT), value, intent(IN) :: n_nodes_in_surface_set` | `IN` |
| `nodes_in_surface_set` | `integer(C_INT), intent(IN) :: nodes_in_surface_set(*)` | `IN` |
| `n_surface_quad_points` | `integer(C_INT), intent(OUT) :: n_surface_quad_points` | `OUT` |
| `SHT_parent_element_for_quad_points_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_parent_element_for_quad_points_cdesc` | `OUT` |
| `SHT_parent_element_parametric_coord_for_quad_points_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_parent_element_parametric_coord_for_quad_points_cdesc` | `OUT` |
| `SHT_coordinates_for_quad_points_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_coordinates_for_quad_points_cdesc` | `OUT` |
| `SHT_jxw_term_for_quad_points_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_jxw_term_for_quad_points_cdesc` | `OUT` |
| `SHT_normals_for_quad_points_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_normals_for_quad_points_cdesc` | `OUT` |

### `c_find_connections_bufferify` at line 92

```fortran
function c_find_connections_bufferify(state, n_points, points,                 n_clusters_to_check, clusters_to_check,                 search_tolerance, SHT_connection_cluster_offsets_cdesc,                 SHT_connection_point_indices_cdesc,                 SHT_connected_element_indices_cdesc,                 SHT_parametric_coordinates_in_connected_elements_cdesc)                 result(SHT_rv)                 bind(C, name="SHE_connection_find_connections_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `state` | `type(C_PTR), value, intent(IN) :: state` | `IN` |
| `n_points` | `integer(C_INT), value, intent(IN) :: n_points` | `IN` |
| `points` | `real(C_DOUBLE), intent(IN) :: points(*)` | `IN` |
| `n_clusters_to_check` | `integer(C_INT), value, intent(IN) :: n_clusters_to_check` | `IN` |
| `clusters_to_check` | `integer(C_INT), intent(IN) :: clusters_to_check(*)` | `IN` |
| `search_tolerance` | `real(C_DOUBLE), value, intent(IN) :: search_tolerance` | `IN` |
| `SHT_connection_cluster_offsets_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_connection_cluster_offsets_cdesc` | `OUT` |
| `SHT_connection_point_indices_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_connection_point_indices_cdesc` | `OUT` |
| `SHT_connected_element_indices_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_connected_element_indices_cdesc` | `OUT` |
| `SHT_parametric_coordinates_in_connected_elements_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_parametric_coordinates_in_connected_elements_cdesc` | `OUT` |

### `c_find_unique_set_bufferify` at line 116

```fortran
function c_find_unique_set_bufferify(n_values, values,                 n_unique_values, SHT_unique_values_cdesc)                 result(SHT_rv)                 bind(C, name="SHE_connection_find_unique_set_bufferify")
```

| Argument | Declaration | Intent |
|---|---|---|
| `n_values` | `integer(C_INT), value, intent(IN) :: n_values` | `IN` |
| `values` | `integer(C_INT), intent(IN) :: values(*)` | `IN` |
| `n_unique_values` | `integer(C_INT), intent(OUT) :: n_unique_values` | `OUT` |
| `SHT_unique_values_cdesc` | `type(SHE_SHROUD_array), intent(OUT) :: SHT_unique_values_cdesc` | `OUT` |

### `destruct_state` at line 130

```fortran
subroutine destruct_state(connection_state)                 bind(C, name="SHE_connection_destruct_state")
```

| Argument | Declaration | Intent |
|---|---|---|
| `connection_state` | `type(C_PTR), value, intent(IN) :: connection_state` | `IN` |

### `SHE_SHROUD_copy_array` at line 141

```fortran
subroutine SHE_SHROUD_copy_array(context, c_var, c_var_size)             bind(C, name="SHE_ShroudCopyArray")
```

| Argument | Declaration | Intent |
|---|---|---|
| `context` | `type(SHE_SHROUD_array), intent(IN) :: context` | `IN` |
| `c_var` | `type(C_PTR), intent(IN), value :: c_var` | `IN` |
| `c_var_size` | `integer(C_SIZE_T), value :: c_var_size` | `not declared` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [set_sheff_debug](#routine-set_sheff_debug-156) | `sheff_connection_mod` | 156 |
| [create_surface_quadrature](#routine-create_surface_quadrature-166) | `sheff_connection_mod` | 166 |
| [find_connections](#routine-find_connections-225) | `sheff_connection_mod` | 225 |
| [find_unique_set](#routine-find_unique_set-274) | `sheff_connection_mod` | 274 |

<a id="routine-set_sheff_debug-156"></a>
## `set_sheff_debug`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_connection.f90:156` through line 164. Scope: `sheff_connection_mod`. Kind: subroutine.

```fortran
subroutine set_sheff_debug(is_debug)
```

**Purpose (curated from implementation):** Set the shared BSAM-SHEFF debug-file option. The Fortran-friendly wrapper converts LOGICAL to C_BOOL before calling the C interface.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `is_debug` | `logical, value, intent(IN) :: is_debug` | `IN` | `scalar / see type` | required / not marked OPTIONAL | True enables shared SHEFF connection debug output; false disables it. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `c_set_sheff_debug`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-create_surface_quadrature-166"></a>
## `create_surface_quadrature`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_connection.f90:166` through line 223. Scope: `sheff_connection_mod`. Kind: function.

```fortran
function create_surface_quadrature(state, surface_cluster_index,             n_nodes_in_surface_set, nodes_in_surface_set,             n_surface_quad_points, parent_element_for_quad_points,             parent_element_parametric_coord_for_quad_points,             coordinates_for_quad_points, jxw_term_for_quad_points,             normals_for_quad_points)             result(SHT_rv)
```

**Purpose (curated from implementation):** Generate surface quadrature on faces whose complete node list belongs to the supplied node set. Returns integer status and geometry arrays; Fortran-friendly wrapper allocates/copies outputs from temporary C++ vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `type(C_PTR), intent(IN) :: state` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Opaque search-state handle from create_state_from_mesh_info. (curated from implementation at the stated source location) |
| `surface_cluster_index` | `integer(C_INT), value, intent(IN) :: surface_cluster_index` | `IN` | `scalar / see type` | required / not marked OPTIONAL | One-based cluster position containing the selected surface. (curated from implementation at the stated source location) |
| `n_nodes_in_surface_set` | `integer(C_INT), value, intent(IN) :: n_nodes_in_surface_set` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Length of nodes_in_surface_set. (curated from implementation at the stated source location) |
| `nodes_in_surface_set` | `integer(C_INT), intent(IN) :: nodes_in_surface_set(:)` | `IN` | `(:)` | required / not marked OPTIONAL | One-based local node positions defining eligible complete element faces. (curated from implementation at the stated source location) |
| `n_surface_quad_points` | `integer(C_INT), intent(OUT) :: n_surface_quad_points` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Output quadrature count q. (curated from implementation at the stated source location) |
| `parent_element_for_quad_points` | `integer(C_INT), intent(OUT), allocatable, target :: parent_element_for_quad_points(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | q one-based parent volume-element positions in the surface cluster. (curated from implementation at the stated source location) |
| `parent_element_parametric_coord_for_quad_points` | `real(C_DOUBLE), intent(OUT), allocatable, target :: parent_element_parametric_coord_for_quad_points(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | 3*q dimensionless natural coordinates, packed in triples. (curated from implementation at the stated source location) |
| `coordinates_for_quad_points` | `real(C_DOUBLE), intent(OUT), allocatable, target :: coordinates_for_quad_points(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | 3*q global length-valued coordinates, packed x,y,z per point. (curated from implementation at the stated source location) |
| `jxw_term_for_quad_points` | `real(C_DOUBLE), intent(OUT), allocatable, target :: jxw_term_for_quad_points(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | q surface Jacobian-times-quadrature-weight terms, with area units. (curated from implementation at the stated source location) |
| `normals_for_quad_points` | `real(C_DOUBLE), intent(OUT), allocatable, target :: normals_for_quad_points(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | 3*q outward normal components, packed in triples. (curated from implementation at the stated source location) |

Return: `SHT_rv`. Declaration: `integer(C_INT) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `SHE_SHROUD_copy_array`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-find_connections-225"></a>
## `find_connections`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_connection.f90:225` through line 272. Scope: `sheff_connection_mod`. Kind: function.

```fortran
function find_connections(state, n_points, points,             n_clusters_to_check, clusters_to_check, search_tolerance,             connection_cluster_offsets, connection_point_indices,             connected_element_indices,             parametric_coordinates_in_connected_elements)             result(SHT_rv)
```

**Purpose (curated from implementation):** Search point triples against selected clusters and return every matching element/point association plus natural coordinates. The current implementation uses one-based indices and cluster offsets of length n_clusters_to_check+1, correcting an older shorter count in the header comment.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `state` | `type(C_PTR), intent(IN) :: state` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Opaque search state containing cluster geometry and acceleration structures. (curated from implementation at the stated source location) |
| `n_points` | `integer(C_INT), value, intent(IN) :: n_points` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of spatial points to search. (curated from implementation at the stated source location) |
| `points` | `real(C_DOUBLE), intent(IN) :: points(:)` | `IN` | `(:)` | required / not marked OPTIONAL | 3*n_points double coordinates in x,y,z triples, in model length units. (curated from implementation at the stated source location) |
| `n_clusters_to_check` | `integer(C_INT), value, intent(IN) :: n_clusters_to_check` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of target clusters listed in clusters_to_check. (curated from implementation at the stated source location) |
| `clusters_to_check` | `integer(C_INT), intent(IN) :: clusters_to_check(:)` | `IN` | `(:)` | required / not marked OPTIONAL | n_clusters_to_check one-based cluster positions. (curated from implementation at the stated source location) |
| `search_tolerance` | `real(C_DOUBLE), value, intent(IN) :: search_tolerance` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Dimensionless tolerance in element natural/parametric coordinates, rather than a universal physical gap distance. (curated from implementation at the stated source location) |
| `connection_cluster_offsets` | `integer(C_INT), intent(OUT), allocatable, target :: connection_cluster_offsets(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | Output one-based starts of connection ranges, length n_clusters_to_check+1; final sentinel is total_connections+1. (curated from implementation at the stated source location) |
| `connection_point_indices` | `integer(C_INT), intent(OUT), allocatable, target :: connection_point_indices(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | One-based original point index for each returned connection; multiple entries for one point are possible. (curated from implementation at the stated source location) |
| `connected_element_indices` | `integer(C_INT), intent(OUT), allocatable, target :: connected_element_indices(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | One-based element position in the target cluster for each connection. (curated from implementation at the stated source location) |
| `parametric_coordinates_in_connected_elements` | `real(C_DOUBLE), intent(OUT), allocatable, target :: parametric_coordinates_in_connected_elements(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | Three natural-coordinate values per returned connection. (curated from implementation at the stated source location) |

Return: `SHT_rv`. Declaration: `integer(C_INT) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `SHE_SHROUD_copy_array`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-find_unique_set-274"></a>
## `find_unique_set`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_connection.f90:274` through line 291. Scope: `sheff_connection_mod`. Kind: function.

```fortran
function find_unique_set(n_values, values, n_unique_values,             unique_values)             result(SHT_rv)
```

**Purpose (curated from implementation):** Return a sorted distinct subset of integer values, its count and integer status; the shown C++ implementation returns zero on success. This does not resolve or validate mesh references.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n_values` | `integer(C_INT), value, intent(IN) :: n_values` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input integer count. (curated from implementation at the stated source location) |
| `values` | `integer(C_INT), intent(IN) :: values(:)` | `IN` | `(:)` | required / not marked OPTIONAL | Input integer array of n_values entries. (curated from implementation at the stated source location) |
| `n_unique_values` | `integer(C_INT), intent(OUT) :: n_unique_values` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Output number of distinct values. (curated from implementation at the stated source location) |
| `unique_values` | `integer(C_INT), intent(OUT), allocatable, target :: unique_values(:)` | `OUT` | `(:)` | required / not marked OPTIONAL | Output sorted integer values; the Fortran wrapper allocates/copies this array. (curated from implementation at the stated source location) |

Return: `SHT_rv`. Declaration: `integer(C_INT) :: SHT_rv`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_c_binding`.

Direct `CALL` targets: `SHE_SHROUD_copy_array`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
