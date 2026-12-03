# `source/libbsam/deprecated/coldot.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `aacdfdfef9bf960df1df2b6809af8e56daebfb6c6249d3cbf5915cca6dc4294d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [COLDOT](#routine-coldot-9) | `external` | 9 |

<a id="routine-coldot-9"></a>
## `COLDOT`

Source: `source/libbsam/deprecated/coldot.f:9` through line 29. Scope: `external`. Kind: function.

```fortran
FUNCTION COLDOT(a,b,n)
```

**Purpose (source comment):** Compute the dot product of vectors stored column-wise

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(8), INTENT(IN) :: a(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(8), INTENT(IN) :: b(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `INTEGER, INTENT(IN) :: n` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `COLDOT`. Declaration: `REAL(8) :: coldot`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
