# `source/libbsam/deprecated/lsr_rev.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `3d6825ba9c5caf0eb34c3fa7112e7af242cdfcc4568017045974ba757150f539`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_REV](#routine-lsr_rev-10) | `external` | 10 |

<a id="routine-lsr_rev-10"></a>
## `LSR_REV`

Source: `source/libbsam/deprecated/lsr_rev.f:10` through line 43. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_REV(cluster_id,x_0,     numnp,POI)
```

**Purpose (source comment):** Reverse x,y,z, to local coordinates

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `x_0` | `REAL(8) :: x_0(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numnp` | `INTEGER, INTENT(IN) :: numnp` | `IN` | `scalar / see type` | required / not marked OPTIONAL | numnp: number of nodal points |
| `POI` | `REAL(8) :: POI(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `cluster_m`, `geometry_m`.

Direct `CALL` targets: `GEO_REV`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
