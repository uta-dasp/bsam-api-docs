# `source/libbsam/iap_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `4e9dd8e2d6e227c4e0dc5f1e1a5da20e952afaca69deb8b94ccbdf73d943ddc8`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_INI](#routine-iap_ini-88) | `external` | 88 |

<a id="routine-iap_ini-88"></a>
## `IAP_INI`

Source: `source/libbsam/iap_ini.f90:88` through line 407. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_INI(input_id)
```

**Purpose (source comment):** Get approximation parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `fe_input`, `file_io_m`, `input_m`, `omp_lib`, `solve_m`, `strings`, `sys`.

Direct `CALL` targets: `fe_read_inputfile`, `INP_BLOCK`, `omp_set_num_threads`, `PAUSE`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
