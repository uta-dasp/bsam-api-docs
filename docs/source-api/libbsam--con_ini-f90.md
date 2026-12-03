# `source/libbsam/con_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `fcfda419c8e988910a51d8f7ebbee0448776b89a77b9859b84e7820f1051e63c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_INI](#routine-con_ini-22) | `external` | 22 |

<a id="routine-con_ini-22"></a>
## `CON_INI`

Source: `source/libbsam/con_ini.f90:22` through line 356. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_INI(input_id)
```

**Purpose (curated from implementation):** Read CONSTITUTIVE entries binding material IDs, failure IDs and orientation or interval/step-dependent associations.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Index of the initialized input/I/O configuration. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `constit_m`, `file_io_m`, `input_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `FIND_VALUES`, `INP_BLOCK`, `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
