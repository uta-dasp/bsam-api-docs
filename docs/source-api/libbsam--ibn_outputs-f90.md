# `source/libbsam/ibn_outputs.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `fa5a61189b1218be4bfb2c8c8e6422159ae672ca8210a3fd0bc5a571cfbbc083`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ibn_output](#routine-ibn_output-9) | `external` | 9 |

<a id="routine-ibn_output-9"></a>
## `ibn_output`

Source: `source/libbsam/ibn_outputs.f90:9` through line 410. Scope: `external`. Kind: subroutine.

```fortran
subroutine ibn_output(boundary_id, type60)
```

**Purpose (source comment):** Control output routines

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(in) :: boundary_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `type60` | `integer, intent(in) :: type60` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `constit_m`, `fe_input`, `fe_module`, `file_io_m`, `output_m`, `sys`.

Direct `CALL` targets: `cfv_calculation`, `FE_avg_traction`, `fe_build_nodal_results`, `fe_c3d8_reaction`, `fe_failure_cfv`, `fe_Find_NSET_label`, `fe_sum_loads`, `fe_vol_avg`, `IBN_MIC_out`, `IBN_PEN_his_out`, `mat_strng`, `out_datafile`, `shell_cmd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
