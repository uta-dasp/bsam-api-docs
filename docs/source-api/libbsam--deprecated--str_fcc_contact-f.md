# `source/libbsam/deprecated/str_fcc_contact.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `bae74e608850c8dfb0770bcf57aa253f7dfacd718fdf9bdda057ffa8b85a2f0b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_FCC_CONTACT](#routine-str_fcc_contact-39) | `external` | 39 |

<a id="routine-str_fcc_contact-39"></a>
## `STR_FCC_CONTACT`

Source: `source/libbsam/deprecated/str_fcc_contact.f:39` through line 203. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_FCC_CONTACT(structure_id, dnod,                              charact_fun_coeff,                              contact_adjustment,     NFUN,XADJ,ADJNCY, rig_cl,cluster_therm,     XLS,ADJ)
```

**Purpose (source comment):** Construct golbal set contact matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `INTEGER, INTENT(IN) :: structure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8) :: dnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `charact_fun_coeff` | `REAL(8) :: charact_fun_coeff(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `contact_adjustment` | `INTEGER :: contact_adjustment` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFUN` | `INTEGER :: nfun` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8) :: rig_cl(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8) :: cluster_therm(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `global_array_m`, `model_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `LSR_TRK2`, `SET_IDE`, `STR_CLUSTER_SIDE`, `STR_ORG`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
