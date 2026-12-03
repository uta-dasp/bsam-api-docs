# `source/libbsam/out_datafile.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `1e172e5223a0ba5e94cd5de8528318e7bbdc3ca7a9a6bff8047676e5273bcd55`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [out_datafile](#routine-out_datafile-30) | `external` | 30 |

<a id="routine-out_datafile-30"></a>
## `out_datafile`

Source: `source/libbsam/out_datafile.f90:30` through line 495. Scope: `external`. Kind: subroutine.

```fortran
subroutine out_datafile(boundary_id, ncluster, cluster_list,ksyst,type60,oformat)
```

**Purpose (source comment):** Print output for Tecplot

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | May have to revisit a bit an the future.  |
| `ncluster` | `integer :: ncluster` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_list` | `integer :: cluster_list(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | output coordinate sysytem |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | May have to revisit a bit an the future.  |
| `oformat` | `character(LEN=80) :: oformat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `fe_module`, `fe_output`, `file_io_m`, `mkl_service`, `moisture_m`, `strings`, `sys`.

Direct `CALL` targets: `apply_moisture_distribution_to_nodes`, `fe_build_nodal_results`, `get_date_time`, `may`, `out_sheff`, `read_nodal_moisture_distribution`, `run_moisture_program`, `shell_cmd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
