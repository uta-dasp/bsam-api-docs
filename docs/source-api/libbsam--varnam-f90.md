# `source/libbsam/varnam.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `ffc6a73b2db3a17217781e3d55b5d0250bb0cfbddf795b033a763a9b2db2b449`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [VARNAM](#routine-varnam-11) | `external` | 11 |

<a id="routine-varnam-11"></a>
## `VARNAM`

Source: `source/libbsam/varnam.f90:11` through line 307. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE VARNAM
```

**Purpose (source comment):** Get the input deck file name from the user

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `file_io_m`, `sheff_license_mod`, `sys`.

Direct `CALL` targets: `check_license`, `get_command_argument`, `shell_cmd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
