# `source/libbsam/deprecated/lsr_dir.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `2b48786ee60439d5ed09da4949e032b4f1b60aa3e71f4ad1e5d25673b19755cc`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_DIR](#routine-lsr_dir-10) | `external` | 10 |

<a id="routine-lsr_dir-10"></a>
## `LSR_DIR`

Source: `source/libbsam/deprecated/lsr_dir.f:10` through line 27. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_DIR(cluster_id,                           cluster_type )
```

**Purpose (source comment):** Set geometry parameters for clusters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_type` | `INTEGER :: cluster_type` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `cluster_m`.

Direct `CALL` targets: `GEO_DIR`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
