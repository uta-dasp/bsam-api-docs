# `source/libbsam/deprecated/lsr_dam2.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `79c193beeff5f468d7f95356cea6f868338193f8bb1e9121c37f7cc92828d1d9`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_DAM2](#routine-lsr_dam2-13) | `external` | 13 |

<a id="routine-lsr_dam2-13"></a>
## `LSR_DAM2`

Source: `source/libbsam/deprecated/lsr_dam2.f:13` through line 104. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_DAM2(cluster_id,DNOD,idam,temp,npoint,POI,     fcof,     XLS,ADJ,SDER)
```

**Purpose (source comment):** Evaluate strength ratio at center points of subdivisions for woven geometry

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8), INTENT(IN) :: DNOD(10)` | `IN` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idam` | `INTEGER, INTENT(IN) :: idam` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `temp` | `REAL(8), INTENT(IN) :: temp` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER, INTENT(IN) :: npoint` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `POI` | `REAL(8), INTENT(IN) :: POI(10)` | `IN` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fcof` | `REAL(8), INTENT(OUT) :: fcof(100)` | `OUT` | `(100)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SDER` | `REAL(8) :: SDER(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `cluster_m`, `constit_m`, `global_array_m`.

Direct `CALL` targets: `AllocMem2D`, `CON_FAI`, `DeallocMem2D`, `LSR_OUT2`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
