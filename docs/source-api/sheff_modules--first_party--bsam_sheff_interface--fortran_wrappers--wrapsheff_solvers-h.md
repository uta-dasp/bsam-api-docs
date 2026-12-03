# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `21f918da56866480530da137a7155ee22a495902df35753fd4fb59fc36cf761e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 24 | `void SHE_solvers_solve_bufferify(char *backend, int SHT_backend_len,     char *solver, int SHT_solver_len, char *pc, int SHT_pc_len,     const double * rel_tolerance, const int * max_iterations,     char *petsc_opts, int SHT_petsc_opts_len, char *debug_opts,     int SHT_debug_opts_len, const int n_rows,     const int * csr_row_start_indices, const int * csr_col_indices,     const double * csr_coefficients, const double * rhs_vector,     SHE_SHROUD_array *SHT_solution_vector_cdesc);` |
| 33 | `void SHE_solvers_solve_non_root(const char * backend,     const char * solver, const char * pc, const double * rel_tolerance,     const int * max_iterations, const char * petsc_opts,     const char * debug_opts);` |
| 38 | `void SHE_solvers_solve_non_root_bufferify(char *backend,     int SHT_backend_len, char *solver, int SHT_solver_len, char *pc,     int SHT_pc_len, const double * rel_tolerance,     const int * max_iterations, char *petsc_opts,     int SHT_petsc_opts_len, char *debug_opts, int SHT_debug_opts_len);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
