# `source/libbsam/license.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7a94add8c95490e887e7902151fa2593f83a51bdfba014d35160e43715f14bc4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LICENSE](#routine-license-15) | `external` | 15 |

<a id="routine-license-15"></a>
## `LICENSE`

Source: `source/libbsam/license.f90:15` through line 63. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LICENSE(license_key)
```

**Purpose (source comment):** Obtain and check license

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `license_key` | `Character(80) :: license_key` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `CHECKLICENSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
