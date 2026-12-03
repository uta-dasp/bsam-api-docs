# `source/libbsam/deprecated/spl_val_point.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `a7db260ee2c223bf00fb45365202ffc1215381c32068b8c435665b35a2c00a21`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_VAL_point](#routine-spl_val_point-18) | `external` | 18 |

<a id="routine-spl_val_point-18"></a>
## `SPL_VAL_point`

Source: `source/libbsam/deprecated/spl_val_point.f:18` through line 108. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_VAL_point(spline_id, X,                              IXI,IXINT,NORD,SVAL,SDER)
```

**Purpose (source comment):** Calculate values of spline functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `X` | `REAL(8), INTENT(IN) :: X` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IXI` | `INTEGER :: ixi` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ,nbsp |
| `IXINT` | `INTEGER :: ixint` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NORD` | `INTEGER :: nord` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SVAL` | `REAL(8) :: sval(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `SDER` | `REAL(8) :: sder(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.
