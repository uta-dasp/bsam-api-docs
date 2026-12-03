# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `c1c5f30be61bca21b5c34499d2ebd1812330861cd56301a9829e17a083b8215e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 27 | `void SHE_connection_set_sheff_debug(const bool is_debug);` |
| 29 | `void * SHE_connection_create_state_from_mesh_info(const int n_clusters,     const int * n_nodes_per_cluster, const double * nodes,     const int * n_elements_per_cluster,     const int * element_connectivities,     const int * n_nodes_per_element_by_cluster);` |
| 35 | `int SHE_connection_create_surface_quadrature_bufferify(     const void * state, const int surface_cluster_index,     const int n_nodes_in_surface_set, const int * nodes_in_surface_set,     int * n_surface_quad_points,     SHE_SHROUD_array *SHT_parent_element_for_quad_points_cdesc,     SHE_SHROUD_array *SHT_parent_element_parametric_coord_for_quad_points_cdesc,     SHE_SHROUD_array *SHT_coordinates_for_quad_points_cdesc,     SHE_SHROUD_array *SHT_jxw_term_for_quad_points_cdesc,     SHE_SHROUD_array *SHT_normals_for_quad_points_cdesc);` |
| 45 | `int SHE_connection_find_connections_bufferify(const void * state,     const int n_points, const double * points,     const int n_clusters_to_check, const int * clusters_to_check,     const double search_tolerance,     SHE_SHROUD_array *SHT_connection_cluster_offsets_cdesc,     SHE_SHROUD_array *SHT_connection_point_indices_cdesc,     SHE_SHROUD_array *SHT_connected_element_indices_cdesc,     SHE_SHROUD_array *SHT_parametric_coordinates_in_connected_elements_cdesc);` |
| 54 | `int SHE_connection_find_unique_set_bufferify(const int n_values,     const int * values, int * n_unique_values,     SHE_SHROUD_array *SHT_unique_values_cdesc);` |
| 58 | `void SHE_connection_destruct_state(void * connection_state);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
