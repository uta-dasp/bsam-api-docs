# `source/libbsam/deprecated/dlnsolve.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `9119f5d4fc259483381ecde00983d5e228d1b8f6691c450382dafb33d1598216`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DLNSolve](#routine-dlnsolve-13) | `external` | 13 |
| [DLNfactor](#routine-dlnfactor-132) | `external` | 132 |
| [DLNback](#routine-dlnback-219) | `external` | 219 |
| [DLNSolveReorder](#routine-dlnsolvereorder-299) | `external` | 299 |
| [DecompSolve](#routine-decompsolve-487) | `external` | 487 |

<a id="routine-dlnsolve-13"></a>
## `DLNSolve`

Source: `source/libbsam/deprecated/dlnsolve.f:13` through line 119. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DLNSolve(neq,ncoeff,ls,lsind,dd,dload,rig,brhs)
```

**Purpose (source comment):** Commented call in @ref solvers

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `neq` | `INTEGER, INTENT(IN) :: neq` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncoeff` | `INTEGER, INTENT(IN) :: ncoeff` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ls` | `INTEGER, INTENT(IN) :: ls(neq+1)` | `IN` | `(neq+1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `lsind` | `INTEGER, INTENT(IN) :: lsind(ncoeff)` | `IN` | `(ncoeff)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dd` | `REAL(8), INTENT(IN) :: dd(neq)` | `IN` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dload` | `REAL(8), INTENT(IN) :: dload(neq)` | `IN` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig` | `REAL(8), INTENT(IN) :: rig(ncoeff)` | `IN` | `(ncoeff)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `brhs` | `REAL(8), INTENT(OUT) :: brhs(neq)` | `OUT` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`.

Direct `CALL` targets: `AllocMem1D`, `Deallocmem1D`, `DLNback`, `DLNfactor`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-dlnfactor-132"></a>
## `DLNfactor`

Source: `source/libbsam/deprecated/dlnsolve.f:132` through line 209. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DLNfactor(a,idiag,neq)
```

**Purpose (source comment):** Crout factorization

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(8), INTENT(INOUT) :: a(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idiag` | `INTEGER, INTENT(IN) :: idiag(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `neq` | `INTEGER, INTENT(IN) :: neq` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-dlnback-219"></a>
## `DLNback`

Source: `source/libbsam/deprecated/dlnsolve.f:219` through line 289. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DLNback(a,b,idiag,neq)
```

**Purpose (source comment):** Forward reduction and back substitution

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(8), INTENT(IN) :: a(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(8), INTENT(INOUT) :: b(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `idiag` | `INTEGER, INTENT(IN) :: idiag(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `neq` | `INTEGER, INTENT(IN) :: neq` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-dlnsolvereorder-299"></a>
## `DLNSolveReorder`

Source: `source/libbsam/deprecated/dlnsolve.f:299` through line 477. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DLNSolveReorder(neq,ncoeff,ls,lsind,dd,dload,rig,brhs)
```

**Purpose (source comment):** Commented call in @ref SOLVERS

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `neq` | `INTEGER, INTENT(IN) :: neq` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncoeff` | `INTEGER, INTENT(IN) :: ncoeff` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ls` | `INTEGER, INTENT(IN) :: ls(neq+1)` | `IN` | `(neq+1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `lsind` | `INTEGER, INTENT(IN) :: lsind(ncoeff)` | `IN` | `(ncoeff)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dd` | `REAL(8), INTENT(IN) :: dd(neq)` | `IN` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dload` | `REAL(8), INTENT(IN) :: dload(neq)` | `IN` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig` | `REAL(8), INTENT(IN) :: rig(ncoeff)` | `IN` | `(ncoeff)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `brhs` | `REAL(8), INTENT(OUT) :: brhs(neq)` | `OUT` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`.

Direct `CALL` targets: `AllocMem1D`, `Deallocmem1D`, `DLNback`, `DLNfactor`, `FNENV`, `GENRCM`, `INVRSE`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-decompsolve-487"></a>
## `DecompSolve`

Source: `source/libbsam/deprecated/dlnsolve.f:487` through line 596. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE DecompSolve(neq,ncoeff,ls,lsind,dd,dload,rig,brhs)
```

**Purpose (source comment):** Commented call in @ref SOLVERS

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `neq` | `INTEGER, INTENT(IN) :: neq` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ncoeff` | `INTEGER, INTENT(IN) :: ncoeff` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ls` | `INTEGER, INTENT(IN) :: ls(neq+1)` | `IN` | `(neq+1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `lsind` | `INTEGER, INTENT(IN) :: lsind(ncoeff)` | `IN` | `(ncoeff)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dd` | `REAL(8), INTENT(IN) :: dd(neq)` | `IN` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dload` | `REAL(8), INTENT(IN) :: dload(neq)` | `IN` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rig` | `REAL(8), INTENT(IN) :: rig(ncoeff)` | `IN` | `(ncoeff)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `brhs` | `REAL(8), INTENT(OUT) :: brhs(neq)` | `OUT` | `(neq)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `file_io_m`.

Direct `CALL` targets: `AllocMem1D`, `Deallocmem1D`, `DecSol`, `TRANSU`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
