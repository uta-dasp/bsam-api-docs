# `source/libbsam/deprecated/set_fcc_Gcluster.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `a4a02304d5f454f9e7ee467b1c9fbe89f769e52a2ad2436d02141d2c6ecefece`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SET_FCC_Gcluster](#routine-set_fcc_gcluster-10) | `external` | 10 |

<a id="routine-set_fcc_gcluster-10"></a>
## `SET_FCC_Gcluster`

Source: `source/libbsam/deprecated/set_fcc_Gcluster.f:10` through line 76. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SET_FCC_Gcluster(set_id,deltaT,     dnod,     NFUN,XADJ,ADJNCY, rig_cl,cluster_therm,     XLS,ADJ)
```

**Purpose (source comment):** Construct global set connectivity matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `set_id` | `INTEGER, INTENT(IN) :: set_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `REAL(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFUN` | `INTEGER :: nfun` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8) :: rig_cl(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8) :: cluster_therm(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `global_array_m`, `set_m`.

Direct `CALL` targets: `LSR_Gcluster`, `SET_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
