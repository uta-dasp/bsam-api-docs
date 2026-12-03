# `source/libbsam/table_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `bda405c48bd6b537b4f3563195291de093a2acb0bafc457c82c296ea0c1195e1`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [TABLE_INI](#routine-table_ini-26) | `external` | 26 |

<a id="routine-table_ini-26"></a>
## `TABLE_INI`

Source: `source/libbsam/table_ini.f90:26` through line 84. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE TABLE_INI(input_id)
```

**Purpose (curated from implementation):** Read and initialize each named lookup table from its outer input collection and *end-delimited bodies.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input/I/O configuration index; the current outer collector searches the global input file. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `class_string`, `file_io_m`, `input_m`, `table_m`.

Direct `CALL` targets: `ending_idx%append`, `INP_BLOCK`, `table_block%append`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
