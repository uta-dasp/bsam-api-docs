# `source/libbsam/ibn_load_icrement.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7444e96033e709aec3ed5fe7b933fcefbf2c201c5446e1cd78d8cb63630cd3ca`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ibn_load_type_increment](#routine-ibn_load_type_increment-22) | `external` | 22 |

<a id="routine-ibn_load_type_increment-22"></a>
## `ibn_load_type_increment`

Source: `source/libbsam/ibn_load_icrement.f90:22` through line 126. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE ibn_load_type_increment(boundary_id, type60, ldstage, stage_step_load_increment, Cur_t_incr, min_time, initial_cycle)
```

**Purpose (source comment):** Implements loading

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | type60- is the global load step value from beginning (not nec. 1) |
| `type60` | `INTEGER, INTENT(IN) :: type60` | `IN` | `scalar / see type` | required / not marked OPTIONAL | type60- is the global load step value from beginning (not nec. 1) |
| `ldstage` | `INTEGER, INTENT(out) :: ldstage` | `out` | `scalar / see type` | required / not marked OPTIONAL | load stage      |
| `stage_step_load_increment` | `real(8), intent(out) :: stage_step_load_increment` | `out` | `scalar / see type` | required / not marked OPTIONAL | GS |
| `Cur_t_incr` | `real(8), intent(out) :: Cur_t_incr` | `out` | `scalar / see type` | required / not marked OPTIONAL | GS |
| `min_time` | `real(8), intent(out) :: min_time` | `out` | `scalar / see type` | required / not marked OPTIONAL | GS |
| `initial_cycle` | `real(8), intent(out) :: initial_cycle` | `out` | `scalar / see type` | required / not marked OPTIONAL | GS |

Direct `USE` dependencies: `boundary_m`, `iterload_m`.
