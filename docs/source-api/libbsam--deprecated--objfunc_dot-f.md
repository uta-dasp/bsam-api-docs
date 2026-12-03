# `source/libbsam/deprecated/objfunc_dot.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `495c03d10a2298bef33f5f8e62055128319347c2aa59695037c6cc0ebcf8b938`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ObjFunc_dot](#routine-objfunc_dot-11) | `external` | 11 |

<a id="routine-objfunc_dot-11"></a>
## `ObjFunc_dot`

Source: `source/libbsam/deprecated/objfunc_dot.f:11` through line 33. Scope: `external`. Kind: function.

```fortran
DOUBLE PRECISION FUNCTION ObjFunc_dot(user_func_id, xloc, s)
```

**Purpose (source comment):** Calculate derivative of an Objective Function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `user_func_id` | `INTEGER :: user_func_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xloc` | `REAL(8) :: xloc(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `s` | `REAL(8) :: s` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `ObjFunc_dot`. Declaration: `DOUBLE PRECISION from the function signature`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `function_m`, `spline_fit_m`.

Direct `CALL` targets: `USF_SPL_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
