# `source/libbsam/deprecated/str_cluster_side.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `9622de7436231062560d87a5387ca8d1c8de93ac0f29ea1e986b2cbe9e8be5ba`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_CLUSTER_SIDE](#routine-str_cluster_side-11) | `external` | 11 |

<a id="routine-str_cluster_side-11"></a>
## `STR_CLUSTER_SIDE`

Source: `source/libbsam/deprecated/str_cluster_side.f:11` through line 60. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_CLUSTER_SIDE(structure_id, cluster,                                  cluster_side)
```

**Purpose (source comment):** Find and fill side connection vector for cluster type 2

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `INTEGER, INTENT(IN) :: structure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster` | `INTEGER, INTENT(IN) :: cluster` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_side` | `INTEGER, INTENT(OUT) :: cluster_side(6,2)` | `OUT` | `(6,2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `set_m`, `str_con_m`, `structure_m`.

Direct `CALL` targets: `STR_CON`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
