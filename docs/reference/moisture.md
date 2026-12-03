# MOISTURE coupling

[Documentation home](../../README.md) · [Material properties](materials.md) · [Outputs](outputs.md)

The optional MOISTURE block configures coupling to a separate moisture-diffusion program, MDSIM, and Python converters. It does not implement diffusion solely inside BSAM. The coupling reads a generated nodal moisture field and updates material quantities through the analysis workflow.

Source authority: `bsam20/source/libbsam/moisture.f90`, module `moisture_m`, especially `moi_ini:34`, `process_moisture_input:136`, `finalize_moisture_environment:182` and `run_moisture_program`. Exact signatures and remaining routines are in the [source API](../source-api/libbsam--moisture-f90.md) and [READ audit](../appendices/moisture-records.md).

## Syntax

The following is a configuration snippet; it requires an independently installed MDSIM environment and has not been run as a coupled example.

```text
MOISTURE
directory = moisture_tools
program = mdsim
converter = bsam2mdsim
converter_utils = bsam2mdsim-dup bsam2mdsim-orient
steps = 1 5 10
END MOISTURE
```

The raw collector reads until exact `END MOISTURE`. It then calls `string_list%clean()`, which removes commas, excess whitespace and blank lines and converts text to lowercase. Each remaining line is split at `=`; lines that do not have two parts are skipped. Keys and values are split into tokens. When the last key has several values, those values are joined and passed to the last key. Prefer one key per line so this pairing is unambiguous.

## Arguments

| Key | Value type | Default or omission | Meaning |
|---|---|---|---|
| `directory` | Path string | Input directory `in_dir` | Directory containing the converter scripts, `mdsim.conf`, and potentially the MDSIM executable. It must already exist. It is searched as supplied, then relative to input and output directories. See the absolute-path caveat below. |
| `program` | Executable name/string | `mdsim` | Name resolved using the platform `which` equivalent or as a file inside the coupling directory with the platform executable suffix. |
| `converter` | Script basename without `.py` | `bsam2mdsim` | BSAM-to-MDSIM converter; setup checks for `<basename>.py` and appends the extension. Supplying an already suffixed name makes the check look for `.py.py`. |
| `converter_utils` | List of script basenames without `.py` | `bsam2mdsim-dup bsam2mdsim-orient` | Additional converter utility scripts whose existence is checked. Each is suffixed with `.py`. |
| `steps` | Positive integer analysis-step list | Moisture runs enabled by default | If present, sets `run_moisture=.false.` initially and builds an indexed list of selected steps. The surrounding execution code uses that selection to decide when to run coupling. |

No numeric physical parameters for diffusion appear in this block; MDSIM's own configuration supplies that program's settings. Do not interpret the step numbers as time values or cycle counts without the calling workflow.

`mconf` exists as a module variable but is not among accepted input keys. The configuration filename checked by setup is fixed as `mdsim.conf`. A declared variable is not necessarily a user-settable argument.

## Environment and file contract

Setup checks the directory, main converter, utility converters, MDSIM executable, and `mdsim.conf`. A failed check prints errors and sets `is_moisture=.false.`, disabling coupling rather than necessarily stopping the mechanical solve. If no MOISTURE block exists, it prints a warning and returns with moisture disabled.

`run_moisture_program(vtk_file)` receives a BSAM visualization filename and executes the converter in the configured directory, passing the VTK path and `in_dir` as arguments. It then launches MDSIM from that directory and increments `moisture_steps_completed`. The remaining routines manage maps between original BSAM nodes and the converted moisture mesh, read output arrays, and make nodal moisture available to material/element calculations. Refer to each routine's signature before writing an alternative converter.

This path invokes local shell commands and external Python files. The Markdown repository supplies documentation only; it contains no MDSIM executable, configuration, converter scripts or sample diffusion result.

## Implementation limits

- The collector lowercases values, including paths. A path whose case is significant can therefore fail on a case-sensitive filesystem.
- The absolute-directory branch in `finalize_moisture_environment` can prepend `in_dir` even when the supplied directory exists. The source contains a comment identifying that path-construction defect. Inspect the printed `mdsim_dir` and use a simple relative directory when working around it.
- `steps` allocates an array of length `maxval(m_steps)` and indexes it with each supplied value. Empty, zero or negative step lists are not safely validated by this code. Supply a nonempty list of positive integers.
- Setup validates presence of dependencies; that does not prove that the converter's node ordering, moisture units or MDSIM result format match the model. Those contracts must be checked against the installed scripts.
- The exact `END MOISTURE` terminator is required before cleaning. Unterminated blocks can cause an end-of-file read failure.

The VTMS manual supplies context for textile model preparation; it does not establish an independent MDSIM API. This chapter follows the actual moisture module rather than extending the VTMS feature list.
