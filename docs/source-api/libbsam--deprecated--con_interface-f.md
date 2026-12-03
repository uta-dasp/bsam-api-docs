# `source/libbsam/deprecated/con_interface.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `cbd8b031df98a9d49f97adf389f2b11595b1d66eaf5e7a1deba3a6e985a592bb`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_INTERFACE](#routine-con_interface-13) | `external` | 13 |

<a id="routine-con_interface-13"></a>
## `CON_INTERFACE`

Source: `source/libbsam/deprecated/con_interface.f:13` through line 78. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_INTERFACE(constit_id,                             is_it_a_crack,                             coefficient, displacement_tolerance)
```

**Purpose (source comment):** INTERFACE T2_ cluster paramaters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `constit_id` | `INTEGER, INTENT(IN) :: constit_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `is_it_a_crack` | `INTEGER :: is_it_a_crack` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `coefficient` | `REAL(8), INTENT(OUT) :: coefficient` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `displacement_tolerance` | `REAL(8), INTENT(OUT) :: displacement_tolerance` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `constit_m`, `material_m`.

Direct `CALL` targets: `MAT_strng`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
