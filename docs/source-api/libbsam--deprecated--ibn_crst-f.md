# `source/libbsam/deprecated/ibn_crst.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7820ba34537b3c87311156ee695df524a5250b4d645f1c2151bf2201b9aa8794`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_CRST](#routine-ibn_crst-32) | `external` | 32 |

<a id="routine-ibn_crst-32"></a>
## `IBN_CRST`

Source: `source/libbsam/deprecated/ibn_crst.f:32` through line 67. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_CRST(contact_map,     nuw , ics, jcs,     neq ,iccs,jccs)
```

**Purpose (source comment):** Change B.C.M. according to contact zone specification

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `contact_map` | `INTEGER, INTENT(IN) :: contact_map(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nuw` | `INTEGER, INTENT(IN) :: nuw` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ics` | `INTEGER, INTENT(IN) :: ics(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jcs` | `INTEGER, INTENT(IN) :: jcs(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `neq` | `INTEGER, INTENT(OUT) :: neq` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iccs` | `INTEGER, INTENT(OUT) :: iccs(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `jccs` | `INTEGER, INTENT(OUT) :: jccs(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `global_array_m`.

Direct `CALL` targets: `DELETE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
