# `source/libbsam/out_sheff.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `9991ededb6427269548f932c21f15f59e6045713e8761c3e5232837ec1418403`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [out_sheff](#routine-out_sheff-28) | `external` | 28 |

<a id="routine-out_sheff-28"></a>
## `out_sheff`

Source: `source/libbsam/out_sheff.f90:28` through line 772. Scope: `external`. Kind: subroutine.

```fortran
subroutine out_sheff(boundary_id, ncluster, cluster_list, ksyst, type60, oformat)
```

**Purpose (source comment):** TODO update this docstring

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | May have to revisit a bit an the future. |
| `ncluster` | `integer :: ncluster` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_list` | `integer :: cluster_list(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | output coordinate sysytem |
| `type60` | `integer :: type60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | May have to revisit a bit an the future. |
| `oformat` | `character(LEN=80) :: oformat` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `class_string`, `crack_m`, `fe_element_library`, `fe_module`, `file_io_m`, `iso_c_binding`, `sheff_output_mod`.

Direct `CALL` targets: `end_init_cluster`, `fe_build_node_twin_results`, `finalize_output`, `GetElementSize`, `init_cluster`, `set_element_twin_info`, `set_float_node_data`, `set_int_node_data`, `set_node_twin_info`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
