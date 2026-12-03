# `sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Connection.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `99df97116e1c9bc08e55b1149822993adda0153ef1f1afd95ef04f0785f4c627`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 17 | `void set_sheff_debug(const BoolType is_debug);` |
| 21 | `void* create_state_from_mesh_info(const IndexType n_clusters,                                   const IndexType* n_nodes_per_cluster,                                   const FloatType* nodes,                                   const IndexType* n_elements_per_cluster,                                   const IndexType* element_connectivities,                                   const IndexType* n_nodes_per_element_by_cluster);` |
| 49 | `int create_surface_quadrature(   const void* state,   const IndexType surface_cluster_index,   const IndexType n_nodes_in_surface_set,   const IndexType* nodes_in_surface_set,   IndexType& n_surface_quad_points,   std::vector<IndexType>& parent_element_for_quad_points,   std::vector<FloatType>& parent_element_parametric_coord_for_quad_points,   std::vector<FloatType>& coordinates_for_quad_points,   std::vector<FloatType>& jxw_term_for_quad_points,   std::vector<FloatType>& normals_for_quad_points);` |
| 80 | `int find_connections(const void* state,                      const IndexType n_points,                      const FloatType* points,                      const IndexType n_clusters_to_check,                      const IndexType* clusters_to_check,                      const double search_tolerance,                      std::vector<IndexType>& connection_cluster_offsets,                      std::vector<IndexType>& connection_point_indices,                      std::vector<IndexType>& connected_element_indices,                      std::vector<FloatType>& parametric_coordinates_in_connected_elements);` |
| 92 | `int find_unique_set(const IndexType n_values,                     const IndexType* values,                     IndexType& n_unique_values,                     std::vector<IndexType>& unique_values);` |
| 97 | `void destruct_state(void* connection_state);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
