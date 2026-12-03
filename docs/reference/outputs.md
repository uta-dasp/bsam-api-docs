# Outputs and result interpretation

Output requests belong to the `*output` subsection of a `BOUNDARY` definition. The initializer is `IBN_INI` (`bsam20/source/libbsam/ibn_ini.f90:1634–2007`); execution is `ibn_output` in `ibn_outputs.f90`. File writers are `out_datafile.f90` and `out_sheff.f90`.

## Output request types

```text
*output
type=data_file, clusters=all, format=tecplot, intermediate=0
type=sum_force, nsets=body.right
type=volume_average, elsets=body.all
```

This fragment requires the named model entities. The parser recognizes the first three characters of the type value: `dat`, `sum`, `vol`, `tra`, `cfv`. It stores at most ten tokens (five key-value pairs) per record. A `list` selection is followed by one or more records of qualified names, ending when the next output `type` record or a subsection/block keyword begins.

| Type | Fields | Defaults | Result |
|---|---|---|---|
| `data_file` | `clusters`, `format`, `intermediate`, `c_system` | `format=tecplot`, `intermediate=10`, global coordinates | Full field files for selected clusters. Explicitly provide `clusters`. |
| `sum_force` | `nsets`, `intermediate`, `c_system` | `intermediate=0`, global | Sum of nodal reactions and reported displacement average. |
| `volume_average` | `elsets`, `intermediate`, `c_system` | `intermediate=0`, global | Volume-weighted average stress/strain and total selected-cluster volume. See selection limitation below. |
| `traction_average` | `nsets`, `intermediate`, `c_system` | `intermediate=0`, global | Area-normalized traction and displacement/opening result on selected crack surfaces. |
| `cfv` | `elsets`, `intermediate`, `c_system` | `intermediate=0`, global | Critical failure volume processing; depends on appropriate constitutive/failure models. |

`c_system=material` assigns coordinate system 1; other values leave the default 0 (global). Prefix matching uses `c_sy` for the key and `mate` for its value. There is no general validation of all alternate coordinate system spellings.

Examples of selection syntax:

```text
type=data_file, clusters=list, format=para, intermediate=0
ply1 ply2
type=sum_force, nsets=list
ply1.loaded ply2.loaded
```

See [Geometry and clusters](geometry-and-clusters.md) for names and sets, and [Solver controls](solver-controls.md) for boundary/load definitions.

## File formats

| `format` | Implementation | Intended contents / limitation |
|---|---|---|
| `tecplot` | `out_datafile`, prefix `tec` | ASCII Tecplot field file. Current header handles brick, C3D4 and C3D10 element names. |
| `vtk` | `out_datafile`, prefix `vtk` | Legacy ASCII VTK unstructured grid; writer hardcodes eight-node hexahedron connectivity and cell type 12. Do not assume this branch supports tetrahedral output. |
| `para` | `out_sheff`, enabled by exact comparison | SHEFF binary output including enriched node/element twins and separate local/global fields. The exact produced extensions and container format belong to the linked SHEFF output implementation. |

The parser sets one global `paraview_output_flag` according to the **latest parsed** `format` value. `out_datafile` checks that flag after its `tec`/`vtk` work and calls `out_sheff`. Mixing several differently formatted data-file requests can therefore cause interactions between requests. Use one format per run when validating results; inspect actual artifacts before combining formats.

`para` is the actual SHEFF spelling. A generic value such as `paraview` does not trigger the exact `trim(t_string) == 'para'` comparison.

Evidence: `ibn_ini.f90:1814–1817`; `out_datafile.f90:91–158`, `:405–423`, `:488`; `out_sheff.f90:28–146`.

## Output cadence and filenames

For ordinary static steps, converged-step output is requested independently of the intermediate cadence. Additional fatigue restrictions in `ibn_output` mean full data output is called for `type60 < 2000`, every tenth value for 2000–99998, and values divisible by 6000 thereafter. Do not infer that every fatigue update has a full field file.

| `intermediate` value | Iteration behavior |
|---:|---|
| 0 | No intermediate nonlinear iteration output. Converged-step output still occurs. |
| Positive `n` | Every nth iteration. For data files, uses a stable name and overwrites the preceding intermediate file. |
| Negative `-n` | Every nth iteration using step/iteration-specific names. For Tecplot `.dat` files, these intermediate files are removed after the converged step. |

The execution test uses integer divisibility and nonzero cadence. Output timing does not certify convergence. Distinguish saved equilibrium steps from temporary iteration files.

| Artifact | Meaning |
|---|---|
| `<key>.lst` | Main listing: input summary, solver details, load history, iteration convergence, numerical result summaries and diagnostics. |
| `<step_prefix>_TP.dat` | Tecplot fields for a step; the actual prefix is set through `fnmtmp` by the driver. Local project examples use numbered step prefixes. |
| `<key>_TP.dat` | Overwritten intermediate Tecplot file when positive iteration cadence is enabled. |
| `<step_prefix>_#I#_<iteration>_TP.dat` | Temporary iteration-specific Tecplot field file when negative cadence is enabled. |
| `<step_prefix>.vtk` | Legacy ASCII VTK field output. |
| `*_vtk.tmp` | Temporary pieces concatenated by the legacy VTK writer; normally removed after successful concatenation. |
| `<key>.exit` | Runtime continuation/exit/stop control; see [solver controls](solver-controls.md#runtime-exit-file). |
| `<key>.dam`, `<key>.crk`, `<key>.ssn` | Names reserved by `VARNAM` for damage/crack/history-related paths. Availability and contents depend on activated analysis/restart/fatigue features. These names alone are not a universal restart schema. |

Filename evidence: `varnam.f90:214–229`; cadence and cleanup: `ibn_outputs.f90:63–134`; legacy writer: `out_datafile.f90:94–160`.

## Tecplot field columns

The header writes these columns in order. It uses original nodal coordinates and projected nodal results; nodal stress/strain fields are not raw integration-point values.

| Columns | Meaning | Units |
|---|---|---|
| `x y z` | Original nodal coordinates | length |
| `u v w` | Displacement components | length |
| `s11 s22 s33 s23 s13 s12` | Stress components in selected output frame | force/area |
| `e11 e22 e33 e23 e13 e12` | Strain components in selected output frame | dimensionless; component convention follows the FE result routines |
| `cluster` | Cluster ID | integer |
| `exclude` | Node/element exclusion-related indicator | flag |
| `step` | MIC initiation/step marker with zone-related bookkeeping | model history identifier |
| `MIC` | Projected matrix crack damage | damage indicator |
| `delam` | Projected delamination damage | damage indicator |
| `CDM` | Projected continuum/fiber damage | damage indicator |
| `moisture` (only for moisture analyses) | Nodal moisture field | diffusion model convention |

Do not interpret a single scalar damage value as a direct crack area, a fracture energy, or a universal failure index. Damage projection rules differ from the material/failure initiation calculations and enriched fields. Nodes belonging to distinct clusters can occupy identical coordinates and have different displacements/results.

Evidence: `out_datafile.f90:176–203` and the nodal writing loop.

## Legacy VTK arrays

The writer emits `DATASET UNSTRUCTURED_GRID`, point coordinates, connectivity and `POINT_DATA` with:

| Array | Components |
|---|---|
| `Displacement` | 3 real components |
| `Stress` | 6 real components |
| `Strain` | 6 real components |
| `Cluster` | 1 integer component |
| `Step`, `MIC`, `Delamination`, `CDM` | 1 real component each |
| `Moisture` | 1 real component, conditional |

Stress/strain/damage arrays use `FIELD` declarations rather than `TENSORS`. Read the six-component ordering from this page; a postprocessor cannot assume an arbitrary nine-component tensor. Connectivity is zero-based in the VTK file, while BSAM mesh input uses labels.

The ASCII VTK branch returns early for intermediate iteration output; its source comments about general intermediate files do not imply that this writer saves them.

Evidence: `out_datafile.f90:212–266`, `:404–423`.

## SHEFF enriched fields (`para`)

SHEFF output rebuilds node-twin results and exports original nodes, node twins, original elements or element twins as appropriate. This preserves crack enrichment that a single original-node field cannot represent.

The BSAM writer initializes displacement and DOF arrays, cluster/exclusion information, crack step/zone and MIC/phantom data, local and global stresses/strains, and delamination/CDM damage. The exact output property names are established by `out_sheff`; stress/strain names include `stress_local`, `stress_global`, `strain_local` and `strain_global`. It obtains element sizes through `GetElementSize`, unlike the fixed eight-node legacy VTK writer.

Type-101 cracking treats an original node as one of the node twins; type-201/301 cracking treats it differently. Consequently, point counts between field formats need not match. The writer currently obtains this original-node rule from the first crack object's type. For delamination, source comments explicitly note that there is no distinct node-twin delamination value and the original nodal value is reused. Interpret the output at the fidelity actually exported.

Evidence: `out_sheff.f90:77–96`, `:120–203`, `:211–690`, `:701–762`. The dependent SHEFF output library controls the binary storage layout.

## Summed force and displacement

For each selected node set, execution builds nodal results, computes reactions, and calls `fe_sum_loads`. The reported force is the sum across selected sets. The reported displacement is the **arithmetic average of the per-set displacement results**, dividing by the number of sets. It is not necessarily a node-count-weighted average across the union of all nodes. Overlapping sets can count the same reaction more than once.

The listing prints:

```text
Sum Force: cluster.set ...
Fx = ... , Fy = ... , Fz = ...
Ux = ... , Uy = ... , Uz = ...
```

Use reaction magnitude and sign with the imposed direction and constraints. For a displacement-controlled tension test, plotting the loaded-end reaction against its displacement produces the structural force-displacement response. Check global force balance using disjoint sets before interpreting stiffness reduction as damage.

Evidence: `ibn_outputs.f90:143–189`.

## Volume and traction averages

The volume output combines cluster-average stress/strain using `sum(value * volume) / sum(volume)` and prints total volume. Although input accepts `elsets`, the initializer collapses the selection to unique clusters, and execution calls `fe_vol_avg` on each whole cluster. It does not pass the selected element-set ID to that calculation. **Do not use this output as an arbitrary element-subset average in this snapshot.** Its coordinate option is stored, but the execution block does not use that stored `c_system` when calling `fe_vol_avg`; verify the FE routine's frame.

Traction average uses `FE_avg_traction`, selected node sets and the cluster's first crack ID, sums load-like quantities and normalizes by total area. The selected sets should identify the intended crack/interface surface. A boundary node selection unrelated to the intended crack geometry can give an unhelpful average. Critical failure volume output similarly requires an appropriate failure model and whole-cluster interpretation of the deduplicated selections.

Evidence: `ibn_ini.f90:1911–1968`; `ibn_outputs.f90:197–244` and following traction/CFV branches.

## Assessing a completed run

1. Confirm input path, BSAM version/hash, selected solver and matrix type in the listing.
2. Check the expected load target and final reported step, including adaptive cutbacks.
3. Read convergence and termination messages; a field file or zero process exit status is insufficient by itself because Fortran `STOP` paths vary.
4. Check reaction balance and displacement magnitude before damage interpretation.
5. Check that the selected coordinate frame, output format and cluster/set scope match the engineering question.

The documentation's source review does not certify numerical results from pre-existing project files. Those files are evidence of input practice and artifact naming, as recorded in the [input corpus](../appendices/input-corpus.md).
