# `source/unit_tests/libbsam/test_stringmod.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `06de72021b92bacb05d155bfb60904caf2e674a4c83c8f11ea1f9a477c6b780c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_strings](#routine-test_strings-5) | `external` | 5 |

<a id="routine-test_strings-5"></a>
## `test_strings`

Source: `source/unit_tests/libbsam/test_stringmod.f90:5` through line 280. Scope: `external`. Kind: program.

```fortran
program test_strings
```

**Purpose (source comment):** Unit test for the strings module

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `iso_fortran_env`, `strings`.

Direct `CALL` targets: `compact`, `delall`, `delsubstr`, `insertstr`, `match_delim`, `num2str`, `parse_delim`, `readline`, `removebksl`, `removesp`, `shiftstr`, `split`, `str2num`, `trimzero`, `writeq`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
