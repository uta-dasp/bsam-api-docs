# `source/libbsam/inp_star.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `d06b5a1df34b38c796a9fd79c5f474d80adee2aae61cd993765e8c485418233a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [INP_STAR](#routine-inp_star-12) | `external` | 12 |

<a id="routine-inp_star-12"></a>
## `INP_STAR`

Source: `source/libbsam/inp_star.f90:12` through line 30. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INP_STAR(Block,rfl)
```

**Purpose (source comment):** Identify and read optional input lines

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Block` | `CHARACTER(*), INTENT(IN) :: Block` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rfl` | `INTEGER, INTENT(OUT) :: rfl` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.
