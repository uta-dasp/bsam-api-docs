# `source/libbsam/deprecated/ibn_fnm_Gcluster.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `d4b6b6071a3cb5781af5b966c353fd09d6907f01f85df788b2b406f437130b82`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_FNM_Gcluster](#routine-ibn_fnm_gcluster-26) | `external` | 26 |

<a id="routine-ibn_fnm_gcluster-26"></a>
## `IBN_FNM_Gcluster`

Source: `source/libbsam/deprecated/ibn_fnm_Gcluster.f:26` through line 292. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_FNM_Gcluster(boundary_id,dnod,     Gcdnod,     XLS,ADJ,selection_id)
```

**Purpose (source comment):** Create map of stiffness matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL(8), INTENT(IN) :: dnod(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Gcdnod` | `REAL(8) :: Gcdnod(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `selection_id` | `INTEGER :: selection_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | str@%Gcrack |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `file_io_m`, `global_array_m`, `set_m`, `solvers_m`, `sparse_matrix_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocSMat`, `DeAllocMem1D`, `DeAllocSMat`, `MAT_V`, `SET_FCC_Gcluster`, `SOLVERS`, `SpMat_nulRow`, `SpMat_transpose`, `STR_SLL`, `TIMING`, `TRIMLT_NUM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
