# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `8b1c8161fb676925c3e5248cdcfbf3c5610c3cfe1c79c567524c498fa4cad04f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ShroudLenTrim](#routine-shroudlentrim-18) | `external` | 18 |
| [SHE_solvers_solve_bufferify](#routine-she_solvers_solve_bufferify-33) | `external` | 33 |
| [SHE_solvers_solve_non_root](#routine-she_solvers_solve_non_root-70) | `external` | 70 |
| [SHE_solvers_solve_non_root_bufferify](#routine-she_solvers_solve_non_root_bufferify-87) | `external` | 87 |

<a id="routine-shroudlentrim-18"></a>
## `ShroudLenTrim`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.cpp:18` through line 28. Scope: `external`. Kind: C++ function/method.

```cpp
static int ShroudLenTrim(const char *src, int nsrc)
```

**Purpose (source comment):** helper ShroudLenTrim Returns the length of character string src with length nsrc, ignoring any trailing blanks.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `src` | `const char *src` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `nsrc` | `int nsrc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `static int`.

<a id="routine-she_solvers_solve_bufferify-33"></a>
## `SHE_solvers_solve_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.cpp:33` through line 68. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_solvers_solve_bufferify(char *backend, int SHT_backend_len,
    char *solver, int SHT_solver_len, char *pc, int SHT_pc_len,
    const double * rel_tolerance, const int * max_iterations,
    char *petsc_opts, int SHT_petsc_opts_len, char *debug_opts,
    int SHT_debug_opts_len, const int n_rows,
    const int * csr_row_start_indices, const int * csr_col_indices,
    const double * csr_coefficients, const double * rhs_vector,
    SHE_SHROUD_array *SHT_solution_vector_cdesc)
```

**Purpose (source comment):** splicer begin namespace.solvers.C_definitions splicer end namespace.solvers.C_definitions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `char *backend` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_backend_len` | `int SHT_backend_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solver` | `char *solver` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_solver_len` | `int SHT_solver_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `pc` | `char *pc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_pc_len` | `int SHT_pc_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rel_tolerance` | `const double * rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int * max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `petsc_opts` | `char *petsc_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_petsc_opts_len` | `int SHT_petsc_opts_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `debug_opts` | `char *debug_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_debug_opts_len` | `int SHT_debug_opts_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `n_rows` | `const int n_rows` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_row_start_indices` | `const int * csr_row_start_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_col_indices` | `const int * csr_col_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_coefficients` | `const double * csr_coefficients` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rhs_vector` | `const double * rhs_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_solution_vector_cdesc` | `SHE_SHROUD_array *SHT_solution_vector_cdesc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-she_solvers_solve_non_root-70"></a>
## `SHE_solvers_solve_non_root`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.cpp:70` through line 85. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_solvers_solve_non_root(const char * backend,
    const char * solver, const char * pc, const double * rel_tolerance,
    const int * max_iterations, const char * petsc_opts,
    const char * debug_opts)
```

**Purpose (curated from implementation):** C interoperability adapter for solvers::solve_non_root. Invoke the solve non root operation in the solvers implementation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `const char * backend` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solver` | `const char * solver` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `pc` | `const char * pc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rel_tolerance` | `const double * rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int * max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `petsc_opts` | `const char * petsc_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `debug_opts` | `const char * debug_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-she_solvers_solve_non_root_bufferify-87"></a>
## `SHE_solvers_solve_non_root_bufferify`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.cpp:87` through line 107. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_solvers_solve_non_root_bufferify(char *backend,
    int SHT_backend_len, char *solver, int SHT_solver_len, char *pc,
    int SHT_pc_len, const double * rel_tolerance,
    const int * max_iterations, char *petsc_opts,
    int SHT_petsc_opts_len, char *debug_opts, int SHT_debug_opts_len)
```

**Purpose (curated from implementation):** C interoperability adapter for solvers::solve_non_root. Trim fixed-width strings and/or marshal vector outputs into Shroud descriptors as required by this signature. Invoke the solve non root operation in the solvers implementation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `char *backend` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_backend_len` | `int SHT_backend_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `solver` | `char *solver` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_solver_len` | `int SHT_solver_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `pc` | `char *pc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_pc_len` | `int SHT_pc_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `rel_tolerance` | `const double * rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int * max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `petsc_opts` | `char *petsc_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_petsc_opts_len` | `int SHT_petsc_opts_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |
| `debug_opts` | `char *debug_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `SHT_debug_opts_len` | `int SHT_debug_opts_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Fixed character-buffer width in bytes used to trim trailing blanks before constructing C++ strings. (curated from implementation at the stated source location) |

Return type: `void`.
