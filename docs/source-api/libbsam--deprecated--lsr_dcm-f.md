# `source/libbsam/deprecated/lsr_dcm.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `a701bc5f2d0c856ea1156248eef4f72697950e487520510ec92bffd468c7c471`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_DCM](#routine-lsr_dcm-13) | `external` | 13 |

<a id="routine-lsr_dcm-13"></a>
## `LSR_DCM`

Source: `source/libbsam/deprecated/lsr_dcm.f:13` through line 54. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_DCM(cluster_id,idam,fcof1,fcof2,npoint,     fcof,ifail_new)
```

**Purpose (source comment):** Consider both mechanical and hygrothermal damage

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idam` | `INTEGER, INTENT(IN) :: idam` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fcof1` | `REAL(8), INTENT(IN) :: fcof1(10)` | `IN` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fcof2` | `REAL(8), INTENT(IN) :: fcof2(10)` | `IN` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER, INTENT(IN) :: npoint` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fcof` | `REAL(8), INTENT(OUT) :: fcof(10)` | `OUT` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ifail_new` | `INTEGER, INTENT(OUT) :: ifail_new(10)` | `OUT` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `cluster_m`.

Direct `CALL` targets: `CON_FAI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
