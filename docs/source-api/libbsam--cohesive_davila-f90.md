# `source/libbsam/Cohesive_davila.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `07f569dbeac1ecc66128a49ed5d7155f2d7aa2f3d13601b2c7266819b234ccfc`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MODT](#routine-modt-206) | `external` | 206 |
| [STIFFNUM](#routine-stiffnum-407) | `external` | 407 |

<a id="routine-modt-206"></a>
## `MODT`

Source: `source/libbsam/Cohesive_davila.f90:206` through line 403. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MODT(NTENS,NFAT,PEN,Disp,Sigc,Tauc,GIC,GIIC,ETA,     STATEV, FRICT,DTIME,cycle_incr,PNEWDT,IDTFLAG,RT_Old,         Tau,secant)
```

**Purpose (curated from implementation):** Evaluate the adapted Davila cohesive static/fatigue law, including mode-dependent penalty and friction, and return local traction/state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NTENS` | `INTEGER :: NTENS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of traction/jump components; implementation accesses three components. (curated from implementation at the stated source location) |
| `NFAT` | `INTEGER :: NFAT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fatigue mode/control flag. (curated from implementation at the stated source location) |
| `PEN` | `REAL(8) :: PEN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI penalty stiffness; shear penalty is derived using strengths/energies when ETA&gt;0. (curated from implementation at the stated source location) |
| `Disp` | `REAL(8) :: Disp(NTENS)` | `not declared` | `(NTENS)` | required / not marked OPTIONAL | Local displacement jump, normal first then two shears. (curated from implementation at the stated source location) |
| `Sigc` | `REAL(8) :: Sigc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI peak traction. (curated from implementation at the stated source location) |
| `Tauc` | `REAL(8) :: Tauc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shear peak traction. (curated from implementation at the stated source location) |
| `GIC` | `REAL(8) :: GIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI critical energy release rate. (curated from implementation at the stated source location) |
| `GIIC` | `REAL(8) :: GIIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeII/shear critical energy release rate. (curated from implementation at the stated source location) |
| `ETA` | `REAL(8) :: ETA` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | BK mixed-mode exponent. (curated from implementation at the stated source location) |
| `STATEV` | `REAL(8) :: STATEV(40)` | `not declared` | `(40)` | required / not marked OPTIONAL | 40-entry in/out cohesive damage/fatigue state vector. (curated from implementation at the stated source location) |
| `FRICT` | `REAL(8) :: FRICT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Friction coefficient under compression. (curated from implementation at the stated source location) |
| `DTIME` | `REAL(8) :: DTIME` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pseudo-time/increment used in damage evolution. (curated from implementation at the stated source location) |
| `cycle_incr` | `REAL(8) :: cycle_incr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Cycle increment work/control passed to fatigue calculations. (curated from implementation at the stated source location) |
| `PNEWDT` | `REAL(8) :: PNEWDT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Time/cycle increment recommendation work value. (curated from implementation at the stated source location) |
| `IDTFLAG` | `INTEGER :: IDTFLAG` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Perturbation/update control flag. (curated from implementation at the stated source location) |
| `RT_Old` | `REAL(8) :: RT_old` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Previously converged reference damage/threshold value. (curated from implementation at the stated source location) |
| `Tau` | `REAL(8) :: TAU(NTENS)` | `not declared` | `(NTENS)` | required / not marked OPTIONAL | Returned three-component local cohesive traction. (curated from implementation at the stated source location) |
| `secant` | `LOGICAL :: secant` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Logical control used by the adapted update calculation. (curated from implementation at the stated source location) |

<a id="routine-stiffnum-407"></a>
## `STIFFNUM`

Source: `source/libbsam/Cohesive_davila.f90:407` through line 464. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STIFFNUM(NTENS,NFAT,Disp,DTIME,normal,TAU, PEN,Sigc,Tauc,                    GIC,GIIC,ETA,FRICT,STATEV,DDSDDE,RT_Old)
```

**Purpose (curated from implementation):** Compute a global numerical cohesive tangent by perturbing jump components by1e-6, reconstructing the interface frame and calling MODT.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NTENS` | `INTEGER :: NTENS` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of traction/jump components; implementation accesses three components. (curated from implementation at the stated source location) |
| `NFAT` | `INTEGER :: NFAT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fatigue mode/control flag. (curated from implementation at the stated source location) |
| `Disp` | `REAL(8) :: Disp(NTENS)` | `not declared` | `(NTENS)` | required / not marked OPTIONAL | Global displacement jump to perturb. (curated from implementation at the stated source location) |
| `DTIME` | `REAL(8) :: DTIME` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pseudo-time/increment used in damage evolution. (curated from implementation at the stated source location) |
| `normal` | `REAL(8) :: normal(Ntens)` | `not declared` | `(Ntens)` | required / not marked OPTIONAL | Unit global interface normal. (curated from implementation at the stated source location) |
| `TAU` | `REAL(8) :: TAU(NTENS)` | `not declared` | `(NTENS)` | required / not marked OPTIONAL | Unperturbed global traction. (curated from implementation at the stated source location) |
| `PEN` | `REAL(8) :: PEN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI penalty stiffness; shear penalty is derived using strengths/energies when ETA&gt;0. (curated from implementation at the stated source location) |
| `Sigc` | `REAL(8) :: Sigc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI peak traction. (curated from implementation at the stated source location) |
| `Tauc` | `REAL(8) :: Tauc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Shear peak traction. (curated from implementation at the stated source location) |
| `GIC` | `REAL(8) :: GIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeI critical energy release rate. (curated from implementation at the stated source location) |
| `GIIC` | `REAL(8) :: GIIC` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ModeII/shear critical energy release rate. (curated from implementation at the stated source location) |
| `ETA` | `REAL(8) :: ETA` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | BK mixed-mode exponent. (curated from implementation at the stated source location) |
| `FRICT` | `REAL(8) :: FRICT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Friction coefficient under compression. (curated from implementation at the stated source location) |
| `STATEV` | `REAL(8) :: STATEV(*)` | `not declared` | `(*)` | required / not marked OPTIONAL | 40-entry in/out cohesive damage/fatigue state vector. (curated from implementation at the stated source location) |
| `DDSDDE` | `REAL(8) :: DDSDDE(NTENS,NTENS)` | `not declared` | `(NTENS,NTENS)` | required / not marked OPTIONAL | Returned numerical global traction-jump tangent. (curated from implementation at the stated source location) |
| `RT_Old` | `REAL(8) :: RT_old` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Previously converged reference damage/threshold value. (curated from implementation at the stated source location) |

Direct `CALL` targets: `D_transf`, `MODT`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
