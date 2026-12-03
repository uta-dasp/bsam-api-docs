# `source/libbsam/crk_mic_insertion.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `37f0faa23edaa624758ec62302bddb534f59ac53029cfd174c438fc41a9d75da`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [crk_mic_insertion](#routine-crk_mic_insertion-17) | `external` | 17 |

<a id="routine-crk_mic_insertion-17"></a>
## `crk_mic_insertion`

Source: `source/libbsam/crk_mic_insertion.f90:17` through line 209. Scope: `external`. Kind: subroutine.

```fortran
subroutine crk_mic_insertion(boundary_id,FAI_MAX)
```

**Purpose (source comment):** Performs MIC insertion. This function was previously performed through separate output option

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `FAI_MAX` | `REAL(8) :: FAI_MAX` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | max criterion to detect if there was a crack inserted an prevent fatigue extension   |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `constit_m`, `crack_m`, `failure_m`, `fe_module`, `fe_types`, `file_io_m`, `output_m`, `process_m`.

Direct `CALL` targets: `fe_build_element_results`, `fe_build_nodal_results`, `fe_crack_check`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
