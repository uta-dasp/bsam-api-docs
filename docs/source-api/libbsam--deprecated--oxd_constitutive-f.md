# `source/libbsam/deprecated/oxd_Constitutive.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `922637c3a6ce139a1c95cf5cd4ec4e82d21927856974017b0f76dc45470ea060`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [OXD_CONSTITUTIVE](#routine-oxd_constitutive-10) | `external` | 10 |

<a id="routine-oxd_constitutive-10"></a>
## `OXD_CONSTITUTIVE`

Source: `source/libbsam/deprecated/oxd_Constitutive.f:10` through line 49. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OXD_CONSTITUTIVE(oxd_id, oxd_fun,oxd_Rfun)
```

**Purpose (source comment):** Calculate oxidation property approximation function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `oxd_id` | `INTEGER :: oxd_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `oxd_fun` | `REAL(8) :: oxd_fun` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `oxd_Rfun` | `REAL(8) :: oxd_Rfun` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `constants_m`, `input_m`, `oxd_m`.
