# `source/libbsam/solvers.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `cf1553762e98f4b9998d0df4a0d16678a55b2f5a0118029b22636a42517ee397`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [root_solvers](#routine-root_solvers-45) | `external` | 45 |
| [non_root_solvers](#routine-non_root_solvers-122) | `external` | 122 |

<a id="routine-root_solvers-45"></a>
## `root_solvers`

Source: `source/libbsam/solvers.f90:45` through line 118. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE root_solvers (solve_id, neq, ncoeff,LS, LSIND, RIG, DLOAD, ATERM, nrhs, control)
```

**Purpose (source comment):** Interface module for @ref solvers_m::root_solvers and @ref solvers_m::non_root_solvers

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `solve_id` | `INTEGER :: solve_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `neq` | `INTEGER, INTENT(IN) :: neq` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of equations in the linear system Ax = b  (A is neq x neq) |
| `ncoeff` | `INTEGER, INTENT(IN) :: ncoeff` | `IN` | `scalar / see type` | required / not marked OPTIONAL | # of nonzero entries in the rigidity matrix A |
| `LS` | `INTEGER, INTENT(INOUT) :: LS(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Row pointer for A |
| `LSIND` | `INTEGER, INTENT(INOUT) :: LSIND(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Column index pointer for A |
| `RIG` | `REAL(8), INTENT(IN) :: rig(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Value array for A corresponding to entries in @bp{ja} |
| `DLOAD` | `REAL(8), INTENT(IN) :: dload(1)` | `IN` | `(1)` | required / not marked OPTIONAL | Right-hand side load vector(s) (b is neq x nhrs) |
| `ATERM` | `REAL(8), INTENT(INOUT) :: ATERM(1)` | `INOUT` | `(1)` | required / not marked OPTIONAL | Solution vector(s) (neq x nhrs) |
| `nrhs` | `INTEGER, INTENT(IN) :: nrhs` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Number of right-hand side vectors to solve for (typically 1 for us) |
| `control` | `INTEGER, OPTIONAL :: control(4)` | `not declared` | `(4)` | optional; see declaration | (optional) Array of flags for changing solver control |

Direct `USE` dependencies: `cluster_solver`, `iso_c_binding`, `sheff_solvers_mod`, `solve_m`, `sys`.

Direct `CALL` targets: `cluster_i`, `pardiso_i`, `PAUSE`, `solve`, `TIMING`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-non_root_solvers-122"></a>
## `non_root_solvers`

Source: `source/libbsam/solvers.f90:122` through line 149. Scope: `external`. Kind: subroutine.

```fortran
subroutine non_root_solvers(solve_id, cluster_control)
```

**Purpose (source comment):** Wrapper to call cluster_i for non_root ranks

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `solve_id` | `INTEGER :: solve_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_control` | `INTEGER :: cluster_control(4)` | `not declared` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `cluster_solver`, `sheff_solvers_mod`, `solve_m`.

Direct `CALL` targets: `non_root_cluster_i`, `solve_non_root`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
