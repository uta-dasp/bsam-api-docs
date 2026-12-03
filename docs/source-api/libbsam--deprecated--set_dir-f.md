# `source/libbsam/deprecated/set_dir.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `f57facc9e0a5a4f9e325669c9ff0764370421fee77f3a265050e3ec5a600ea01`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SET_DIR](#routine-set_dir-10) | `external` | 10 |

<a id="routine-set_dir-10"></a>
## `SET_DIR`

Source: `source/libbsam/deprecated/set_dir.f:10` through line 31. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SET_DIR(set_id,which_cluster,                        cluster_type )
```

**Purpose (source comment):** Defines cluster ID by cluster Num in the set

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `set_id` | `INTEGER, INTENT(IN) :: set_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `which_cluster` | `INTEGER, INTENT(IN) :: which_cluster` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_type` | `INTEGER :: cluster_type` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `cluster_m`.

Direct `CALL` targets: `GEO_DIR`, `SET_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
