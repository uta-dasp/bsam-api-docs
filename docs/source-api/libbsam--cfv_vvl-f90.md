# `source/libbsam/cfv_vvl.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `d341bafad22af9feddc30bf962ced412d57b93294384128653701f5c66010b84`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CFV_VVL](#routine-cfv_vvl-10) | `external` | 10 |

<a id="routine-cfv_vvl-10"></a>
## `CFV_VVL`

Source: `source/libbsam/cfv_vvl.f90:10` through line 38. Scope: `external`. Kind: function.

```fortran
DOUBLE PRECISION FUNCTION CFV_VVL(q,llev,vvl)
```

**Purpose (source comment):** Interpolates the volume function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `q` | `REAL(8) :: q` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `llev` | `INTEGER :: llev` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `vvl` | `REAL(8) :: vvl(llev+1)` | `not declared` | `(llev+1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `CFV_VVL`. Declaration: `DOUBLE PRECISION from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `sys`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
