# `source/libbsam/usf_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `6e3601097ff35b97e20f3906b960a9e08b306010ca7475f5cb46e76dc8d58e09`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [USF_INI](#routine-usf_ini-13) | `external` | 13 |

<a id="routine-usf_ini-13"></a>
## `USF_INI`

Source: `source/libbsam/usf_ini.f90:13` through line 277. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE USF_INI(input_id)
```

**Purpose (curated from implementation):** Read numbered USER functions, coefficient records or spline knots and initialize the historical function array.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input/I/O configuration index. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `function_m`, `input_m`, `Sparse_matrix_m`, `spline_fit_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeAllocMem1D`, `INP_BLOCK`, `PAUSE`, `SpMat_IO`, `USF_SPL_INT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
