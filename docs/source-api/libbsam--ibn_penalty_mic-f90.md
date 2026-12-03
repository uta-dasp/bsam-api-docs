# `source/libbsam/ibn_penalty_MIC.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `78ec1b9710be64263dca7d8ab3c804f14519e8e89daca9b3ad14deb81ee30088`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_penalty_MIC](#routine-ibn_penalty_mic-21) | `external` | 21 |
| [CZM_WRAPPER_MIC](#routine-czm_wrapper_mic-387) | `external` | 387 |

<a id="routine-ibn_penalty_mic-21"></a>
## `IBN_penalty_MIC`

Source: `source/libbsam/ibn_penalty_MIC.f90:21` through line 373. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_penalty_MIC(boundary_id, DNOD, load_vector)
```

**Purpose (source comment):** Decohesive surface contact for MIC in static

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8), INTENT(IN) :: DNOD(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `load_vector` | `REAL(8) :: load_vector(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `connections_m`, `crack_m`, `file_io_m`, `IFPORT`, `iterload_m`, `process_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `CZM_WRAPPER_MIC`, `deAllocMem1D`, `DEAllocMem1D`, `pause`, `SORTQQ`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-czm_wrapper_mic-387"></a>
## `CZM_WRAPPER_MIC`

Source: `source/libbsam/ibn_penalty_MIC.f90:387` through line 519. Scope: `external`. Kind: subroutine.

```fortran
subroutine CZM_WRAPPER_MIC(boundary_id,int_point_id, normal, displ_jump, T, D, deltaT)
```

**Purpose (source comment):** Decohesive surface contact for delamination in static

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `int_point_id` | `integer, intent(in) :: int_point_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `normal` | `real(8), intent(in) :: normal(3)` | `in` | `(3)` | required / not marked OPTIONAL | (3), displ_jump(3) |
| `displ_jump` | `real(8), intent(in) :: displ_jump(3)` | `in` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `T` | `real(8), intent(out) :: T(3)` | `out` | `(3)` | required / not marked OPTIONAL | (3),D(3,3) ======================================================================= |
| `D` | `real(8), intent(out) :: D(3,3)` | `out` | `(3,3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `constit_m`, `failure_m`, `file_io_m`, `global_array_m`, `iterload_m`, `process_m`.

Direct `CALL` targets: `CON_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
