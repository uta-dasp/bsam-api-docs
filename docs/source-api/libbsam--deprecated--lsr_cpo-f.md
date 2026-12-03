# `source/libbsam/deprecated/lsr_cpo.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `885d4e3ce432968a28947ec861195d591cd6fb33e8b0675e557da788698abf31`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_CPO](#routine-lsr_cpo-12) | `external` | 12 |
| [D_POI](#routine-d_poi-78) | `external` | 78 |

<a id="routine-lsr_cpo-12"></a>
## `LSR_CPO`

Source: `source/libbsam/deprecated/lsr_cpo.f:12` through line 67. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LSR_CPO(cluster_id,     npoint,POI)
```

**Purpose (source comment):** Center points of cluster intervals

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER, INTENT(OUT) :: npoint` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `POI` | `REAL(8), INTENT(OUT) :: POI(10)` | `OUT` | `(10)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `approx_m`, `cluster_m`, `model_m`.

Direct `CALL` targets: `D_POI`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-d_poi-78"></a>
## `D_POI`

Source: `source/libbsam/deprecated/lsr_cpo.f:78` through line 119. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE D_POI(spline_id,nt,dip5,     npoint,xpo)
```

**Purpose (source comment):** Select points

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `spline_id` | `INTEGER, INTENT(IN) :: spline_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nt` | `INTEGER, INTENT(IN) :: nt` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dip5` | `REAL(8), INTENT(IN) :: dip5(15)` | `IN` | `(15)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `npoint` | `INTEGER, INTENT(OUT) :: npoint` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xpo` | `REAL(8), INTENT(OUT) :: xpo(15)` | `OUT` | `(15)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`, `spline_m`.

Direct `CALL` targets: `DeallocMem1D`, `DISCRET`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
