# Running and building BSAM

BSAM reads a text input deck and writes solver/result files. Its principal integration interface is the executable plus this file format. There is no HTTP service or documented Python package required for these workflows.

The source baseline documented here declares **BSAM 2.4** in `bsam20/CMakeLists.txt` and has source HEAD `9954027f1c325c63d58aeb836e8fec41a4b363af`. A locally installed executable can have a different build date/hash or contain a different working-tree state. Capture the executable's own metadata before comparing results.

## Command-line API

The parser is `VARNAM` in `bsam20/source/libbsam/varnam.f90:11–244`. In the following commands, `bsam` stands for the actual executable name/path. Local filenames include version/build information and need not literally be `bsam.exe`.

```powershell
& 'D:\path\to\bsam.exe' --version
& 'D:\path\to\bsam.exe' --hash
& 'D:\path\to\bsam.exe' -I 'D:\models\cube' -O 'D:\results\cube-run-01' cube
```

The final positional argument is a **basename**; the parser constructs `<input_directory>/<basename>.in`. A final lowercase `.in` extension is removed automatically. Paths belong in directory options, not in the basename. With no basename, the program prompts interactively. The last positional argument wins if several are supplied.

| Option | Argument | Behavior |
|---|---|---|
| `-h`, `--help` | none | Print usage and stop. |
| `-v`, `--version` | none | Print BSAM version, compiler information and build date, then stop. |
| `-d`, `--date` | none | Print build date and stop. |
| `-H`, `--hash` | none | Print source Git hash and stop. Uppercase `H` is distinct from help. |
| `-I`, `--in_dir` | directory | Directory containing input deck and relative companion files; defaults to working directory. |
| `-O`, `--out_dir` | directory | Directory for output artifacts; defaults to working directory. |
| `-IO`, `--io_dir` | directory | Set both input and output directory. |
| `-f`, `--file` | none | Read the basename from the first text record of a file named `input_deck` in the **working directory**. It does not take a filename argument. |
| positional basename | string | Input deck basename; e.g. `cube` or `cube.in`. |

Arguments are compared case-sensitively. Directory options consume the following argument; provide it explicitly. Unrecognized dash options print a diagnostic but do not necessarily terminate immediately. Avoid relying on undocumented flags.

`--help`, `--version`, `--date` and `--hash` return before the ordinary welcome/license path in the source parser. A normal run calls the linked licensing module; distribution builds can require an appropriate license. This documentation does not distribute or generate licenses.

## A repeatable run directory

Create the output directory before starting to avoid an interactive creation prompt:

```powershell
$bsamExe = 'D:\path\to\bsam.exe'
$modelDirectory = 'D:\models\cube'
$resultDirectory = 'D:\results\cube-run-01'
New-Item -ItemType Directory -Path $resultDirectory -Force | Out-Null
& $bsamExe -I $modelDirectory -O $resultDirectory cube
```

Input-side includes and global-local data are generally resolved against `in_dir`. Keep the deck and companion meshes/tables/scripts together or preserve the paths used by their parsers. Output files can reuse existing names: separate result directories make source/executable/input changes assessable.

The program uses shared temporary names such as `nodes_vtk.tmp` inside its output directory. Concurrent independent runs should use separate output directories. An absolute basename is not a replacement for `-I`: `VARNAM` prepends `in_dir` when forming the input filename.

To use `-f`, create `input_deck` with the basename on its first record, then launch from that file's directory. `-f` always opens that exact working-directory filename even when `-I` is supplied.

## Threading and MPI

PARDISO uses the `n_threads` setting, or the numeric-format thread record, from [SOLVER](../reference/solver-controls.md). BSAM calls `omp_set_num_threads` and disables MKL dynamic adjustment. Requests above the current OpenMP maximum are reduced by the initializer. Available resources also depend on the process environment and runtime installation.

The documented local build has a single-thread cluster-scanning defect: `IAP_INI` repositions to the start of `CLUSTERS` on every loop but skips previously read clusters only when the thread count exceeds one. The one-thread trial repeated the first cluster until an access violation. The supplied cube requests two threads and completed successfully. Treat this as a version-specific workaround, not a general requirement of finite element analysis. See [Example validation](../appendices/example-validation.md).

For this machine's older Intel-built executable, the child process also needed the installed Intel 2022.1 compiler runtime directory on `PATH`. The inherited `latest` paths referred to a different runtime layout. A missing runtime DLL produced Windows status `0xC0000135` before any BSAM text or output files. Use the runtime matching the executable; there is no need to modify global environment settings merely to run an isolated check.

MPI primarily serves cluster sparse solver work. The main program starts MPI, lets rank zero process most model data, reads solver configuration on all ranks, broadcasts required information, solves each boundary problem and finalizes MPI. A typical launch shape, when the executable is built with MPI and the matching MPI runtime is configured, is:

```text
mpiexec -n 2 bsam -I model-directory -O result-directory model
```

This is a launch pattern, not a claim that every installed `mpiexec` is compatible with every local BSAM executable. Use the MPI implementation linked by the build. Non-MPI builds downgrade cluster PARDISO selection to PARDISO. Process count and OpenMP thread count are separate resources.

Evidence: `source/bsam/mainf1.f90:29–139`, `solve_ini.f90`, and `mpi_util.f90`.

## Required input format and initialization

Use:

```text
INPUT
3
END INPUT
```

The current `INP_INI` scans for `INPUT`, reads type 3, requires that format, and internally maps it to the non-sequential block scanner. Old examples or comments showing `INPUT / 1 / END` do not override this check. If the block is missing, the legacy sequential fallback exists, but it is not the recommended path for the current model interface.

The current driver initializes, in order: input format; solver; user functions; moisture; clusters/FE mesh; boundary problems; constitutive models; tables; distributions; materials; failure models; USER values; cracks. It then runs each boundary problem through `IBN_DIS`. The input deck is scanned by block name, so the textual order of top-level blocks can differ from this execution order. Internal records within each block remain ordered.

## Building from the available source

These are source-snapshot requirements, not a promise that a newly released compiler/toolchain is compatible. The top-level CMake file requires **CMake 3.20**. The older developer README says 3.18.1; follow the active CMake minimum. The project uses Fortran and C++, Intel MKL, OpenMP, MPI unless disabled, and linked SHEFF modules. Older build documentation names C++14 and Python 3.4+ for the build tooling; treat those as historical tool requirements rather than tested modern minimums.

The checkout contains submodules described by `.gitmodules` and `sheff_modules.json`. Its original developer README describes obtaining SHEFF build tools separately and setting `SHEFF_TOOLS` and `PYTHONPATH`. Those tools supply CMake find modules, module orchestration and `make.py` support. This documentation repository is not the solver source distribution.

With an authorized source checkout, initialized submodules, installed compilers/libraries, and configured SHEFF tools, the existing project's documented build commands are:

```text
python make.py --config --build --third-party
python make.py --config --build --mode=RelWithDebInfo
```

The first command builds third-party dependencies; the second builds BSAM with release optimization/debug information. Supported modes shown in the local developer README also include `Debug` and `Release`. `python make.py --help` exposes options through the installed SHEFF build tooling. Commands here were read from the project; a full compiler build was not required to produce the documentation.

### Top-level CMake options

| Option | Default | Source behavior |
|---|---|---|
| `BSAM_NO_MPI` | OFF | Exclude MPI and cluster sparse solver support. |
| `BSAM_WARN_MORE` | OFF | More debug warnings. |
| `BSAM_USE_MFC` | OFF | Microsoft Foundation Class support on Windows. Forced OFF on non-Windows builds. |
| `BSAM_DISTRO` | OFF | Distribution-build behavior, currently Windows-oriented. Forced OFF on non-Windows builds. |

Although a comment states that distribution builds require MFC, the active `if(BSAM_DISTRO)` branch sets `BSAM_USE_MFC` **OFF**. The table reports executable CMake behavior; do not infer the intended packaging rationale from that contradictory comment.

`version.inc` is generated with BSAM version, build date and Git hash. Metadata identifies the intended source revision, but cannot establish that the source working tree was clean at compilation. For reproducibility, retain an input digest, executable digest, source revision/dirty status, compiler/MKL/MPI versions, and numerical output together.

Evidence: `bsam20/CMakeLists.txt:1–112`, `bsam20/README.md`, `bsam20/sheff_modules.json`.

## Completion and troubleshooting

BSAM uses many `STOP` paths, some after diagnostics or interactive pauses. A returned process or existing `.dat` file does not prove the requested analysis completed. Inspect the final listing, load target, convergence messages and reaction balance; see [Outputs](../reference/outputs.md).

| Symptom | First checks |
|---|---|
| Prompt for basename or directory | Check positional basename, `-I`/`-O`, and whether output directory exists. |
| Input file not found | Deck must be `<basename>.in` under `in_dir`; supply a directory separately from basename. |
| Unexpected solver-option warnings or endless parsing | Use `END SOLVER` for keyword-format definitions; `preconditioner` is the actual SHEFF option. |
| Undefined node set/cluster | Use `cluster.set`, ensure the entity exists, and include the cluster in the boundary problem. |
| Singular matrix | Check rigid body constraints, disconnected clusters, zero/invalid stiffness, and connection definitions. |
| Convergence limit or cutbacks | Check consistent units, constitutive/failure pairing, matrix type, loading increments and damage controls. |
| Invalid VTK for tetrahedral models | Legacy ASCII writer is hardcoded for eight-node hexahedra; consider the linked `para`/SHEFF path and verify results. |
| Unclear restart behavior | Supply explicit `*status`; inspect damage/crack artifact compatibility with the same model/build. |

Use [Worked examples](worked-examples.md) to select a known local baseline. The [input-corpus inventory](../appendices/input-corpus.md) records which decks were examined and their observed syntax; it does not label every historical deck as compatible with the current binary.
