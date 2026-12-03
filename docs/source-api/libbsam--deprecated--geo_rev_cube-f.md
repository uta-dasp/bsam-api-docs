# `source/libbsam/deprecated/geo_rev_CUBE.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `af17b9060b693e61d71c2398313a7bbc48f1bec08b9ff2ee085ae5efaa227842`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_REV](#routine-geo_rev-12) | `external` | 12 |

<a id="routine-geo_rev-12"></a>
## `GEO_REV`

Source: `source/libbsam/deprecated/geo_rev_CUBE.f:12` through line 312. Scope: `external`. Kind: subroutine.

```fortran
Subroutine GEO_REV(geo_id, x_xyz)
```

**Purpose (source comment):** Calculate local coordiantes from global coordinates

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `geo_id` | `INTEGER :: geo_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `x_xyz` | `REAL(8) :: x_xyz(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `geometry_m`, `sparse_matrix_m`.

Direct `CALL` targets: `ALLOCMEM1D`, `ALLOCMEM2D`, `AllocSMat`, `DEALLOCMEM1D`, `DeAllocSMat`, `GEO_EXT`, `SpMat_transpose`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
