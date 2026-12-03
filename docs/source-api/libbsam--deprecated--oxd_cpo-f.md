# `source/libbsam/deprecated/oxd_CPO.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `673c315388161074610355dbf6310d1eafa7d16349f3b317011997fcef9e7d69`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [OXD_SPC](#routine-oxd_spc-20) | `external` | 20 |

<a id="routine-oxd_spc-20"></a>
## `OXD_SPC`

Source: `source/libbsam/deprecated/oxd_CPO.f:20` through line 73. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OXD_SPC(crack_id, X_gl,CR_PO)
```

**Purpose (source comment):** Read cracks: origin, orientation, and length

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `crack_id` | `INTEGER :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `X_gl` | `REAL(8) :: X_gl(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `CR_PO` | `REAL(8) :: cr_po(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `cluster_m`, `constants_m`, `function_m`, `geometry_m`, `input_m`, `oxd_m`.
