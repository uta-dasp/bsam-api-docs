# `source/libbsam/deprecated/lsr_mat.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `57d5462a47e6fd021031ed78da4dfc65b2e12d765719004a10538e5c92e4af00`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_MAT](#routine-lsr_mat-14) | `external` | 14 |

<a id="routine-lsr_mat-14"></a>
## `LSR_MAT`

Source: `source/libbsam/deprecated/lsr_mat.f:14` through line 35. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_MAT(cluster_id,     NUC,NM3,ICCS,JCCS)
```

**Purpose (source comment):** Create cluster B.C. matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NUC` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `NM3` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `ICCS` | `INTEGER :: ICCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCCS` | `INTEGER :: JCCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `cluster_m`, `model_m`.

Direct `CALL` targets: `MDL_MAT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
