# `source/libbsam/ibn_dis.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `88dccc509e6adddb525b234d29c9e466ac98b2bbd4ae34cf8b56068f7a94ffff`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_DIS](#routine-ibn_dis-119) | `external` | 119 |

<a id="routine-ibn_dis-119"></a>
## `IBN_DIS`

Source: `source/libbsam/ibn_dis.f90:119` through line 2346. Scope: `external`. Kind: subroutine.

```fortran
subroutine IBN_DIS(boundary_id)
```

**Purpose (source comment):** Create and solve system of equations

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(in) :: boundary_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Current BOUNDARY ID |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `crack_m`, `fe_utilities`, `file_io_m`, `global_array_m`, `iterload_m`, `material_m`, `mpi_util`, `output_m`, `process_m`, `sparse_matrix_m`, `sys`, `write_rc1_m`.

Direct `CALL` targets: `add_fnmtmp_step`, `AllocMem1D`, `cdm_var_update`, `crk_mic_insertion`, `DeallocMem1D`, `deAllocMem1D`, `DeAllocMem1D`, `DSIMQ`, `IBN_Bconditions`, `ibn_boundary_deallocate`, `ibn_connections`, `IBN_dof_setup`, `IBN_iter_stop`, `IBN_LOAD`, `ibn_load_type_increment`, `ibn_mic_pointers`, `IBN_NONLINEAR`, `ibn_output`, `IBN_PEN_DEALL`, `IBN_RC1`, `IBN_RC2`, `IBN_TRANSFORM`, `Init_temperature`, `MAT_V`, `mpi_broadcast`, `non_root_solvers`, `pause`, `PAUSE`, `root_solvers`, `SOLVER_SCHEDULE`, `Temperature_increment`, `TIMING`, `TRIMLT_NUM_PEN3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
