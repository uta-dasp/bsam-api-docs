# `source/libbsam/deprecated/spl_nod.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `eef209168366ad005779f29482c0bcc7f2917202736afb07991626c75a73c57f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SPL_NOD](#routine-spl_nod-24) | `external` | 24 |

<a id="routine-spl_nod-24"></a>
## `SPL_NOD`

Source: `source/libbsam/deprecated/spl_nod.f:24` through line 77. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SPL_NOD(spline_id,     n_int, dnod)
```

**Purpose (source comment):** Calculates spline nodes for given spline ID

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_int` | `INTEGER, INTENT(OUT) :: n_int` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of spline intervals |
| `dnod` | `REAL(8) :: dnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Array of left endpoints and final right endpoint of the spline intervals |

Direct `USE` dependencies: `allocmem_m`, `discret_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `DeallocMem1D`, `DISCRET`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
