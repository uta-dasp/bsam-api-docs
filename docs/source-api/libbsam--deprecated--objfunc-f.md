# `source/libbsam/deprecated/objfunc.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `6330dca96e314a9b33140f63ea0c9baaecfa8bb0676415baaa99c7f687a787cd`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ObjFunc](#routine-objfunc-13) | `external` | 13 |

<a id="routine-objfunc-13"></a>
## `ObjFunc`

Source: `source/libbsam/deprecated/objfunc.f:13` through line 40. Scope: `external`. Kind: function.

```fortran
DOUBLE PRECISION FUNCTION ObjFunc(user_func_id, xloc, s)
```

**Purpose (source comment):** Calculate value and derivative of an Objective Function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_id` | `INTEGER :: user_func_id(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xloc` | `REAL(8) :: xloc(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `s` | `REAL(8) :: s` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `ObjFunc`. Declaration: `DOUBLE PRECISION from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `spline_fit_m`.

Direct `CALL` targets: `USF_SPL_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
