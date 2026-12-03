# `source/libbsam/deprecated/spl_basx.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `950fdde127ff80c73d1e71a83a54f04e08db968614ccc48b3f23c4e580c3ca87`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_BASX](#routine-spl_basx-10) | `external` | 10 |

<a id="routine-spl_basx-10"></a>
## `SPL_BASX`

Source: `source/libbsam/deprecated/spl_basx.f:10` through line 89. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_BASX(spline_id, spline_jd, iflag,     nfunction,nfunc2,ns_i,ns_j)
```

**Purpose (source comment):** Calculate connectivity for two independent sets of functions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `spline_jd` | `INTEGER, INTENT(IN) :: spline_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nfunc2` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Physical meaning is undocumented; implicit type information is not a physical interpretation. |
| `ns_i` | `INTEGER :: ns_i(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ns_j` | `INTEGER :: ns_j(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `dis_crs_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `DIS_CRS`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
