# `source/libbsam/deprecated/dis_merge.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `2edefd9074fa0441cdb8bb912a7c7ba1ee81f275aba17f95145e371294874ae3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DIS_MERGE](#routine-dis_merge-19) | `dis_merge_m` | 19 |

<a id="routine-dis_merge-19"></a>
## `DIS_MERGE`

Source: `source/libbsam/deprecated/dis_merge.f:19` through line 99. Scope: `dis_merge_m`. Kind: subroutine.

```fortran
SUBROUTINE DIS_MERGE(num_dis,discret_array,     ninterval,del_x)
```

**Purpose (source comment):** Merge arbitrary subdivision intervals

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `num_dis` | `INTEGER, INTENT(IN) :: num_dis` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `discret_array` | `INTEGER, INTENT(IN) :: discret_array(NUM_DIS)` | `IN` | `(NUM_DIS)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ninterval` | `INTEGER, INTENT(OUT) :: ninterval` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `del_x` | `REAL(8), DIMENSION(:), POINTER :: del_x` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `discret_sub_m`, `spl_ide_m`.

Direct `CALL` targets: `AllocMem1D`, `DISCRET`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
