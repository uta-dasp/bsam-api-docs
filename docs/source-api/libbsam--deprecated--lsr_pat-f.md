# `source/libbsam/deprecated/lsr_pat.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `5be43ec64850d15a8bed05fd78c73b320fc9a26fa353c1e582539eb16a965cbc`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_PAT](#routine-lsr_pat-55) | `external` | 55 |

<a id="routine-lsr_pat-55"></a>
## `LSR_PAT`

Source: `source/libbsam/deprecated/lsr_pat.f:55` through line 312. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_PAT(output_id,cluster_id,icluster)
```

**Purpose (source comment):** Print PATRAN output

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER, INTENT(IN) :: output_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `icluster` | `INTEGER, INTENT(IN) :: icluster` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Index of the cluster with id @bp{cluster_id} |

Direct `USE` dependencies: `approx_m`, `cluster_m`, `constit_m`, `file_io_m`, `geometry_m`, `global_array_m`, `output_m`.

Direct `CALL` targets: `MDL_NOD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
