# `source/libbsam/moisture.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `26929309be095445bf073f3925c63a5a18aaee975955b51f79afd4b682ae6220`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [moi_ini](#routine-moi_ini-37) | `moisture_m` | 37 |
| [process_moisture_input](#routine-process_moisture_input-129) | `moisture_m` | 129 |
| [finalize_moisture_environment](#routine-finalize_moisture_environment-181) | `moisture_m` | 181 |
| [run_moisture_program](#routine-run_moisture_program-275) | `moisture_m` | 275 |
| [read_nodal_moisture_distribution](#routine-read_nodal_moisture_distribution-341) | `moisture_m` | 341 |
| [apply_moisture_distribution_to_nodes](#routine-apply_moisture_distribution_to_nodes-469) | `moisture_m` | 469 |

<a id="routine-moi_ini-37"></a>
## `moi_ini`

Source: `source/libbsam/moisture.f90:37` through line 126. Scope: `moisture_m`. Kind: subroutine.

```fortran
subroutine moi_ini(input_id)
```

**Purpose (source comment):** routine for getting moisture block from input file and processing its contents line by line

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `integer, intent(in) :: input_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `finalize_moisture_environment`, `inp_block`, `moisture_block%append`, `moisture_block%clean`, `process_moisture_input`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-process_moisture_input-129"></a>
## `process_moisture_input`

Source: `source/libbsam/moisture.f90:129` through line 173. Scope: `moisture_m`. Kind: subroutine.

```fortran
subroutine process_moisture_input(key, val)
```

**Purpose (source comment):** routine for applying input data to module parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `key` | `type(string), intent(in) :: key` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `type(string), intent(in) :: val` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-finalize_moisture_environment-181"></a>
## `finalize_moisture_environment`

Source: `source/libbsam/moisture.f90:181` through line 272. Scope: `moisture_m`. Kind: subroutine.

```fortran
subroutine finalize_moisture_environment()
```

**Purpose (source comment):** Finalize moisture analysis environment by in the PATH or in this directory

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `file_io_m`, `sys`.

Direct `CALL` targets: `shell_cmd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-run_moisture_program-275"></a>
## `run_moisture_program`

Source: `source/libbsam/moisture.f90:275` through line 338. Scope: `moisture_m`. Kind: subroutine.

```fortran
subroutine run_moisture_program(vtk_file)
```

**Purpose (source comment):** Run moisture analysis

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `vtk_file` | `character(*), intent(in) :: vtk_file` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`, `sys`.

Direct `CALL` targets: `shell_cmd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-read_nodal_moisture_distribution-341"></a>
## `read_nodal_moisture_distribution`

Source: `source/libbsam/moisture.f90:341` through line 466. Scope: `moisture_m`. Kind: subroutine.

```fortran
subroutine read_nodal_moisture_distribution()
```

**Purpose (source comment):** read the moisture analysis output

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `sys`.

Direct `CALL` targets: `line%clean`, `mdsim_out_file%read_file`, `mdsim_pam_file%read_file`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-apply_moisture_distribution_to_nodes-469"></a>
## `apply_moisture_distribution_to_nodes`

Source: `source/libbsam/moisture.f90:469` through line 497. Scope: `moisture_m`. Kind: subroutine.

```fortran
subroutine apply_moisture_distribution_to_nodes(structure_id, ncluster, cluster_list)
```

**Purpose (source comment):** go thru the nodes of each cluster (does not include twins) and update the moisture concentration

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `integer, intent(in) :: structure_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncluster` | `integer :: ncluster` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_list` | `integer :: cluster_list(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `fe_types`.
