# `source/libbsam/deprecated/set_fccx.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `c87e030cb799906bc89864c499557c89b8334ad0742af0f0fec30ab2215ac521`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SET_FCCX](#routine-set_fccx-23) | `set_fccx_m` | 23 |

<a id="routine-set_fccx-23"></a>
## `SET_FCCX`

Source: `source/libbsam/deprecated/set_fccx.f:23` through line 231. Scope: `set_fccx_m`. Kind: subroutine.

```fortran
SUBROUTINE SET_FCCX(set_id, set_jd, set_jd_selection,     NFUN,XADJ,ADJNCY,rig_cl,cluster_therm,     XLS,ADJ,     Lset_connect,     Uset_connect)
```

**Purpose (source comment):** Construct set CROSS connectivity matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `set_id` | `INTEGER, INTENT(IN) :: set_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `set_jd` | `INTEGER, INTENT(IN) :: set_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `set_jd_selection` | `INTEGER, DIMENSION(:,:), POINTER :: set_jd_selection` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFUN` | `INTEGER :: NFUN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XADJ` | `INTEGER :: XADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJNCY` | `INTEGER :: ADJNCY(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8) :: rig_cl(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8) :: cluster_therm(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `XLS` | `INTEGER :: XLS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADJ` | `INTEGER :: ADJ(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Lset_connect` | `TYPE (sparse_matrix_t) :: Lset_connect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Uset_connect` | `TYPE (sparse_matrix_t) :: Uset_connect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `global_array_m`, `lsr_rccx_m`, `set_m`, `sparse_matrix_m`, `t_connect`.

Direct `CALL` targets: `ADD_ON_SPRS`, `AllocMem1D`, `AllocMem2D`, `AllocSMat`, `CHECK`, `DeallocMem2D`, `DeallocSMat`, `LSR_RCCX`, `SET_IDE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
