# `source/libbsam/deprecated/out_vtk.f90`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `12e951f2c8a5df7830e4fcd9383b12637cc5fbd750da7ce43e540b39afebcbaf`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [out_vtk](#routine-out_vtk-39) | `external` | 39 |

<a id="routine-out_vtk-39"></a>
## `out_vtk`

Source: `source/libbsam/deprecated/out_vtk.f90:39` through line 322. Scope: `external`. Kind: subroutine.

```fortran
subroutine out_vtk(structure_id, ncluster, cluster_list, type60)
```

**Purpose (source comment):** Print VTK output for ParaView/VisIt

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `integer, intent(in) :: structure_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncluster` | `integer, intent(in) :: ncluster` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_list` | `integer, intent(in) :: cluster_list(*)` | `in` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `type60` | `integer, intent(in) :: type60` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`, `moisture_m`, `strings`, `sys`.

Direct `CALL` targets: `apply_moisture_distribution_to_nodes`, `get_date_time`, `may`, `out_tecplot`, `read_nodal_moisture_distribution`, `run_moisture_program`, `shell_cmd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
