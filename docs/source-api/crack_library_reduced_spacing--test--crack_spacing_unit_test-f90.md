# `source/crack_library_reduced_spacing/test/crack_spacing_unit_test.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `343846d7c5842f71333d5973e46062b78c3151e766fb03bae39785b3b67aeceb`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test](#routine-test-31) | `external` | 31 |

<a id="routine-test-31"></a>
## `test`

Source: `source/crack_library_reduced_spacing/test/crack_spacing_unit_test.f90:31` through line 254. Scope: `external`. Kind: program.

```fortran
program test
```

**Purpose (source comment):** test.f90 PROGRAM: test Input:

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `DeleteEntity_S`, `DELETEENTITY_S`, `GetEleValue_S`, `GETELEVALUE_S`, `getelezt_s`, `GetNodalValue_S`, `GETNODALVALUE_S`, `getnodalzt_s`, `Growcracks_S`, `GROWCRACKS_S`, `Init_S`, `INIT_S`, `INSERTCRACK_S`, `Insertcrack_S`, `PUTELEVALUE_S`, `PUTNODALDAMAGE_S`, `update`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
