# `source/libbsam/deprecated/out_crk_sik.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `498d2f4f0a9546d6c011029597295428a1cbc9979b1e9b072a644355812652c3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [OUT_crk_sik](#routine-out_crk_sik-15) | `external` | 15 |

<a id="routine-out_crk_sik-15"></a>
## `OUT_crk_sik`

Source: `source/libbsam/deprecated/out_crk_sik.f:15` through line 92. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OUT_crk_sik(output_id)
```

**Purpose (source comment):** Provide Fortran output of the parameters for ERR calculation for sikorski

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `output_id` | `INTEGER :: output_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`, `output_m`.
