# `source/libbsam/deprecated/fai_ddm.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `735d0bd1c3537be2dfc00ab088a7304bf2ee0921f339e3f7012b349c5b795315`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [FAI_DDM](#routine-fai_ddm-11) | `external` | 11 |

<a id="routine-fai_ddm-11"></a>
## `FAI_DDM`

Source: `source/libbsam/deprecated/fai_ddm.f:11` through line 40. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FAI_DDM(nf,IPO1,IPO2)
```

**Purpose (source comment):** Mark delamination

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nf` | `INTEGER, INTENT(IN) :: nf` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPO1` | `INTEGER, INTENT(INOUT) :: IPO1(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPO2` | `INTEGER, INTENT(INOUT) :: IPO2(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
