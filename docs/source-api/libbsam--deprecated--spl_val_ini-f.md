# `source/libbsam/deprecated/spl_val_ini.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `1eed7bd6d2830825672ded1859e666f1f65f3ab935e99f377fa722a3c7657d34`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_VAL_INI](#routine-spl_val_ini-25) | `spl_val_ini_m` | 25 |

<a id="routine-spl_val_ini-25"></a>
## `SPL_VAL_INI`

Source: `source/libbsam/deprecated/spl_val_ini.f:25` through line 139. Scope: `spl_val_ini_m`. Kind: subroutine.

```fortran
SUBROUTINE SPL_VAL_INI(spline_id)
```

**Purpose (source comment):** Calculate values of spline functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeallocMem1D`, `DISCRET`, `QUAT`, `QUAT_Z`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
