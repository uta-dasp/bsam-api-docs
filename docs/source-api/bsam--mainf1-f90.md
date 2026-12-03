# `source/bsam/mainf1.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `032cc364581f271a473e61a3c51b8c3efe71dc98467c08135303de1e2cb4fdce`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [BSAM](#routine-bsam-19) | `external` | 19 |

<a id="routine-bsam-19"></a>
## `BSAM`

Source: `source/bsam/mainf1.f90:19` through line 143. Scope: `external`. Kind: program.

```fortran
program BSAM
```

**Purpose (source comment):** Main BSAM program

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `boundary_m`, `file_io_m`, `input_m`, `moisture_m`, `mpi_util`, `time_m`.

Direct `CALL` targets: `CON_INI`, `CRK_INI`, `FAI_INI`, `IAP_INI`, `IBN_DIS`, `IBN_INI`, `INP_INI`, `MAT_INI`, `MOI_INI`, `mpi_broadcast`, `mpi_sync`, `mpi_util_start`, `mpi_util_stop`, `SOLVE_INI`, `STAT_DIST_INI`, `TABLE_INI`, `timing`, `UFUNCTION_INI`, `USF_INI`, `VARNAM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
