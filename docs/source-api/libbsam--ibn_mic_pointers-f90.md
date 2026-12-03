# `source/libbsam/ibn_mic_pointers.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `888079c8a3367481b458cbfa2f32cdbe844737286c7bb37ab559dcb58bbd315b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ibn_mic_pointers](#routine-ibn_mic_pointers-30) | `external` | 30 |

<a id="routine-ibn_mic_pointers-30"></a>
## `ibn_mic_pointers`

Source: `source/libbsam/ibn_mic_pointers.f90:30` through line 216. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE ibn_mic_pointers(boundary_id)
```

**Purpose (source comment):** Extract pointers for MIC cohesive law computation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `crack_m`, `global_array_m`, `iap_mic_pointers_m`, `iterload_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `ADD_ON_SPRS`, `AllocMem1D`, `AllocMem2D`, `Beq`, `DEAllocMem2D`, `DeAllocSMat`, `iap_mic_pointers`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
