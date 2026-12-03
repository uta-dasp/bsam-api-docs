# `source/libbsam/deprecated/spl_basx_gen.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `0973d42e768772c6cb1fa1f969c6fd43afac00f354f4d007ec3174d6cd0dd83f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_BASX_GEN](#routine-spl_basx_gen-12) | `external` | 12 |

<a id="routine-spl_basx_gen-12"></a>
## `SPL_BASX_GEN`

Source: `source/libbsam/deprecated/spl_basx_gen.f:12` through line 56. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_BASX_GEN(spline_id,spline_jd,iflag,                       nfunction,nfunction_j,ns_i,ns_j)
```

**Purpose (source comment):** Calculate B-spline function connectivity

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `spline_jd` | `INTEGER, INTENT(IN) :: spline_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER :: iflag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ,nfunc !(INTENT IN !!!) |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfunction_j` | `INTEGER :: nfunction_j` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ns_i` | `INTEGER :: ns_i(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ns_j` | `INTEGER :: ns_j(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `SPL_BASX`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
