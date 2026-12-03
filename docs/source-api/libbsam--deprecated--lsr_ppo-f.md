# `source/libbsam/deprecated/lsr_ppo.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `777b2263528dad31e3635bf4569ebe43a6ee0d3797b6b75c69092ace719e5269`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_PPO](#routine-lsr_ppo-43) | `external` | 43 |

<a id="routine-lsr_ppo-43"></a>
## `LSR_PPO`

Source: `source/libbsam/deprecated/lsr_ppo.f:43` through line 249. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_PPO(output_id,cluster_id,     numnp,POI)
```

**Purpose (source comment):** Save POI array (x,y,z) for PATRAN output points

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER, INTENT(IN) :: output_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `numnp` | `INTEGER, INTENT(OUT) :: numnp` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of (local) nodal points, modified with the precision @bv{pr} (typically @bv{npx}*@bv{npy}*@bv{npz}) |
| `POI` | `REAL(8), iNTENT(OUT) :: POI(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Stores the (local) nodal points with precision modification |

Direct `USE` dependencies: `cluster_m`, `constit_m`, `geometry_m`, `output_m`.

Direct `CALL` targets: `MDL_NOD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
