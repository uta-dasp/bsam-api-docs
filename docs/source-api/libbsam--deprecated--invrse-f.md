# `source/libbsam/deprecated/invrse.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `c9a69d615197c3df8d956fa0b46a696c727abd7c374d408ec72b640c5e26f71c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [INVRSE](#routine-invrse-10) | `external` | 10 |

<a id="routine-invrse-10"></a>
## `INVRSE`

Source: `source/libbsam/deprecated/invrse.f:10` through line 19. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INVRSE(N, PERM, INVP)
```

**Purpose (source comment):** Reorder the inverse vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `PERM` | `INTEGER :: PERM(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `INVP` | `INTEGER :: INVP(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
