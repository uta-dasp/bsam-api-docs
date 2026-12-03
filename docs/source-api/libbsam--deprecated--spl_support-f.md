# `source/libbsam/deprecated/spl_support.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `9fc651b2f387316cd793cfdfab644c81fe381cc4ad205fba3f857ec60bb76da2`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_SUPPORT](#routine-spl_support-19) | `spl_support_m` | 19 |

<a id="routine-spl_support-19"></a>
## `SPL_SUPPORT`

Source: `source/libbsam/deprecated/spl_support.f:19` through line 90. Scope: `spl_support_m`. Kind: subroutine.

```fortran
SUBROUTINE SPL_SUPPORT(spline_id,                       spline_sup,type100)
```

**Purpose (source comment):** Calculates support of the spline function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `spline_sup` | `INTEGER, DIMENSION(:,:), POINTER :: spline_sup` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `type100` | `LOGICAL :: type100` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `allocMem1D`, `allocMem2D`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
