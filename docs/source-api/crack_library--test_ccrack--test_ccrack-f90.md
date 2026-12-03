# `source/crack_library/test_CCrack/test_CCrack.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `95a47931b01169ad375c3ad8ab5990603f28b51841432fad8b33185db6276fd7`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ctest](#routine-ctest-34) | `external` | 34 |

<a id="routine-ctest-34"></a>
## `ctest`

Source: `source/crack_library/test_CCrack/test_CCrack.f90:34` through line 183. Scope: `external`. Kind: program.

```fortran
program ctest
```

**Purpose (source comment):** Test program for the CCrack library.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `DeleteEntity`, `DELETEENTITY`, `GetEleValue`, `GETELEVALUE`, `GetNodalValue`, `GETNODALVALUE`, `GROWCRACKS`, `Growcracks`, `INIT`, `Init`, `INSERTCRACK`, `Insertcrack`, `PUTELEVALUE`, `SETOPTION`, `UpdateStress`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
