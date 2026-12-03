# `source/unit_tests/libbsam/test_mpi_util.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `5639c3ba4b06986331feb85344f0fa15f97be27ee440e992a37d01c266e11b95`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_mpi_util](#routine-test_mpi_util-5) | `external` | 5 |

<a id="routine-test_mpi_util-5"></a>
## `test_mpi_util`

Source: `source/unit_tests/libbsam/test_mpi_util.f90:5` through line 52. Scope: `external`. Kind: program.

```fortran
program test_mpi_util
```

**Purpose (source comment):** Unit test for the mpi_util module

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `mpi_util`.

Direct `CALL` targets: `mpi_broadcast`, `mpi_sync`, `mpi_util_start`, `mpi_util_stop`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
