# `source/libbsam/deprecated/spl_bas_gen.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `0c303e91a7c48e20cb42d40de6e0f750abb92faf262263287772c9fa3e12a48a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_BAS_GEN](#routine-spl_bas_gen-23) | `external` | 23 |

<a id="routine-spl_bas_gen-23"></a>
## `SPL_BAS_GEN`

Source: `source/libbsam/deprecated/spl_bas_gen.f:23` through line 68. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_BAS_GEN(spline_id,iflag,                       nfunction,ns_i,ns_j)
```

**Purpose (source comment):** Calculate B-spline function connectivity

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER :: iflag` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | (INTENT IN !!!) |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of functions for the given spline |
| `ns_i` | `INTEGER :: ns_i(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer for the spline connectivity matrix |
| `ns_j` | `INTEGER :: ns_j(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index for the spline connectivity matrix ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `SPL_BAS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
