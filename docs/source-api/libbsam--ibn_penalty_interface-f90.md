# `source/libbsam/ibn_penalty_interface.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `60a9abcabc4275950dbb5b048d9278c60f6265fb4f877a4e1230aa3d28070392`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_PENALTY_INTERFACE](#routine-ibn_penalty_interface-17) | `external` | 17 |
| [CZM_WRAPPER](#routine-czm_wrapper-174) | `external` | 174 |
| [special_mult_penalty](#routine-special_mult_penalty-324) | `external` | 324 |
| [special_mult_penalty_omp](#routine-special_mult_penalty_omp-488) | `external` | 488 |

<a id="routine-ibn_penalty_interface-17"></a>
## `IBN_PENALTY_INTERFACE`

Source: `source/libbsam/ibn_penalty_interface.f90:17` through line 160. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_PENALTY_INTERFACE(  boundary_id,dnod, load_vector)
```

**Purpose (source comment):** Decohesive surface contact for delamination in static

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(in) :: boundary_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `real(8), intent(in) :: dnod(1)` | `in` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `load_vector` | `real(8), intent(inout) :: load_vector(1)` | `inout` | `(1)` | required / not marked OPTIONAL | - ouput as well as Pmat in global array ======================================================================= |

Direct `USE` dependencies: `boundary_m`, `constit_m`, `failure_m`, `fe_utilities`, `file_io_m`, `IFPORT`, `process_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `CZM_WRAPPER`, `Sm_t_vector`, `special_mult_penalty_omp`, `TIMING`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-czm_wrapper-174"></a>
## `CZM_WRAPPER`

Source: `source/libbsam/ibn_penalty_interface.f90:174` through line 310. Scope: `external`. Kind: subroutine.

```fortran
subroutine CZM_WRAPPER(boundary_id,int_point_id, normal_in, displ_jump, T, D, deltaT)
```

**Purpose (source comment):** Decohesive surface contact for delamination in static

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `int_point_id` | `integer, intent(in) :: int_point_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `normal_in` | `real(8), intent(in) :: normal_in(3)` | `in` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `displ_jump` | `real(8), intent(in) :: displ_jump(3)` | `in` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `T` | `real(8), intent(out) :: T(3)` | `out` | `(3)` | required / not marked OPTIONAL | (3),D(3,3) ======================================================================= |
| `D` | `real(8), intent(out) :: D(3,3)` | `out` | `(3,3)` | required / not marked OPTIONAL | TRACTION AND TANGENT IN GLOBAL |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `constit_m`, `failure_m`, `fe_utilities`, `file_io_m`, `iterload_m`, `process_m`.

Direct `CALL` targets: `CON_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-special_mult_penalty-324"></a>
## `special_mult_penalty`

Source: `source/libbsam/ibn_penalty_interface.f90:324` through line 486. Scope: `external`. Kind: subroutine.

```fortran
Subroutine special_mult_penalty(boundary_id,T_D_storage, int_points)
```

**Purpose (source comment):** Decohesive surface contact for delamination in static

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `T_D_storage` | `real(8), intent(in) :: T_D_storage(12,int_points)` | `in` | `(12,int_points)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `int_points` | `integer, intent(in) :: int_points` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `fe_utilities`, `file_io_m`, `IFPORT`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `DeAllocSMat`, `SORTQQ`, `SpMat_transpose`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-special_mult_penalty_omp-488"></a>
## `special_mult_penalty_omp`

Source: `source/libbsam/ibn_penalty_interface.f90:488` through line 661. Scope: `external`. Kind: subroutine.

```fortran
Subroutine special_mult_penalty_omp(boundary_id, T_D_storage, int_points)
```

**Purpose (curated from implementation):** Assemble the boundary penalty tangent into an existing sparse row structure using ACC transpose, normal/component mappings, quadrature weights and per-point cohesive tangents in parallel.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary owning ACC, Pnor, PP and output Pmat sparse matrices. (curated from implementation at the stated source location) |
| `T_D_storage` | `real(8), intent(in) :: T_D_storage(12,int_points)` | `in` | `(12,int_points)` | required / not marked OPTIONAL | 12-by-point packed data: first 3 entries are tractions, remaining 9 contain point tangent components. (curated from implementation at the stated source location) |
| `int_points` | `integer, intent(in) :: int_points` | `in` | `scalar / see type` | required / not marked OPTIONAL | Number of integration points, second extent of packed storage. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `boundary_m`, `fe_utilities`, `file_io_m`, `IFPORT`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `DeAllocSMat`, `SORTQQ`, `SpMat_transpose`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
