# `source/libbsam/deprecated/lsr_rccx.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `7b04394737bd58390aa3fa2047056e715f1ab48cdf1176b7d4963c3ed28cc050`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LSR_RCCX](#routine-lsr_rccx-21) | `lsr_rccx_m` | 21 |

<a id="routine-lsr_rccx-21"></a>
## `LSR_RCCX`

Source: `source/libbsam/deprecated/lsr_rccx.f:21` through line 574. Scope: `lsr_rccx_m`. Kind: subroutine.

```fortran
SUBROUTINE LSR_RCCX(cluster_id, cluster_jd, list,     nm3, nm3_j, point, adjncy, rig_cl, cluster_therm,     xls, adj,     Lconnect,     Uconnect)
```

**Purpose (source comment):** Selected d.o.f and integrals

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cluster_id` | `INTEGER, INTENT(IN) :: cluster_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_jd` | `INTEGER, INTENT(IN) :: cluster_jd` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `list` | `INTEGER, INTENT(IN) :: list(3)` | `IN` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nm3` | `INTEGER, INTENT(OUT) :: nm3` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nm3_j` | `INTEGER, INTENT(OUT) :: nm3_j` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `point` | `INTEGER, INTENT(OUT) :: point(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `adjncy` | `INTEGER, INTENT(OUT) :: adjncy(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig_cl` | `REAL(8), INTENT(OUT) :: rig_cl(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_therm` | `REAL(8), INTENT(OUT) :: cluster_therm(1)` | `OUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xls` | `INTEGER :: xls(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ,io |
| `adj` | `INTEGER :: adj(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ,io |
| `Lconnect` | `TYPE (sparse_matrix_t) :: Lconnect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Uconnect` | `TYPE (sparse_matrix_t) :: Uconnect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `cluster_m`, `geometry_m`, `iap_mat_m`, `mdl_fccx_m`, `model_m`, `sparse_matrix_m`, `spl_in5_m`, `spl_values_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeallocMem1D`, `DeallocMem2D`, `GEO_DIR`, `GEO_SRF`, `IAP_MAT`, `MDL_FCCX`, `MDL_VAR`, `SPL_IN5n`, `SPL_VALUES`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
