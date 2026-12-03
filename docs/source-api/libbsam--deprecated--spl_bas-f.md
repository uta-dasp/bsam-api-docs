# `source/libbsam/deprecated/spl_bas.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `cc7658a28e005c47cfb6a271b71c9b07367861180614bee42769afbf3ffc46a6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_BAS](#routine-spl_bas-22) | `external` | 22 |

<a id="routine-spl_bas-22"></a>
## `SPL_BAS`

Source: `source/libbsam/deprecated/spl_bas.f:22` through line 83. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_BAS(spline_id,iflag,     ninterval,nfunction,ns_i,ns_j)
```

**Purpose (source comment):** spline basis determination

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Flag for the creation of the spline connectivity matrix |
| `ninterval` | `INTEGER, INTENT(OUT) :: ninterval` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of intervals for the given spline |
| `nfunction` | `INTEGER, INTENT(OUT) :: nfunction` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of functions for the given spline |
| `ns_i` | `INTEGER :: ns_i(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Row pointer for the spline connectivity matrix |
| `ns_j` | `INTEGER :: ns_j(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Column index for the spline connectivity matrix ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `SPL_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
