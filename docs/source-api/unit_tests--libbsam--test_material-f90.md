# `source/unit_tests/libbsam/test_material.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `274500dd04d68cbae81db1245987323414ca7361228ac6ed03176ddda6fd9f08`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_material](#routine-test_material-5) | `external` | 5 |

<a id="routine-test_material-5"></a>
## `test_material`

Source: `source/unit_tests/libbsam/test_material.f90:5` through line 242. Scope: `external`. Kind: program.

```fortran
program test_material
```

**Purpose (source comment):** Unit test for material and interface material classes.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `class_interface_material`, `class_material`, `class_string`, `stat_dist_m`, `table_m`.

Direct `CALL` targets: `input_block%append`, `input_block%write`, `int_mat%init`, `int_mat%write`, `mat%init`, `mat%write`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
