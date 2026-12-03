# `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `97cdc801ced5a1d053b7ee09b38992436a4cd469ec98e7adaa01a3d103204a7a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [parse_options](#routine-parse_options-26) | `solvers::detail` | 26 |
| [opts_array_to_map](#routine-opts_array_to_map-47) | `solvers::detail` | 47 |
| [solve_mkl](#routine-solve_mkl-62) | `solvers::detail` | 62 |
| [solve_petsc](#routine-solve_petsc-183) | `solvers::detail` | 183 |
| [solve](#routine-solve-367) | `solvers` | 367 |
| [solve_non_root](#routine-solve_non_root-479) | `solvers` | 479 |

<a id="routine-parse_options-26"></a>
## `parse_options`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp:26` through line 44. Scope: `solvers::detail`. Kind: C++ function/method.

```cpp
std::vector<std::string> parse_options(std::string opts_str)
```

**Purpose (curated from implementation):** Remove quote characters, tokenize an option string, and join subsequent value tokens to the most recent token beginning with a hyphen. A value before any option triggers an assertion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `opts_str` | `std::string opts_str` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input backend/debug option command string; modified by value within this function. (curated from implementation at the stated source location) |

Return type: `std::vector<std::string>`.

<a id="routine-opts_array_to_map-47"></a>
## `opts_array_to_map`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp:47` through line 59. Scope: `solvers::detail`. Kind: C++ function/method.

```cpp
std::unordered_map<std::string, std::string> opts_array_to_map(
  const std::vector<std::string>& opts_list)
```

**Purpose (curated from implementation):** Split each option entry at its first space and map option key to its remaining value substring; duplicate keys overwrite earlier values.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `opts_list` | `const std::vector<std::string>& opts_list` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | List of option-plus-value strings returned by parse_options; value substrings retain the separating space. (curated from implementation at the stated source location) |

Return type: `std::unordered_map<std::string, std::string>`.

<a id="routine-solve_mkl-62"></a>
## `solve_mkl`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp:62` through line 179. Scope: `solvers::detail`. Kind: C++ function/method.

```cpp
void solve_mkl(const std::string& solver_opt,
               const std::string& pc_opt,
               const double& rel_tolerance,
               const int& max_iterations,
               const std::unordered_map<std::string, std::string>& debug_opts_map,
               const int n_rows,
               const int* csr_row_start_indices,
               const int* csr_col_indices,
               const double* csr_coefficients,
               const double* rhs_vector,
               std::vector<double>& solution_vector)
```

**Purpose (inferred):** Solve mkl (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `solver_opt` | `const std::string& solver_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `pc_opt` | `const std::string& pc_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rel_tolerance` | `const double& rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int& max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `debug_opts_map` | `const std::unordered_map<std::string, std::string>& debug_opts_map` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `n_rows` | `const int n_rows` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_row_start_indices` | `const int* csr_row_start_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_col_indices` | `const int* csr_col_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_coefficients` | `const double* csr_coefficients` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rhs_vector` | `const double* rhs_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solution_vector` | `std::vector<double>& solution_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-solve_petsc-183"></a>
## `solve_petsc`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp:183` through line 363. Scope: `solvers::detail`. Kind: C++ function/method.

```cpp
void solve_petsc(const std::string& solver_opt,
                 const std::string& pc_opt,
                 const double& rel_tolerance,
                 const int& max_iterations,
                 const std::string& petsc_opts,
                 const std::unordered_map<std::string, std::string>& debug_opts_map,
                 const int n_rows,
                 const int* csr_row_start_indices,
                 const int* csr_col_indices,
                 const double* csr_coefficients,
                 const double* rhs_vector,
                 std::vector<double>& solution_vector)
```

**Purpose (inferred):** Solve petsc (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `solver_opt` | `const std::string& solver_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `pc_opt` | `const std::string& pc_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rel_tolerance` | `const double& rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int& max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `petsc_opts` | `const std::string& petsc_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `debug_opts_map` | `const std::unordered_map<std::string, std::string>& debug_opts_map` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `n_rows` | `const int n_rows` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_row_start_indices` | `const int* csr_row_start_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_col_indices` | `const int* csr_col_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_coefficients` | `const double* csr_coefficients` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rhs_vector` | `const double* rhs_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solution_vector` | `std::vector<double>& solution_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-solve-367"></a>
## `solve`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp:367` through line 477. Scope: `solvers`. Kind: C++ function/method.

```cpp
void solve(const std::string& backend,
           const std::string& solver,
           const std::string& pc,
           const double& rel_tolerance,
           const int& max_iterations,
           const std::string& petsc_opts,
           const std::string& debug_opts,
           const int n_rows,
           const int* csr_row_start_indices,
           const int* csr_col_indices,
           const double* csr_coefficients,
           const double* rhs_vector,
           std::vector<double>& solution_vector)
```

**Purpose (inferred):** Solve  (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `const std::string& backend` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solver` | `const std::string& solver` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `pc` | `const std::string& pc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rel_tolerance` | `const double& rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int& max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `petsc_opts` | `const std::string& petsc_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `debug_opts` | `const std::string& debug_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `n_rows` | `const int n_rows` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_row_start_indices` | `const int* csr_row_start_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_col_indices` | `const int* csr_col_indices` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `csr_coefficients` | `const double* csr_coefficients` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rhs_vector` | `const double* rhs_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solution_vector` | `std::vector<double>& solution_vector` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-solve_non_root-479"></a>
## `solve_non_root`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp:479` through line 509. Scope: `solvers`. Kind: C++ function/method.

```cpp
void solve_non_root(const std::string& backend,
                    const std::string& solver,
                    const std::string& pc,
                    const double& rel_tolerance,
                    const int& max_iterations,
                    const std::string& petsc_opts,
                    const std::string& debug_opts)
```

**Purpose (inferred):** Solve non root (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `backend` | `const std::string& backend` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `solver` | `const std::string& solver` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `pc` | `const std::string& pc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `rel_tolerance` | `const double& rel_tolerance` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `max_iterations` | `const int& max_iterations` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `petsc_opts` | `const std::string& petsc_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `debug_opts` | `const std::string& debug_opts` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
