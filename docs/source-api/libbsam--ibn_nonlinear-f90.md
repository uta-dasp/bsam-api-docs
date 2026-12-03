# `source/libbsam/ibn_nonlinear.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `c4b494aa394d6b367c7760b6b1b7b3052863dd864a98d85defe6bc5b78e32eb1`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_NONLINEAR](#routine-ibn_nonlinear-48) | `external` | 48 |

<a id="routine-ibn_nonlinear-48"></a>
## `IBN_NONLINEAR`

Source: `source/libbsam/ibn_nonlinear.f90:48` through line 636. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_NONLINEAR(boundary_id,n_tangent,                    converg_criter,                       NUW,nm3,ICS,JCS,                      dnod,pressure, node_vector,                     Init_pressure,Init_displacement,                     load_vector,                     cl_norm, process_step,FAI2MAX)
```

**Purpose (source comment):** Creates incremental or tangential stiffness matrix in nonlinear problems

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_tangent` | `INTEGER, INTENT(IN) :: n_tangent` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `converg_criter` | `INTEGER :: converg_criter` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NUW` | `INTEGER, INTENT(IN) :: NUW` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nm3` | `INTEGER, INTENT(IN) :: nm3` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICS` | `INTEGER :: ICS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCS` | `INTEGER :: JCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8) :: dnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `pressure` | `REAL(8) :: pressure(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node_vector` | `REAL(8) :: node_vector(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Init_pressure` | `REAL(8) :: Init_pressure(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Init_displacement` | `REAL(8) :: Init_displacement(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `load_vector` | `REAL(8) :: load_vector(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cl_norm` | `REAL(8) :: cl_norm` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `process_step` | `INTEGER :: process_step` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ericlu |
| `FAI2MAX` | `Real(8) :: FAI2MAX` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ericlu |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `fe_types`, `file_io_m`, `global_array_m`, `iterload_m`, `material_m`, `process_m`, `sparse_matrix_m`.

Direct `CALL` targets: `AllocMem1D`, `DeAllocMem1D`, `IBN_FNM_NL`, `IBN_MIC_fatigue`, `IBN_PEN_FATIGUE`, `IBN_PENALTY_INTERFACE`, `IBN_penalty_MIC`, `MAT_V`, `SYM_V`, `TIMING`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
