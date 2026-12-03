# `source/libbsam/deprecated/s00funct.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `789f0ce658f43947a568e92676c56a40b4788432b569d756ba723212100aa1ef`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DFLOAT](#routine-dfloat-12) | `external` | 12 |

<a id="routine-dfloat-12"></a>
## `DFLOAT`

Source: `source/libbsam/deprecated/s00funct.f:12` through line 15. Scope: `external`. Kind: function.

```fortran
DOUBLE PRECISION FUNCTION DFLOAT(j)
```

**Purpose (source comment):** definitions in @ref nrutil instead?

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `j` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Return: `DFLOAT`. Declaration: `DOUBLE PRECISION from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
