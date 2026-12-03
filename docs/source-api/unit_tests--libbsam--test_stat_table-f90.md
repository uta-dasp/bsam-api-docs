# `source/unit_tests/libbsam/test_stat_table.f90`

Language: Fortran. Build classification: **test/support source**.

SHA-256: `17c6f19535ae25ab052bb3397cae2eccc3227c8cccabd0ba4d72409b18ef7ec6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [test_stat_table](#routine-test_stat_table-5) | `external` | 5 |

<a id="routine-test_stat_table-5"></a>
## `test_stat_table`

Source: `source/unit_tests/libbsam/test_stat_table.f90:5` through line 181. Scope: `external`. Kind: program.

```fortran
program test_stat_table
```

**Purpose (source comment):** Unit test for a table, statistical distribution, and class_mat_param (which includes stat_table_param and poly_param).

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `approx_m`, `class_mat_param`, `class_statistical_dist`, `class_string`, `class_table`, `file_io_m`.

Direct `CALL` targets: `dist%write`, `input_block%append`, `input_block%write`, `tab%write`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
