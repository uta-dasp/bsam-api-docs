# Worked examples and baseline selection

The local computer contains historical BSAM example decks, current project decks and regression inputs. Their presence establishes example input practice, not current numerical verification. This guide identifies useful baselines and explains how to change them deliberately. The full inventory and hashes are in [Input corpus](../appendices/input-corpus.md).

No full proprietary project mesh is copied into this documentation repository. The compact example [elastic-cube.in](../../examples/elastic-cube.in) is an original synthetic model assembled for this reference and was run successfully with the local BSAM 2.4 executable. See the exact executable/input identity and numerical checks in [Example validation](../appendices/example-validation.md).

## Single-element elastic cube

The example defines a unit cube, one C3D8 element, one isotropic material, a constitutive model and five displacement conditions. At `x=0`, x displacement is zero; at `x=1`, x displacement is 0.001. Additional y/z conditions remove the transverse rigid body modes while allowing Poisson contraction. Numbered selection records map the four named node sets to the selection objects used by the boundary implementation.

The material has `E=1000`, `nu=0.25`, zero thermal expansion and illustrative high strengths. A ten-step ramp with `incr=0.1` gives a nominal final axial strain of 0.001. Under uniform small-strain isotropic response with free transverse contraction, the analytical axial stress is `E * strain = 1` and the magnitude of the unit-area axial reaction is 1. The actual run reached step 10 and reported `Fx=1` and `Ux=0.001` on the right face. Exported nodal axial stress was 1, axial strain was 0.001, and both transverse strains were -0.00025, matching the analytical expectation to printed precision.

The example requests **two threads** because the reviewed source/local executable's single-thread cluster scanner repeatedly restarts the `CLUSTERS` block. This was reproduced with a one-thread trial; see the validation report. The four named node sets have numbered `*SELECTION` mappings required by the current boundary implementation. `MATERIALS` is plural, as required by `MAT_INI`, even though several older local decks use singular `MATERIAL`.

Launch after creating an output directory:

```powershell
$bsamExe = 'D:\path\to\bsam.exe'
$exampleDirectory = 'D:\path\to\bsam-api-docs\examples'
$resultDirectory = 'D:\results\elastic-cube'
New-Item -ItemType Directory -Path $resultDirectory -Force | Out-Null
& $bsamExe -I $exampleDirectory -O $resultDirectory elastic-cube
```

Check the listing reports the intended material/constitutive associations and ten nominal increments. Read the `cube.right` reaction and displacement; check signs against the reaction convention. The field should be uniform away from any numerical projection effect in this one-element model. Interpret the test as an elastic patch check, not a fracture or mesh-convergence validation.

## Local two-ply cube baseline

Local source example: `bsam20/regression_tests/input_files/Basic/SmallCube_Elast_2020.in`.

This compact two-cluster deck contains explicit cluster node/element definitions, `ply1`/`ply2` names, node sets, boundary conditions, a penalty connection and an incremental static load. It uses `INPUT 3`, legacy numeric `SOLVER 8`, and the current named boundary subsections. It is a better starting point for understanding intercluster references than the much larger OCT meshes.

The source file also retains many failure/material/crack entries even when its filename says elastic. Read actual activated constitutive and connection records before classifying a run. A filename does not prove the absence of damage.

Workflow:

1. Copy the authorized deck and any companion files into a separate study directory.
2. Capture solver version/hash and run into a new result directory.
3. Read `*boundary conditions`, then resolve every `ply.set` reference to the actual node set.
4. Read `*connections`, trace the constitutive ID to its material/failure entries, and inspect interface orientation.
5. Compare loaded-end forces and displacements after convergence.

For the solver-only variant, `SmallCube_Delam_cluster_solver.in` is a local example of cluster sparse solver selection. It is not a guarantee that the installed binary has MPI support.

## Square-panel damage sequence

Local family: `bsam20/regression_tests/input_files/Basic/SquarePanel_*.in`.

| File family | Intended study suggested by name | What to inspect |
|---|---|---|
| `SquarePanel_Elast.in` | Elastic baseline | Constitutive IDs, imposed loading, constraints and no active damage law. |
| `SquarePanel_MIC.in` | Matrix-induced cracking | CRACK entries, crack capacities/spacings, MIC constitutive associations. |
| `SquarePanel_Delam.in` | Delamination | Interface material, cohesive failure and master/slave connection selections. |
| `SquarePanel_CDM.in` | Continuum damage | Constitutive/failure selection and stiffness degradation options. |
| `SquarePanel_MIC+CDM+Delam.in` | Combined damage mechanisms | Shared material/constitutive IDs, interactions, increment/convergence requirements. |
| `SquarePanel_Comp_Delam.in` | Compression/interface response | Sign of prescribed loading and compressive/contact/cohesive branch. |
| `SquarePanel_5x5_*.in` | Reduced panel mesh | Mesh counts and whether boundary selections represent the same geometry as the larger baseline. |

Use one physical change at a time when studying failure mechanisms. Increases in mesh resolution, changes in crack spacing, and changes in constitutive law each alter a different part of the problem. The source input corpus is a comparison resource, not a substitute for convergence studies or experiment.

## Open-hole and OCT models

Local open-hole family: `OpenHole_MIC+CDM+Delam.in` and `_9.in` under the same Basic regression folder. These illustrate larger combined-damage models. Confirm whether the `_9` variant changes solver configuration by reading its `SOLVER` block; do not infer the entire difference from its name.

Local OCT family: nineteen decks in `bsam20/examples`, with names such as `OCT2C.in`, `OCT2M.in`, `OCT2F.in`, `OCT4C.in` and `OCT4BC.in`. These are large mesh/damage examples, approximately 2–19 MB each. Many use historical block spellings and numeric controls. Read `INPUT`, top-level cluster/approximation syntax, boundary syntax and solver choices against the current parser before attempting them. The `ND` suffix suggests a variant but is not used here as a claim about activated physical behavior without inspecting its contents.

## Moisture coupling

Local example: `bsam20/regression_tests/input_files/Moisture/moisture-test.in`. Its neighboring `moisture_utilities` directory includes Python conversion utilities. Moisture analysis is coupled through `moisture.f90` and writer-triggered exchange with an external diffusion program; the deck alone is not a self-contained demonstration if that program/environment is absent.

Retain the external utility versions, their input/output paths, moisture units and transport parameters alongside the BSAM model. Read [Physics and literature](physics-and-literature.md) and the moisture block reference before interpreting hygrothermal stress or field output.

## Project models as evidence

Local project families `projects/notch_v1` and `projects/TriC_v311` supplied additional examples of named node/element sets, repeated ply clusters, static loading, numerical controls and saved Tecplot files. They also contain changed/generated variants and historical outputs. This guide does not claim those outputs correspond to the current executable or the present versions of their decks.

For any project-derived study, establish input/executable/result provenance before making a quantitative comparison. The inventory hashes in this repository identify the reviewed deck bytes; an old `_TP.dat` with a similar basename is not automatically a result of those exact bytes.
