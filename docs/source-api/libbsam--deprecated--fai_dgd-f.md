# `source/libbsam/deprecated/fai_dgd.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `00c657493c4398a350f1008ce6eb78a2b408a7186017e467397090a7356fb688`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [FAI_DGD](#routine-fai_dgd-13) | `external` | 13 |

<a id="routine-fai_dgd-13"></a>
## `FAI_DGD`

Source: `source/libbsam/deprecated/fai_dgd.f:13` through line 65. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE FAI_DGD(failure_id,k_glob,     MARKER,fai,*)
```

**Purpose (source comment):** Assign property degradation factors

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `failure_id` | `INTEGER, INTENT(IN) :: failure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `k_glob` | `INTEGER, INTENT(IN) :: k_glob` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `MARKER` | `INTEGER, INTENT(OUT) :: MARKER` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fai` | `REAL(8), INTENT(OUT) :: fai(9)` | `OUT` | `(9)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `*` | `Alternate-return label dummy; not a data variable` | `control flow` | `not applicable` | required / not marked OPTIONAL | Caller supplies an alternate-return label using Fortran alternate-return syntax. This legacy interface uses the label to transfer control. |

Direct `USE` dependencies: `failure_m`.
