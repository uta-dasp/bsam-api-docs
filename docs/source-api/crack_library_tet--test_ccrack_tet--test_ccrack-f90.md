# `source/crack_library_tet/test_CCrack_tet/test_CCrack.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `0659da838ba5a06fa791a60b27c0c5da2d0005e2e851b330f6a5811e7c873163`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ctest_tet](#routine-ctest_tet-34) | `external` | 34 |

<a id="routine-ctest_tet-34"></a>
## `ctest_tet`

Source: `source/crack_library_tet/test_CCrack_tet/test_CCrack.f90:34` through line 183. Scope: `external`. Kind: program.

```fortran
program ctest_tet
```

**Purpose (source comment):** Test program for the CCrack library.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `DELETEENTITY_T`, `DeleteEntity_T`, `GetEleValue_T`, `GETELEVALUE_T`, `GetNodalValue_T`, `GETNODALVALUE_T`, `GROWCRACKS_T`, `Growcracks_T`, `INIT`, `Init_T`, `INSERTCRACK`, `Insertcrack_T`, `PUTELEVALUE_T`, `SETOPTION_T`, `UpdateStress`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
