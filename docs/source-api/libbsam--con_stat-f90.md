# `source/libbsam/con_stat.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `a473624a077063519a00630a7b1fc0a4af14b02455851b7e48e482835232a342`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_stat](#routine-con_stat-23) | `external` | 23 |

<a id="routine-con_stat-23"></a>
## `CON_stat`

Source: `source/libbsam/con_stat.f90:23` through line 113. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_stat(constit_id,integration_points)
```

**Purpose (source comment):** Assign values for statistical material characterization

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `constit_id` | `INTEGER, INTENT(IN) :: constit_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `integration_points` | `INTEGER, INTENT(IN) :: integration_points` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of integration points ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `constit_m`, `material_m`, `process_m`.
