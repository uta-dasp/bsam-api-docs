# `source/libbsam/ibn_connections.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `ae4a57371fcd43162ae3f3deb52df11c91336fdc4061ed54e287d00f76cb8c8e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ibn_connections](#routine-ibn_connections-9) | `external` | 9 |

<a id="routine-ibn_connections-9"></a>
## `ibn_connections`

Source: `source/libbsam/ibn_connections.f90:9` through line 83. Scope: `external`. Kind: subroutine.

```fortran
subroutine ibn_connections(boundary_id,type60)
```

**Purpose (source comment):** Control connection routines

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `Integer, intent(in) :: boundary_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | service |

Direct `USE` dependencies: `boundary_m`, `connections_m`, `file_io_m`, `sys`.

Direct `CALL` targets: `connect_m2_sheff`, `connect_m2_vtms_omp`, `connect_nodal`, `contact_surf_sheff`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
