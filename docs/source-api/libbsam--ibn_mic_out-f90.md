# `source/libbsam/ibn_MIC_out.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `328c04dfb877c62437b49f8b41182ba655a564beba79e898b72c2711a0f1ffb3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_MIC_out](#routine-ibn_mic_out-10) | `external` | 10 |

<a id="routine-ibn_mic_out-10"></a>
## `IBN_MIC_out`

Source: `source/libbsam/ibn_MIC_out.f90:10` through line 126. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_MIC_out(boundary_id,nm3, process_step)
```

**Purpose (source comment):** Computes nodal values for MIC damage for display

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nm3` | `INTEGER, INTENT(IN) :: nm3` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `sparse_matrix_m`, `sys`, `write_rc1_m`.

Direct `CALL` targets: `AllocMem1D`, `deAllocMem1D`, `DeAllocMem1D`, `IBN_RC2`, `Pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
