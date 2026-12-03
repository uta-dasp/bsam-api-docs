# `source/libbsam/deprecated/lsr_msh.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `eaf80e25db7451e8e759cd5e72136c8f335efb6b22528d6268eabda3044abfc4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_MSH](#routine-lsr_msh-11) | `external` | 11 |

<a id="routine-lsr_msh-11"></a>
## `LSR_MSH`

Source: `source/libbsam/deprecated/lsr_msh.f:11` through line 154. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_MSH(plane_id,cluster_id,which_cluster,INDEX,     DNOD)
```

**Purpose (source comment):** Create output mesh for parametric analysis display

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `plane_id` | `INTEGER, INTENT(IN) :: plane_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `which_cluster` | `INTEGER, INTENT(IN) :: which_cluster` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `INDEX` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `cluster_m`, `file_io_m`, `geometry_m`.

Direct `CALL` targets: `CON_MRK`, `GEO_DIR`, `MDL_NOD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
