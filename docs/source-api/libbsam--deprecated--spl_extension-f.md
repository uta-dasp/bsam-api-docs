# `source/libbsam/deprecated/spl_extension.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `e9ca3748d7463ff12c8911905a96a7b40aa66c4ec3639b738ff9639593adb10b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_EXTENSION](#routine-spl_extension-13) | `external` | 13 |

<a id="routine-spl_extension-13"></a>
## `SPL_EXTENSION`

Source: `source/libbsam/deprecated/spl_extension.f:13` through line 66. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_EXTENSION(i1s, ixint,                           extend)
```

**Purpose (source comment):** Calculate extension coefficients

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `i1s` | `INTEGER :: i1s` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ixint` | `INTEGER :: ixint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `extend` | `REAL(8) :: extend(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
