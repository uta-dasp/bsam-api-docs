# `source/libbsam/inp_block.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `0e3492b2e8f1ccc11068d078da48d9b11e6ccb463a3f3e616c38d7ead32faffd`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [INP_BLOCK](#routine-inp_block-12) | `external` | 12 |

<a id="routine-inp_block-12"></a>
## `INP_BLOCK`

Source: `source/libbsam/inp_block.f90:12` through line 71. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INP_BLOCK(req,Block,rfl)
```

**Purpose (source comment):** Find an input block

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `req` | `INTEGER, INTENT(IN) :: req` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Block` | `CHARACTER(*), INTENT(IN) :: Block` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rfl` | `INTEGER, INTENT(inOUT) :: rfl` | `inOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`, `strings`, `sys`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
