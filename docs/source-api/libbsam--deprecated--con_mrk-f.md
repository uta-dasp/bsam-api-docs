# `source/libbsam/deprecated/con_mrk.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `d2b074c1b463260e08493ae8d172a525170b36ec9112ce5edda118b5c2a460e6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_MRK](#routine-con_mrk-11) | `external` | 11 |

<a id="routine-con_mrk-11"></a>
## `CON_MRK`

Source: `source/libbsam/deprecated/con_mrk.f:11` through line 30. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_MRK(constit_id,KL,     MARKER)
```

**Purpose (source comment):** But called by @ref lsr_msh

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `constit_id` | `INTEGER, INTENT(IN) :: constit_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `KL` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `MARKER` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `USE` dependencies: `constit_m`.

Direct `CALL` targets: `FAI_DGD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
