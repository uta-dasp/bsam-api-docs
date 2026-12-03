# `source/libbsam/deprecated/out_out.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `da9bced06ae61cc30e9e0321643332aa74937b1780613a6a7900aed09497d8ab`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [OUT_OUT](#routine-out_out-63) | `external` | 63 |

<a id="routine-out_out-63"></a>
## `OUT_OUT`

Source: `source/libbsam/deprecated/out_out.f:63` through line 724. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OUT_OUT( output_id, nalw, DNOD)
```

**Purpose (source comment):** Control output routines

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER, INTENT(IN) :: output_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nalw` | `INTEGER, INTENT(IN) :: nalw` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number for specific output. Routine only executed if @bp{nalw} == @bv{output_type} |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | \n |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `cluster_m`, `file_io_m`, `global_array_m`, `material_m`, `output_m`, `process_m`, `set_m`, `str_sle_m`, `structure_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeallocMem1D`, `DeAllocMem1D`, `DeAllocMem2D`, `DeallocMem2D`, `IBN_MKRG`, `INP_BEGIN`, `INP_END`, `OUT_HETMAT`, `OUT_MTLB`, `OUT_MTLB9`, `OUT_tecplot`, `out_vtk`, `pause`, `STR_OUT`, `STR_PAT`, `STR_SLE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
