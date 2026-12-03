# `source/libbsam/deprecated/out_special.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `02b4dec642a885da602393b8abf475d33e825874152c4b40899fc109d1331e6f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [OUT_SPACIAL](#routine-out_spacial-12) | `external` | 12 |

<a id="routine-out_spacial-12"></a>
## `OUT_SPACIAL`

Source: `source/libbsam/deprecated/out_special.f:12` through line 71. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OUT_SPACIAL(output_id )
```

**Purpose (source comment):** Provide failure criteria output

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER, INTENT(IN) :: output_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `cluster_m`, `file_io_m`, `global_array_m`, `mat_failure`, `mat_stiffness`, `material_m`, `output_m`, `process_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `INP_BEGIN`, `INP_END`, `MAT_FAI`, `mat_stf_init`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
