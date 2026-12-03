# `source/libbsam/deprecated/set_msh.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `838f7a94ff20e2345515de79caf4acfcee3cf11bbfa4f61e6662b9fc8878c62e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SET_MSH](#routine-set_msh-11) | `external` | 11 |

<a id="routine-set_msh-11"></a>
## `SET_MSH`

Source: `source/libbsam/deprecated/set_msh.f:11` through line 31. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SET_MSH(plane_id,set_id,which_cluster,index,     DNOD)
```

**Purpose (source comment):** Builds some sort of mesh

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `plane_id` | `INTEGER, INTENT(IN) :: plane_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `set_id` | `INTEGER, INTENT(IN) :: set_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `which_cluster` | `INTEGER, INTENT(IN) :: which_cluster` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `index` | `INTEGER, INTENT(IN) :: index` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `LSR_MSH`, `SET_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
