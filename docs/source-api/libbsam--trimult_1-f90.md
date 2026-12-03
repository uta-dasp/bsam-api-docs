# `source/libbsam/Trimult_1.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `0a82f2bdde439d82f711c39ad982efd093cccd0034e16f1ca3c8312782224fdf`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [TRIMLT_NUM_PEN3](#routine-trimlt_num_pen3-70) | `external` | 70 |

<a id="routine-trimlt_num_pen3-70"></a>
## `TRIMLT_NUM_PEN3`

Source: `source/libbsam/Trimult_1.f90:70` through line 424. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE TRIMLT_NUM_PEN3(boundary_id,N,M,IA,JA,ID,JD,Dval,IAD,JAD,ADAval,DD,D_lump_mass, E_lump_mass,inv_D_TIME)
```

**Purpose (source comment):** (Modified) Numeric multiplication \f$ C*(D+D^T+Pmat)*C^T \f$

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `N` | `INTEGER :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `M` | `INTEGER :: M` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IA` | `INTEGER :: IA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JA` | `INTEGER :: JA(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ID` | `INTEGER :: ID(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JD` | `INTEGER :: JD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Dval` | `REAL(8) :: Dval(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IAD` | `INTEGER :: IAD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JAD` | `INTEGER :: JAD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ADAval` | `REAL(8) :: ADAval(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DD` | `REAL(8) :: DD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `D_lump_mass` | `Real(8) :: D_lump_mass(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | lumped mass M. of the system and C*D_LM*CT |
| `E_lump_mass` | `Real(8) :: E_lump_mass(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | lumped mass M. of the system and C*D_LM*CT |
| `inv_D_TIME` | `Real(8) :: inv_D_TIME` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , Gtan |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `IFPORT`, `solve_m`, `sparse_matrix_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `DeallocMem1D`, `DeAllocMem1D`, `Pause`, `pause`, `SORTQQ`, `TRANS`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
