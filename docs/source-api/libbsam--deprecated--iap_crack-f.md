# `source/libbsam/deprecated/iap_crack.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7c2da593c959fd9a2f7eea37b147cab089ba4e155a48e04cd20bc8fb7082706b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_CRACK](#routine-iap_crack-11) | `external` | 11 |

<a id="routine-iap_crack-11"></a>
## `IAP_CRACK`

Source: `source/libbsam/deprecated/iap_crack.f:11` through line 83. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_CRACK(approx_id)
```

**Purpose (source comment):** Writes map of step function coefficients

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER :: approx_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`.
