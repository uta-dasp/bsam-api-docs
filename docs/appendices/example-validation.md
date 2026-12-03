# Synthetic elastic-cube validation

Validation date: **2026-12-03**. The original [elastic-cube.in](../../examples/elastic-cube.in) was executed with an existing local BSAM binary in an isolated scratch directory. The final deck completed successfully and reproduced the uniaxial elastic analytical solution. This validates this small model and these output conventions; it does not validate all documented solver features, every material/failure branch, or other executable builds.

## Reproducible identities

| Item | Identity |
|---|---|
| Solver | `bsam20_2026_08_27_9954027.exe` |
| Executable metadata | BSAM 2.4; build `08/27/2026 20:34:14`; Git hash `9954027`; Windows Intel build |
| Executable SHA-256 | `7ae34d9821c6fe017897b020d615bffa8a33f33f6d3734eba3fd5a435788fb2a` |
| Final input SHA-256 | `10c39639b021f3cb1c85db75dba15f1f7563dbfae48dca477576f41d111da8da` |
| Final listing SHA-256 | `74ca636647ea892be1dd238567655a9b8e852b5eac2af26c1517ec8afbcfb739` |
| Final step-10 Tecplot SHA-256 | `65a2435d4dac02fe39ac2b2e5b4a649183c6102c1e3516fbf993c77a7055fc7d` |
| Final process exit status | 0 |
| Final cube run wall time | approximately 0.3 seconds |
| Solver configuration | Numeric type 8 (PARDISO), two OpenMP threads, symmetric positive definite |
| Input format | `INPUT 3`; plural `MATERIALS`; one C3D8 element; four numbered node selections |

The executable, manuals, external model files and full runtime logs are not redistributed by this documentation repository. SHA-256 labels identify local evidence without implying that source and binary working trees were identical. The recorded metadata is the executable's own output.

The child process used the existing Intel compiler runtime at `C:/Program Files (x86)/Intel/oneAPI/compiler/2022.1.0/windows/redist/intel64_win/compiler`, prepended to its inherited `PATH` for that process only. Global environment settings were not modified. The executable used the already configured local licensing environment; no license material is included here.

## Numerical evidence

The unit cube has `E=1000`, `nu=0.25`, area 1, length 1, and final prescribed x displacement 0.001. The analytical solution is axial stress 1, axial strain 0.001 and transverse strains -0.00025, with loaded-end reaction magnitude 1.

| Quantity | Observed |
|---|---:|
| Final nominal load step | 10 |
| Saved converged-step Tecplot files | 10 |
| Final residual quantity printed at norm exit | `1.715538008059178e-33` |
| Right-face force `Fx` | 1 |
| Right-face displacement `Ux` | 0.001 |
| Axial stress at all eight exported nodes | 1 |
| Axial strain at all eight exported nodes | 0.001 |
| Both transverse strains at all exported nodes | -0.00025 |
| Largest magnitude of other exported stress components | 2.83e-16 |
| MIC / delamination / CDM output | all zero |

Comparisons against the text fields used absolute tolerance `1e-10`; the axial and transverse target values matched their printed decimal values. The listing contained `Exit by norm` and `END OF PROGRAM`. This is stronger evidence than exit status or output-file presence alone.

## Checks

| Check | Result |
|---|---|
| Driver reached END OF PROGRAM | PASS |
| Ten converged-step Tecplot files | PASS |
| Final field is load step 10 | PASS |
| Eight nodes, one element | PASS |
| Axial stress = 1 | PASS |
| Axial strain = 0.001 | PASS |
| Both transverse strains = -0.00025 | PASS |
| Other stress components near zero | PASS |
| MIC, delamination, CDM remain zero | PASS |
| Loaded-end Fx = 1 | PASS |
| Loaded-end Ux = 0.001 | PASS |

## Version-specific findings from bounded trials

- With only the inherited runtime environment, executable startup returned Windows `0xC0000135` before writing solver output. Adding the existing matching Intel runtime directory to the child process environment resolved startup.
- A one-thread deck repeatedly reread the first cluster and eventually returned an Intel access violation. This matches the reviewed `IAP_INI` logic: it repositions to `CLUSTERS` each iteration while its skip-previous-clusters branch is conditional on `max_threads > 1`. The final deck uses two threads and parsed exactly one cluster.
- Singular `MATERIAL` failed with `MATERIALS input block required`; the final deck uses the exact plural block required by `MAT_INI`.
- Named node sets were mapped to numbered `*SELECTION` records because boundary assembly uses the selection ID returned from the node-set mapping.

These findings document the available build. No BSAM solver source or existing engineering model was changed to obtain the result. See [Running and building](../guides/running-and-building.md) for the launch pattern and [Worked examples](../guides/worked-examples.md) for physical interpretation.
