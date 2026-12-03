# `source/libbsam/deprecated/dis_crs.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `b8ddea8c5efbeaa88e1a7ea75ec7585f981a7f4993c3c62e3d435da4939fc2d7`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DIS_CRS](#routine-dis_crs-25) | `dis_crs_m` | 25 |

<a id="routine-dis_crs-25"></a>
## `DIS_CRS`

Source: `source/libbsam/deprecated/dis_crs.f:25` through line 145. Scope: `dis_crs_m`. Kind: subroutine.

```fortran
SUBROUTINE DIS_CRS(discret_id, discret_jd,     nint1,nint2,inter_p,inter_ind)
```

**Purpose (source comment):** Create cross reference of subdivisions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `discret_id` | `INTEGER, INTENT(IN) :: discret_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `discret_jd` | `INTEGER, INTENT(IN) :: discret_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nint1` | `INTEGER, INTENT(OUT) :: nint1` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nint2` | `INTEGER, INTENT(OUT) :: nint2` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `inter_p` | `INTEGER, DIMENSION(:), POINTER :: inter_p` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `inter_ind` | `INTEGER, DIMENSION(:), POINTER :: inter_ind` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_m`.

Direct `CALL` targets: `AllocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
