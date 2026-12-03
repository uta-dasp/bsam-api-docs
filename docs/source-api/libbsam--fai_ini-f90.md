# `source/libbsam/fai_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `80f1878f64683c2243199ca673c012f604f9933d9fa6db172aef3a5cca7061b6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [FAI_INI](#routine-fai_ini-20) | `external` | 20 |

<a id="routine-fai_ini-20"></a>
## `FAI_INI`

Source: `source/libbsam/fai_ini.f90:20` through line 345. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FAI_INI(input_id)
```

**Purpose (curated from implementation):** Initialize FAILURE criterion definitions, degradation coefficients and wrapper associations. Most selector branches read only a type and use material properties at evaluation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Index of the initialized input/I/O configuration. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `failure_m`, `file_io_m`, `input_m`, `iterload_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `FIND_VALUE`, `INP_BLOCK`, `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
