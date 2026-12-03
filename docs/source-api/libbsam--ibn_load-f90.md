# `source/libbsam/ibn_load.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `b80267dd27fbcb95921a9bd88d23086e90dd3f8b6760b847147afe0030ecf926`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_LOAD](#routine-ibn_load-50) | `external` | 50 |
| [Init_temperature](#routine-init_temperature-346) | `external` | 346 |
| [Temperature_increment](#routine-temperature_increment-389) | `external` | 389 |

<a id="routine-ibn_load-50"></a>
## `IBN_LOAD`

Source: `source/libbsam/ibn_load.f90:50` through line 344. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_LOAD(boundary_id,               DLOAD,DNOD,                               ldstage,stage_step_load_increment)
```

**Purpose (source comment):** Create loading vector with prescribed stress b.c.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DLOAD` | `REAL(8), INTENT(OUT) :: DLOAD(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Stress BC vector |
| `DNOD` | `REAL(8), INTENT(OUT) :: DNOD(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Displacement BC vector |
| `ldstage` | `INTEGER :: ldstage` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |
| `stage_step_load_increment` | `real(8) :: stage_step_load_increment` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `FE_module`, `process_m`.

Direct `CALL` targets: `DeAllocSMat`, `fe_selection_to_coordint`, `fe_selection_to_doflist`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_temperature-346"></a>
## `Init_temperature`

Source: `source/libbsam/ibn_load.f90:346` through line 387. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE Init_temperature(boundary_id,   nodal_temperature_current)
```

**Purpose (inferred):** Initialize temperature (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nodal_temperature_current` | `REAL(8) :: nodal_temperature_current` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `FE_module`, `fe_types`.

<a id="routine-temperature_increment-389"></a>
## `Temperature_increment`

Source: `source/libbsam/ibn_load.f90:389` through line 444. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE Temperature_increment(boundary_id,  reset,             nodal_temperature_prev,  nodal_temperature_current ,               ldstage,stage_step_load_increment)
```

**Purpose (curated from implementation):** Accumulate type 5 temperature boundary increments and assign the resulting uniform temperature to every node in the participating clusters.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Boundary collection ID. (curated from implementation at the stated source location) |
| `reset` | `logical :: reset` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | If true, reset current scalar to previous temperature before adding the increment for each temperature condition. (curated from implementation at the stated source location) |
| `nodal_temperature_prev` | `REAL(8) :: nodal_temperature_prev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Previously committed uniform temperature. (curated from implementation at the stated source location) |
| `nodal_temperature_current` | `REAL(8) :: nodal_temperature_current` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | In/out accumulated current uniform temperature. (curated from implementation at the stated source location) |
| `ldstage` | `integer :: ldstage` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Load-stage argument retained in signature; not used in shown body. (curated from implementation at the stated source location) |
| `stage_step_load_increment` | `REAL(8) :: stage_step_load_increment` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Load increment multiplying each active type 5 boundary value. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `boundary_m`, `FE_module`, `fe_types`.
