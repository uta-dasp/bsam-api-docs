# `source/libbsam/deprecated/ibn_fnm_contact1.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `8e7653fa95704fc52be618e1b1650331205ccc68cfe72499a5c0e1f26fc61250`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_FNM_CONTACT1](#routine-ibn_fnm_contact1-35) | `external` | 35 |

<a id="routine-ibn_fnm_contact1-35"></a>
## `IBN_FNM_CONTACT1`

Source: `source/libbsam/deprecated/ibn_fnm_contact1.f:35` through line 103. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_FNM_CONTACT1(boundary_id, dnod,     charact_fun_coeff,     contact_adjustment,     NFUN,XADJ,ADJNCY,     XLS,ADJ)
```

**Purpose (source comment):** Create map of stiffness matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8) :: dnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `charact_fun_coeff` | `REAL(8) :: charact_fun_coeff(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `contact_adjustment` | `INTEGER :: contact_adjustment` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFUN` | `INTEGER :: nfun` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `A_PLUS_B_FORM_m`, `allocmem_m`, `boundary_m`, `file_io_m`, `global_array_m`, `set_m`, `sparse_matrix_m`, `structure_m`.

Direct `CALL` targets: `IBN_MKRG`, `STR_FCC_CONTACT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
