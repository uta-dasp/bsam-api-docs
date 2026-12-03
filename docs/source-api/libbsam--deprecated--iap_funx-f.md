# `source/libbsam/deprecated/iap_funx.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `fe9fba37e6260efa76c6066e6ab2b7f717228cbc66b68a2fbf965750e4ad45c3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IAP_FUNX](#routine-iap_funx-13) | `external` | 13 |

<a id="routine-iap_funx-13"></a>
## `IAP_FUNX`

Source: `source/libbsam/deprecated/iap_funx.f:13` through line 193. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IAP_FUNX(approx_id, approx_jd,     nfunction, nfunction_j, ICS,JCS)
```

**Purpose (source comment):** Cross Connectivity of two sets of approximation functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `approx_id` | `INTEGER, INTENT(IN) :: approx_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `approx_jd` | `INTEGER, INTENT(IN) :: approx_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfunction` | `INTEGER :: nfunction` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfunction_j` | `INTEGER :: nfunction_j` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICS` | `INTEGER :: ICS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCS` | `INTEGER :: JCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `iap_mat_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `IAP_MAT`, `SPL_BASX_GEN`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
