# `source/libbsam/deprecated/ibn_loa.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `e154ff7af435ce618fcaac4048cd954f1b98c644d7fba5a8050d5b9832f1343b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_LOAD](#routine-ibn_load-50) | `external` | 50 |

<a id="routine-ibn_load-50"></a>
## `IBN_LOAD`

Source: `source/libbsam/deprecated/ibn_loa.f:50` through line 293. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_LOAD(boundary_id,     DLOAD,DNOD,     bc60time,bc60id,ntype60)
```

**Purpose (source comment):** Create loading vector with prescribed stress b.c.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DLOAD` | `REAL(8), INTENT(OUT) :: DLOAD(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Stress BC vector |
| `DNOD` | `REAL(8), INTENT(OUT) :: DNOD(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Displacement BC vector |
| `bc60time` | `INTEGER :: bc60time` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | GS |
| `bc60id` | `INTEGER :: bc60id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | GS |
| `ntype60` | `INTEGER :: ntype60` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | \n |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `FE_module`, `global_array_m`, `process_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `deAllocMem1D`, `DeAllocSMat`, `fe_selection_to_coordint`, `fe_selection_to_doflist`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
