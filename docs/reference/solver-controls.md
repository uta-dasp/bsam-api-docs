# Solver and boundary controls

This page documents the current `SOLVER` and `BOUNDARY` input interfaces. Coordinates and displacements use the model's length unit; stresses, forces and energies must use the corresponding consistent units. BSAM does not select a unit system for the user.

Source authority: `bsam20/source/libbsam/solve_ini.f90`, `ibn_ini.f90`, `ibn_ini_tools.f90`, `ibn_load_icrement.f90`, `ibn_load.f90` and `ibn_dis.f90`. A source location below identifies this local BSAM source snapshot, not an HTTP API endpoint.

## SOLVER: numerical linear system solver

The linear solver acts inside the structural iteration. Selecting PARDISO does not make a damage analysis linear. The nonlinear load history, damage evolution and convergence criteria belong to `BOUNDARY`.

### Current keyword format

```text
SOLVER
*type = pardiso
n_threads = 1
matrix_type = indefinite
END SOLVER
END
```

This is a block fragment. `END SOLVER` terminates the parameter loop; the trailing `END` lets the outer loop finish scanning solver definitions. The outer loop also exits when the following line is not `*type`. Use a separate `END SOLVER` after **each** solver definition. A bare `END` inside the parameter loop is unrecognized and does not terminate it. Some old source comments show that shorter terminator, but the parser explicitly checks `end solver`.

`PARSE_OPT` splits each line at its first `=`, trims both parts, and lowercases **both** option and value. This also lowercases the content of `petsc_opts` and `debug_opts`. Its input dummy is 150 characters even though `SOLVE_INI` reads into a 350-character buffer: long option lines need particular care. Unknown options produce warnings; unsupported solver types stop execution.

| Field | Type | Meaning and accepted values | Default / limitation |
|---|---|---|---|
| `*type` | string | `pardiso`, `cpardiso`, or `sheff` | First solver is initialized as `pardiso`; supply a solver definition explicitly. |
| `n_threads` | integer | OpenMP thread count for PARDISO/cluster PARDISO | First solver starts at 1. Requests above `omp_get_max_threads()` are reduced to that maximum. No explicit lower-bound validation is visible. |
| `matrix_type` | string | `indefinite` gives MKL type -2; `unsymmetric` gives type 11 | First solver starts at type 2, symmetric positive definite. Other values leave the existing type unchanged. |

The first solver receives explicit parameter defaults. The code allocates subsequent solver parameter arrays without assigning all three defaults again. Therefore, give every relevant parameter for every additional direct solver and verify the listing; do not assume first-solver defaults propagate. A build compiled without MPI changes `cpardiso` to `pardiso` with a warning. The local build's single-thread cluster reader has a separate defect; the [validated cube](../appendices/example-validation.md) uses two threads to avoid it.

Evidence: `SOLVE_INI`, `solve_ini.f90:241`; defaults at approximately lines 285–292, direct solver options at lines 375–429.

### SHEFF solver parameters

```text
SOLVER
*type = sheff
backend = mkl
solver = cg
preconditioner = jacobi
relative_tolerance = 1e-8
maximum_iterations = 1000
END SOLVER
END
```

| Field | Type | Default | Meaning |
|---|---|---|---|
| `backend` | string | `mkl` | Backend passed to the linked SHEFF solver implementation. Source comments also describe `petsc`; availability depends on the linked build. |
| `solver` | string | `cg` | Method passed through to SHEFF; source examples name `cg` and `gmres`. |
| `preconditioner` | string | `jacobi` | Preconditioner passed to SHEFF. Source examples mention Jacobi, ILU0, ILUT and SSOR, but backend compatibility must be checked in that build. |
| `relative_tolerance` | real | `1e-8` | Relative tolerance of the linear iterative solver, distinct from boundary equilibrium convergence. |
| `maximum_iterations` | integer | `1000` | Linear iterative solver iteration limit. |
| `petsc_opts` | string | empty | Options passed to the PETSc implementation. Parsing lowercases the value. |
| `debug_opts` | string | no explicit initialization here | Optional backend debug options. |

The actual parser recognizes `preconditioner`, **not** the `pc` spelling in some source comments. `n_threads` and `matrix_type` belong to the direct-solver branch; they are not recognized in the SHEFF branch. SHEFF starts with the OpenMP maximum thread count. The BSAM parser does not validate the full backend-specific option vocabulary; it passes these fields to `solve(...)` in the linked SHEFF module.

In the inspected local `bsam_sheff_interface/source/Solvers.cpp`, the MKL backend compares GMRES choices against the strings `gmes` and `fgmes`, rather than `gmres`/`fgmres`. That is a source spelling discrepancy: the backend can reject a correctly spelled `gmres` request even though source examples suggest it. This statement concerns that MKL implementation, not PETSc's option vocabulary.

Evidence: `solve_ini.f90:435–499`; dispatch in `solvers.f90`, `SOL_SYS`.

### Legacy numeric format

```text
SOLVER
8
1
*indefinite
END SOLVER
```

| Record | Type | Meaning |
|---|---|---|
| 1 | integer | 8 = MKL PARDISO, 9 = MKL cluster sparse solver. Other positive values stop. A nonpositive value returns from the legacy initializer. |
| 2 | integer | Thread count, described as a dummy for type 9 in source comments. The count still reaches the subsequent OpenMP setup. |
| 3, optional | token | First three characters `*in` select symmetric indefinite; `*un` select unsymmetric. Otherwise the record is backspaced. |

Types 8/9 remain present in many local decks. This solver numbering is independent of `INPUT` format type 3.

### Solver scheduling

Inside `BOUNDARY`:

```text
*solver schedule
2
```

Schedule 1 always chooses solver definition 1. Schedule 2 chooses solver 1 for iteration zero and solver 2 for subsequent iterations. Other schedule IDs stop. Define both solvers before using schedule 2. The schedule is an integer record following the `*solv...` keyword, not a key-value record on the same line. Evidence: `SOLVER_SCHEDULE`, `solve_ini.f90:8`; `IBN_INI`, `ibn_ini.f90:256`.

## BOUNDARY: a structural boundary value problem

```text
BOUNDARY
*type
mechanical
*status
new run
*name
tension
*boundary conditions
type=disp, comp=x, name=left, value=0, nset=cube.left
type=disp, comp=x, name=right, value=0.001, nset=cube.right
*loading sequence
type=static, name=ramp, nstep=2, incr=0.5
*convergence
relative=1e-6
maxiterations=100
*output
type=data_file, clusters=all, format=tecplot, intermediate=0
END BOUNDARY
```

This fragment assumes the referenced clusters/node sets and all other necessary constraints exist. Multiple problem definitions may occur in the block, separated by another `*type`; each is solved by the main program in sequence. There is no general guarantee that damage history is reset between problems: use status deliberately.

### Problem metadata and selection

| Keyword / record | Type | Meaning |
|---|---|---|
| `*type`, next record `mechanical` | string | Type 1: mechanical problem. Matching uses the first four characters. |
| `*type`, next record `thermal` | string | Type 2: thermal/mechanical problem; immediately follow with a real temperature record. |
| `*type`, next record `contact` | string | Maps to type 3, but current outer `SELECT CASE` only implements 1 and 2; it reaches the unsupported-type error. Contact *connections* within a mechanical problem are a separate feature. |
| Optional flags record immediately after type/temperature | tokens | Presence of `GEO_NL`, `FIBER_ROT`, `DLM_NORMAL_ROT`, `MIC_NORMAL_ROT` enables the corresponding geometry/fiber/interface-normal/crack-normal updates. These flags are searched with `FIND_VALUE`. |
| `*geo_nl` | flag | Enables geometric nonlinearity. |
| `*name`, next record | string | Problem name; default `boundname<i>`. Avoid top-level reserved block names. |
| `*status`, next record | string | Prefix `rest` sets restart (`run_option=1`); prefix `no` sets new run without damage/restart output (`-1`); any other value, e.g. `new run`, sets new run (`0`). |
| `*clusters`, following list records | names | Restricts the problem to selected clusters. Defaults to all clusters. Up to ten names are collected from each line. Ends at another `*` keyword or `end`. |
| `*connections` | records | Intercluster coupling; see [Connections](connections.md). |

The stored default status text is `restart`, while `run_option` is initialized to **0**. Supply `*status` explicitly; the text default does not establish restart behavior. Problem names are checked against the exact reserved tokens in the source, including `INPUT`, `SOLVER`, `BOUNDARY`, `CLUSTERS` and material/function block names.

Evidence: `IBN_INI`, `ibn_ini.f90:119–372`.

### Boundary condition records

Ordinary records contain five key-value pairs:

```text
type=disp, comp=x, name=hold_left, value=0, nset=body.left
```

| Argument | Type | Required meaning |
|---|---|---|
| `type` | string | Boundary condition behavior; see table below. |
| `comp` | string | Component selector: `x`, `y`, `z`, `xy`/`yx`, `xz`/`zx`, `yz`/`zy`, or any permutation of `xyz`. |
| `name` | string | Unique boundary condition name within this problem. Used by load-history `change` records. |
| `value` | real | Base magnitude; loading multiplies it by the stage increment. Units depend on `type`. |
| `nset` | qualified name | `cluster.node_set`; both parts must exist, and the cluster must belong to this boundary problem. |

The storage/parser is sized to ten tokens, i.e. five pairs. Supply all five fields explicitly. Unknown keys stop. Unsupported component strings have no explicit fallback in `component2id`, so they must not be used. Two conditions with the same name stop initialization.

| `type` prefix | Internal ID | Meaning and magnitude units |
|---|---:|---|
| `disp` | 2 | Prescribed displacement; length. These DOFs are eliminated from the unknown displacement system by `IBN_Bconditions`. |
| `shift` | 3 | Displacement shift loading; length. It has its own loading path and does not receive type-2 elimination in `IBN_Bconditions`; do not assume it has identical constraint behavior. |
| `stress` | 1 | Surface traction magnitude; force/area. The loading routine integrates over the selected surface. |
| `force` | 10 | Concentrated nodal loading; force **per selected DOF**. The implementation sets each selected force weight to one; it does not divide a total force across the node set. |
| `off` | 0 | Inactive boundary condition. |
| `temperature` | 5 | Temperature loading handled by the thermal loading path. Its physical interpretation also depends on thermal expansion coefficients/reference temperatures. |

Rigid body motion must be restrained. A nonzero force/traction on a body without enough independent displacement constraints can produce a singular matrix. Prescribing the same DOF in overlapping node sets also requires care.

Evidence: `ibn_ini.f90:372–535`; `component2id`, `ibn_ini_tools.f90:754`; `IBN_LOAD`, `ibn_load.f90:151–225`; `IBN_Bconditions`, `ibn_Bconditions.f90:125`.

### Global-local boundary data

The `global` key loads a named file relative to the input directory. It is an alternative source of nodal boundary data, not a new top-level block. The file contains:

```text
number_of_records
cluster_id nset_id node_id x y z u v w f1 f2 f3
... one row per record ...
```

The first three entries of each row are integer IDs; the remaining nine are real coordinates, displacements and forces. Cluster IDs refer to BSAM's cluster array, and the code rejects a cluster number above the known count. This is different from the ordinary string `nset=cluster.label` interface. The parser stores coordinates as well as imposed fields for subsequent mapping. Preserve the exporting model's set/cluster numbering. Evidence: `ibn_ini.f90:465–512`.

## Loading sequence

A loading stage is identified by an `nstep` field. Each stage needs `type`, `name`, `nstep` and the relevant load parameters. Do not omit `incr`: the parser does not establish a safe per-record default for every temporary used here.

| Field | Type | Meaning |
|---|---|---|
| `type=static` | enum | Quasistatic load stage. |
| `type=fatigue` | enum | Three-dimensional fatigue branch. |
| `type=2dfatigue` | enum | Two-dimensional fatigue branch (`2dfa` prefix). |
| `type=reduced_fatigue` | enum | Reduced fatigue branch (`redu` prefix). |
| `name` | string | Human-readable stage name. |
| `nstep` | integer | Nominal step count; stages receive consecutive global step ranges. |
| `incr` | real | Nominal multiplier applied to base boundary magnitudes each step. For ordinary positive static increments, target stage load is `nstep * incr`. |
| `maxcycle` | real | Fatigue maximum cycle increment parameter (`Cur_t_incr` at execution). |
| `mincycle` | real | Fatigue lower cycle increment parameter (`min_time` at execution). |
| `R` | real | Fatigue load ratio passed to fatigue state. |
| `inicycle` | real | Initial-cycle increment parameter. Positive values change the stage time target to `nstep * inicycle`. |
| `block` | integer / marker | Marks repeated blocks of stages. See below. |

Input records contain at most eighteen tokens (nine pairs). A simple ramp:

```text
*loading sequence
type=static, name=ramp, nstep=10, incr=0.1
```

A two-stage unload/reload pattern uses `change` records immediately after each stage header:

```text
type=static, name=unload, nstep=5, incr=0.2
change=right, type=disp, value=0
type=static, name=reload, nstep=5, incr=0.2
change=right, type=disp, value=0.001
```

This is a grammar illustration; the actual displacement state accumulated across stages must be assessed for the chosen controls. `change` must name an existing boundary condition. It accepts `value`, `type` (`disp`, `stress`, `force`, `off`), and fatigue `maxcycle`, `mincycle`, `R`. A positive `maxcycle` assigns change type 20, negative type 21. Missing type/value are intended to inherit the existing boundary condition; for clear input, specify both. Current code explicitly allocates change arrays only for static and regular fatigue types 2/3. `change` support for the 2D/reduced branches is not established by this initializer.

Repeated loading: a `block` value on a stage marks a block boundary and repetition count. The parser tracks an opening and closing marker, uses the closing count when they differ, and assumes the last stage closes an unclosed block. It expands the stages into the internal load list; repeated names acquire suffixes. This is parser behavior, not a general nested-block language. Prefer established local fatigue patterns for repeated blocks and inspect the expanded listing.

Execution notes: current `ibn_load_type_increment` takes `R` for regular/reduced fatigue from the first fatigue record, and reduced fatigue also obtains `inicycle` from the first record. Later per-stage values therefore must not be assumed to override those globals without checking the execution path.

Evidence: `ibn_ini.f90:943–1385`; `ibn_load_icrement.f90:25–145`; stage target in `ibn_dis.f90:518–546`.

## Convergence and increment controls

```text
*convergence
relative=1e-6, absolute=1e-10
maxiterations=100
it_reset=25
d_reset=0.5
it_optimum=8
d_min=0.01
d_max=1
```

The convergence scanner makes twelve passes and identifies options by their first four characters. Numeric values are read from the second delimited token. For reliability, put each control on its own line, apart from the explicit `relative`/`absolute` pair supported by the parser. The spellings in the following table are mnemonic full spellings; the **prefix** is what the current source actually accepts.

| Control prefix | Storage | Initial value | Meaning in current source |
|---|---|---:|---|
| `rela` | `converg` | `1e-3` | Relative convergence multiplier. |
| `abso` | `absolute_converg` | `1e8` | Absolute threshold on the squared residual-like quantity in the iteration loop. |
| `maxi` | `max_itter` | 20 | Maximum nonlinear iteration count. |
| `mint` | `mintime` | 1 | Minimum time/cycle-related control used by the nonlinear driver. |
| `inve` | `invert` | -1 | Stiffness inversion scheduling control. Invalid integer falls back to -1 with a message. |
| `d_in` | `ini_dtime` | no assignment in this initializer | Initial increment field. Presence in parser alone does not establish use by every current execution path. |
| `it_r` | `numtimee` | 5000 | Iteration threshold for increment-reset logic. |
| `d_re` | `re_ratioo` | -1 | Reset/cutback factor; negative default disables the associated reset option. |
| `d_mi` | `dtime_minn` | 0 | Lower bound on the adaptive load increment multiplier. |
| `it_o` | `min_load_iterr` | 5000 | Desired/optimum iteration count for increment adaptation. |
| `d_ma` | `max_d_timee` | 1 | Upper bound on the adaptive load increment multiplier. |
| `fati` | `fatigue2D3DD` | no assignment here | Fatigue branch control field. Interpret with the corresponding fatigue implementation. |
| `D_AA` | `AA` | 0 | Anderson acceleration flag/value; source comments describe 1 as prediction and 2 as correction. The `FIND_VALUE` call reads the initial list-directed token: use `D_AA=1` without internal spaces. |

`relative` and `absolute` can be read from a shared record. If only an absolute threshold is supplied, the parser assigns `converg=10`, disabling the relative branch of the threshold calculation. `DIVERGENCE` is searched on a relative/absolute record and defaults to `1e6`.

The current iteration computes:

```text
threshold = sqrt(absolute_converg)
if converg < 1:
    threshold = min(threshold, converg * sqrt(initial_residual))
converged_by_norm = current_residual < threshold**2
```

Thus a relative input of `1e-3` corresponds to a threshold proportional to `1e-6` times the initial **squared** residual measure. Do not interpret `absolute` as a displacement tolerance. The printed listing labels `Initial`, `Current`, `Relative`, and `Absolute` reflect these quantities. Divergence stopping additionally requires iteration > 5 and `current_residual > 10e13` in this snapshot, so it is not determined by the ratio alone.

When increment adaptation is enabled and a step converges under the permitted reset conditions, the code forms `2**(1 - iteration_count / optimum_iterations)` and clamps the resulting multiplier by `d_min`/`d_max`. Damage growth, cutback conditions and convergence histories affect whether this update occurs.

Evidence: `ibn_ini.f90:1386–1631`; initial controls at lines 174–208; threshold and adaptation at `ibn_dis.f90:1838–1881`.

## Energy/damage control

The separate `*G-control` record enables damage/energy control. Its delimited token names are compared using four-character strings, so full names are recognized through their first four characters.

| Token prefix | Argument | Effect | Initial value |
|---|---|---|---|
| `UPDATE` (`UPDA`) | none | Enables `G_update`. | false |
| `DAMPING` (`DAMP`) | none | Enables `G_damping`. | false |
| `G_ITER` (`G_IT`) | integer | Maximum control iterations. | 1000 |
| `G_THRESHOLD` (`G_TH`) or `GMIN` | real | Minimum damage/energy increment exit threshold. | 0 |
| `GMAX` | real | Maximum damage/energy increment exit threshold. | `1e9` |
| `GTHR` | real | Active increment-control target `DGmax`. | 0 |
| `NO_D...` | none | Disables the damage lock. | lock initially true |

These are global control values for the boundary problem, not the material fracture toughness entries. Their detailed scale follows the driver energy calculation. Combining UPDATE with zero `DGmax` prints an incompatibility message. The old `g-co...` form in `*convergence` mainly turns on the flag and backspaces the record; the separate `*G-control` path contains the actual parameter parsing. Prefer that path. Evidence: `ibn_ini.f90:219–254` and the `G_contr` branches of `ibn_dis.f90`.

## Runtime exit file

`IBN_iter_stop` creates `<output_key>.exit`. Its first integer record means 0 = continue, 1 = exit the iteration loop, 2 = stop the program. The driver writes an initial zero before polling. Setting 2 causes `STOP "PROGRAM STOPPED BY USER"`; setting 1 should not be interpreted as an equilibrium convergence certificate. Evidence: `ibn_iter_stop.f90`.

For output definitions, field meaning and interpretation, continue to [Outputs](outputs.md). For a complete launch workflow, see [Running and building](../guides/running-and-building.md).
