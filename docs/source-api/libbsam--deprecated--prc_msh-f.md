# `source/libbsam/deprecated/prc_msh.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `dc05da037c3db82c0a7cc2d40c18a934ef9cffdd8e1e4b2adee926082959f12f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [PRC_MSH](#routine-prc_msh-11) | `external` | 11 |

<a id="routine-prc_msh-11"></a>
## `PRC_MSH`

Source: `source/libbsam/deprecated/prc_msh.f:11` through line 76. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE PRC_MSH(process_id, plane_id,istep,     DNOD,     ICSS,JCSS,     ICCS,JCCS)
```

**Purpose (source comment):** Process mesh

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `process_id` | `INTEGER, INTENT(IN) :: process_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `plane_id` | `INTEGER, INTENT(IN) :: plane_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `istep` | `INTEGER, INTENT(IN) :: istep` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICSS` | `INTEGER :: ICSS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCSS` | `INTEGER :: JCSS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICCS` | `INTEGER :: ICCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCCS` | `INTEGER :: JCCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `file_io_m`, `process_m`.

Direct `CALL` targets: `STR_MSH`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
