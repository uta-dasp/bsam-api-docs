# `source/libbsam/connect_nodal.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `0c6e70c282817040290dd0b5ce576ecbbbede479f8fd32cfa2eed2c781b069ce`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [connect_nodal](#routine-connect_nodal-6) | `external` | 6 |

<a id="routine-connect_nodal-6"></a>
## `connect_nodal`

Source: `source/libbsam/connect_nodal.f90:6` through line 128. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE connect_nodal(boundary_id,connection)
```

**Purpose (source comment):** Implments previous 888 type nodal connection functionality

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `connection` | `Type(connection_nodal) :: connection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `connections_m`, `fe_module`, `file_io_m`.

Direct `CALL` targets: `delete`, `fe_selection_to_doflist`, `JUNC`, `Pause`, `TRANS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
