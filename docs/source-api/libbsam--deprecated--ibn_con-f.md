# `source/libbsam/deprecated/ibn_con.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `6f6404628c5c28d3bd36ee05f9c480f6937bde5679618241d62b0cfc9f1df769`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_CON](#routine-ibn_con-20) | `ibn_con_m` | 20 |

<a id="routine-ibn_con-20"></a>
## `IBN_CON`

Source: `source/libbsam/deprecated/ibn_con.f:20` through line 98. Scope: `ibn_con_m`. Kind: subroutine.

```fortran
SUBROUTINE IBN_CON(boundary_id,bc_number,select_num,     set_jd_selection)
```

**Purpose (source comment):** Retrieve selection list

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bc_number` | `INTEGER, INTENT(IN) :: bc_number` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `select_num` | `INTEGER, INTENT(IN) :: select_num` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `set_jd_selection` | `INTEGER, DIMENSION(:,:), POINTER :: set_jd_selection` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`, `file_io_m`, `str_sle_m`, `structure_m`.

Direct `CALL` targets: `STR_SLE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
