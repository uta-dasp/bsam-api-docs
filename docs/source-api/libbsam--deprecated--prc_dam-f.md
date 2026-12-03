# `source/libbsam/deprecated/prc_dam.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `acdebfa12f74428116e9ea4556e7a7c4ae5606b7749a5158f17cb1101e1ac5ac`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [PRC_DAM](#routine-prc_dam-13) | `external` | 13 |

<a id="routine-prc_dam-13"></a>
## `PRC_DAM`

Source: `source/libbsam/deprecated/prc_dam.f:13` through line 199. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE PRC_DAM(istep, process_id,     XLS,ADJ,SDER,POI)
```

**Purpose (source comment):** Scan through clusters and define the ones with the highest damage CR

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `istep` | `INTEGER, INTENT(IN) :: istep` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_id` | `INTEGER, INTENT(IN) :: process_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SDER` | `REAL(8) :: SDER(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `POI` | `REAL(8) :: POI(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `damage_m`, `file_io_m`, `global_array_m`, `process_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeallocMem1D`, `DeallocMem2D`, `IBN_RC1`, `LSR_CPO`, `LSR_DAM2`, `LSR_DCM`, `SET_IDE`, `STR_EVL`, `STR_EVL2`, `STR_ORG`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
