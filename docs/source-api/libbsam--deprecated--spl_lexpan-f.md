# `source/libbsam/deprecated/spl_lexpan.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `bc27c2837d50cbccec7eda426bb8e8e3dfb2c8927851f3e56ca798e2510d6456`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_Lexpan](#routine-spl_lexpan-10) | `external` | 10 |

<a id="routine-spl_lexpan-10"></a>
## `SPL_Lexpan`

Source: `source/libbsam/deprecated/spl_lexpan.f:10` through line 163. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_Lexpan(spline_id,                                N_tot, vec_coeff)
```

**Purpose (source comment):** Calculate coefficients for approx of linear function y=x

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `N_tot` | `INTEGER :: n_tot` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `vec_coeff` | `REAL(8) :: vec_coeff(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `DeallocMem1D`, `DISCRET`, `QUAT`, `QUAT_Z`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
