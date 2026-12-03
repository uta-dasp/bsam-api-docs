# `source/libbsam/deprecated/iap_sle.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `46a7f3c84b540e66e2d824f698eda7ae2c05cf4075a3ee392a6290ae5aa5044c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_SLE](#routine-iap_sle-10) | `external` | 10 |

<a id="routine-iap_sle-10"></a>
## `IAP_SLE`

Source: `source/libbsam/deprecated/iap_sle.f:10` through line 230. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_SLE(approx_id, list, l_count,     nf, ipoint,     n_info)
```

**Purpose (source comment):** Creates DOFselection for all entities :sides , edges, points =======================================================================

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `list` | `INTEGER :: list(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `l_count` | `INTEGER :: l_count` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nf` | `INTEGER :: nf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ipoint` | `INTEGER :: ipoint(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_info` | `INTEGER :: n_info(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `file_io_m`, `iap_mat_m`, `spl_values_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `IAP_EDG`, `IAP_MATRIX`, `SPL_VALUES`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
