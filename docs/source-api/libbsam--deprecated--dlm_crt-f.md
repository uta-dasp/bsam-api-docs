# `source/libbsam/deprecated/dlm_crt.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `459d4fa42e9de933cfea9d6fc1d244c30430060b0bec03e33b154999f68d8feb`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DLM_CRT](#routine-dlm_crt-10) | `external` | 10 |

<a id="routine-dlm_crt-10"></a>
## `DLM_CRT`

Source: `source/libbsam/deprecated/dlm_crt.f:10` through line 118. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DLM_CRT(delam_id,     NF,IPO1,IPO2,    NSET,NFUN,ICS,JCS,     ICCS,JCCS)
```

**Purpose (source comment):** Create a delamination

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `delam_id` | `INTEGER, INTENT(IN) :: delam_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NF` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `IPO1` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `IPO2` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `NSET` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `NFUN` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `ICS` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `JCS` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `ICCS` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `JCCS` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `(1)` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |

Direct `USE` dependencies: `delam_m`, `set_sle_m`, `structure_m`.

Direct `CALL` targets: `FAI_DDM`, `SET_MAT`, `SET_SLE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
