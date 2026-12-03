# `source/libbsam/inp_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `9dcbf8e72f0cea1dcc0ef6c4f6cf040096ab7845bf20650fcd4f0a64aab59e89`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [INP_INI](#routine-inp_ini-22) | `external` | 22 |

<a id="routine-inp_ini-22"></a>
## `INP_INI`

Source: `source/libbsam/inp_ini.f90:22` through line 110. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INP_INI()
```

**Purpose (source comment):** Get input parameters

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `allocmem_m`, `file_io_m`, `input_m`, `mpi_util`, `sys`.

Direct `CALL` targets: `PAUSE`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
