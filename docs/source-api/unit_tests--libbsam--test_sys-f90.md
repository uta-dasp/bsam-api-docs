# `source/unit_tests/libbsam/test_sys.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `aa6f158faa9bfc6930d1a3eedf3b479177c65c01e3d6953964e2ef7d4b8492f6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_sys](#routine-test_sys-5) | `external` | 5 |

<a id="routine-test_sys-5"></a>
## `test_sys`

Source: `source/unit_tests/libbsam/test_sys.f90:5` through line 34. Scope: `external`. Kind: program.

```fortran
program test_sys
```

**Purpose (source comment):** Unit test for the sys module

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `sys`.

Direct `CALL` targets: `assert`, `error`, `shell_cmd`, `warn`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
