# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `506f179f8ccebf4cd796ebcbc5b3d9f091972812c6fa59ccf38f72fb109a1eba`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 24 | `void * SHE_output_init_output(const int n_clusters, char *filepath);` |
| 26 | `void * SHE_output_init_output_bufferify(const int n_clusters,     char *filepath, int SHT_filepath_len);` |
| 29 | `void SHE_output_finalize_output(void * sheff_output_file);` |
| 31 | `void SHE_output_init_cluster(void * sheff_output_file,     const int cluster_id, const int n_node_twins, const int n_elements,     const int n_nodes_per_element);` |
| 35 | `void SHE_output_end_init_cluster(void * sheff_output_file);` |
| 37 | `void SHE_output_add_node_set(void * sheff_output_file,     const int cluster_id, char *set_name, const int n_node_twins_in_set,     const int * node_twin_ids);` |
| 41 | `void SHE_output_add_node_set_bufferify(void * sheff_output_file,     const int cluster_id, char *set_name, int SHT_set_name_len,     const int n_node_twins_in_set, const int * node_twin_ids);` |
| 45 | `void SHE_output_add_element_set(void * sheff_output_file,     const int cluster_id, char *set_name,     const int n_element_twins_in_set, const int * element_twin_ids);` |
| 49 | `void SHE_output_add_element_set_bufferify(void * sheff_output_file,     const int cluster_id, char *set_name, int SHT_set_name_len,     const int n_element_twins_in_set, const int * element_twin_ids);` |
| 53 | `void SHE_output_set_node_twin_info(void * sheff_output_file,     const int cluster_id, const int node_twin_id,     const int parent_node_id, const double * coordinate);` |
| 57 | `void SHE_output_set_element_twin_info(void * sheff_output_file,     const int cluster_id, const int element_twin_id,     const int parent_element_id, const int * connectivity);` |
| 61 | `int SHE_output_init_float_node_data_bufferify(void * sheff_output_file,     char *data_label, int SHT_data_label_len,     const char *component_names, size_t SHT_component_names_size,     int SHT_component_names_len, const int n_components);` |
| 66 | `void SHE_output_set_float_node_data(void * sheff_output_file,     const int data_index, const int cluster_id, const int node_twin_id,     const double * data);` |
| 70 | `int SHE_output_init_int_node_data_bufferify(void * sheff_output_file,     char *data_label, int SHT_data_label_len,     const char *component_names, size_t SHT_component_names_size,     int SHT_component_names_len, const int n_components);` |
| 75 | `void SHE_output_set_int_node_data(void * sheff_output_file,     const int data_index, const int cluster_id, const int node_twin_id,     const int * data);` |
| 79 | `int SHE_output_init_float_element_data_bufferify(     void * sheff_output_file, char *data_label, int SHT_data_label_len,     const char *component_names, size_t SHT_component_names_size,     int SHT_component_names_len, const int n_components);` |
| 84 | `void SHE_output_set_float_element_data(void * sheff_output_file,     const int data_index, const int cluster_id,     const int element_twin_id, const double * data);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
