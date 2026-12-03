# `sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Output.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `ca89c670ee46b276bb64c10514f52e3af5e2860c3d0c8f10ecc488cd3eb92fba`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 18 | `void* init_output(const IndexType n_clusters, const std::string filepath);` |
| 23 | `void finalize_output(void* sheff_output_file);` |
| 44 | `void init_cluster(void* sheff_output_file,                   const IndexType cluster_id,                   const IndexType n_node_twins,                   const IndexType n_element_twins,                   const IndexType n_nodes_per_element);` |
| 54 | `void end_init_cluster(void* sheff_output_file);` |
| 65 | `void add_node_set(void* sheff_output_file,                   const IndexType cluster_id,                   const std::string set_name,                   const IndexType n_node_twins_in_set,                   const IndexType* node_twin_ids);` |
| 80 | `void add_element_set(void* sheff_output_file,                      const IndexType cluster_id,                      const std::string set_name,                      const IndexType n_element_twins_in_set,                      const IndexType* element_twin_ids);` |
| 97 | `void set_node_twin_info(void* sheff_output_file,                         const IndexType cluster_id,                         const IndexType node_twin_id,                         const IndexType parent_node_id,                         const double* coordinate);` |
| 115 | `void set_element_twin_info(void* sheff_output_file,                            const IndexType cluster_id,                            const IndexType element_twin_id,                            const IndexType parent_element_id,                            const IndexType* connectivity);` |
| 137 | `IndexType init_float_node_data(void* sheff_output_file,                                const std::string data_label,                                const std::vector<std::string>& component_names,                                const IndexType n_components);` |
| 153 | `void set_float_node_data(void* sheff_output_file,                          const IndexType data_index,                          const IndexType cluster_id,                          const IndexType node_twin_id,                          const double* data);` |
| 169 | `IndexType init_int_node_data(void* sheff_output_file,                              const std::string data_label,                              const std::vector<std::string>& component_names,                              const IndexType n_components);` |
| 184 | `void set_int_node_data(void* sheff_output_file,                        const IndexType data_index,                        const IndexType cluster_id,                        const IndexType node_twin_id,                        const IndexType* data);` |
| 204 | `IndexType init_float_element_data(void* sheff_output_file,                                   const std::string data_label,                                   const std::vector<std::string>& component_names,                                   const IndexType n_components);` |
| 220 | `void set_float_element_data(void* sheff_output_file,                             const IndexType data_index,                             const IndexType cluster_id,                             const IndexType element_twin_id,                             const double* data);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
