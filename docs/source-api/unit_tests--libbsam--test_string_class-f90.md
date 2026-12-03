# `source/unit_tests/libbsam/test_string_class.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `87cc48b1fba04492991468ddbe5ec002a307cc6dc8f1e0fb4caa9e03687d0888`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_stringi](#routine-test_stringi-5) | `external` | 5 |

<a id="routine-test_stringi-5"></a>
## `test_stringi`

Source: `source/unit_tests/libbsam/test_string_class.f90:5` through line 216. Scope: `external`. Kind: program.

```fortran
program test_stringi
```

**Purpose (source comment):** Unit test for the string class

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `class_string`.

Direct `CALL` targets: `a%append`, `a%clean`, `a%insert`, `a%prepend`, `a%write`, `alist%append`, `alist%clean`, `alist%insert`, `alist%read_file`, `alist%write`, `b%write`, `blist%write`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
