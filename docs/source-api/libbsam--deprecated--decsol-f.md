# `source/libbsam/deprecated/decsol.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `22317631fb6e6cf5a70cc22ec8d15659f88557ee82e87b83f4b432c8e3e02c2e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DecSol](#routine-decsol-14) | `external` | 14 |
| [DECOMP](#routine-decomp-110) | `external` | 110 |
| [SOLVE](#routine-solve-312) | `external` | 312 |

<a id="routine-decsol-14"></a>
## `DecSol`

Source: `source/libbsam/deprecated/decsol.f:14` through line 100. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DecSol(alhs,brhs,neq,idiag,COND)
```

**Purpose (source comment):** Obsolete - alternative solver.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `alhs` | `REAL*8 :: alhs(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `brhs` | `REAL*8 :: brhs(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `neq` | `INTEGER*4 :: neq` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idiag` | `INTEGER*4 :: idiag(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `COND` | `REAL*8 :: COND` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`.

Direct `CALL` targets: `DECOMP`, `SOLVE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-decomp-110"></a>
## `DECOMP`

Source: `source/libbsam/deprecated/decsol.f:110` through line 303. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DECOMP(NDIM,N,A,ALU,COND,IPVT,WORK,Z)
```

**Purpose (source comment):** But called by @ref decsol

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NDIM` | `INTEGER*4 :: NDIM` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `N` | `INTEGER*4 :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `A` | `REAL*8 :: A(NDIM,N)` | `not declared` | `(NDIM,N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ALU` | `REAL*8 :: ALU(NDIM,N)` | `not declared` | `(NDIM,N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `COND` | `REAL*8 :: COND` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPVT` | `INTEGER*4 :: IPVT(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `WORK` | `REAL*8 :: WORK(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Z` | `REAL*8 :: Z(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `SOLVE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-solve-312"></a>
## `SOLVE`

Source: `source/libbsam/deprecated/decsol.f:312` through line 377. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SOLVE(NDIM,N,ALU,B,IPVT,X)
```

**Purpose (source comment):** Only called in decsol.f

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NDIM` | `INTEGER*4 :: NDIM` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `N` | `INTEGER*4 :: N` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ALU` | `REAL*8 :: ALU(NDIM,N)` | `not declared` | `(NDIM,N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `B` | `REAL*8 :: B(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPVT` | `INTEGER*4 :: IPVT(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `X` | `REAL*8 :: X(N)` | `not declared` | `(N)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
