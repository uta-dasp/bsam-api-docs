# `source/libbsam/deprecated/iap_fun.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `ed55465add4d6538f87f5798d5de962c18c88b766fbb15b4fecb395e92356064`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_FUN](#routine-iap_fun-49) | `external` | 49 |

<a id="routine-iap_fun-49"></a>
## `IAP_FUN`

Source: `source/libbsam/deprecated/iap_fun.f:49` through line 319. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_FUN(approx_id, IFLAG,                   n_info,ICS,JCS)
```

**Purpose (source comment):** Create approximation function connectivity matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IFLAG` | `INTEGER :: iflag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Flag to fill the connectivity matrix |
| `n_info` | `INTEGER :: n_info(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | See input_approx_m::input_approx_t::n_info |
| `ICS` | `INTEGER :: ICS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer for the approximation function connectivity matrix (@laf{global spline connectivity?}) |
| `JCS` | `INTEGER :: JCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index pointer for the approximation function connectivity matrix |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `iap_mat_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `DeAllocMem1D`, `IAP_MATRIX`, `SPL_BAS_GEN`, `TRANS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
