# `sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Solvers.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `e0d98615577ed5008230860509a9657c161754068faaad7586b90c88cf740d3e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 11 | `void init_mpi();` |
| 17 | `void solve(const std::string& backend,            const std::string& solver,            const std::string& pc,            const double& rel_tolerance,            const int& max_iterations,            const std::string& petsc_opts,            const std::string& debug_opts,            const int n_rows,            const int* csr_row_start_indices,            const int* csr_col_indices,            const double* csr_coefficients,            const double* rhs_vector,            std::vector<double>& solution_vector);` |
| 32 | `void solve_non_root(const std::string& backend,                     const std::string& solver,                     const std::string& pc,                     const double& rel_tolerance,                     const int& max_iterations,                     const std::string& petsc_opts,                     const std::string& debug_opts);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
