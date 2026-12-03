# `source/libbsam/deprecated/lam_gen.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `21ecbd867b73331b845eb930a9ed15b3b910d12781741dee4751b9e6823016b4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LAM_GEN](#routine-lam_gen-12) | `external` | 12 |

<a id="routine-lam_gen-12"></a>
## `LAM_GEN`

Source: `source/libbsam/deprecated/lam_gen.f:12` through line 422. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LAM_GEN(laminate_id)
```

**Purpose (source comment):** Create a new structure-laminate based on basic structure

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `laminate_id` | `INTEGER :: laminate_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `cluster_m`, `file_io_m`, `laminate_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeAllocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
