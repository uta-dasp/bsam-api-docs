# `source/libbsam/input_m.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `a90a48e75f9091c33905f682063045efbbd75131c706240c45f5bde76641ce92`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 14 | `TYPE input_output_t` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `input_output_t`

Declaration at line 14: `TYPE input_output_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 16 | `INTEGER :: type` | Not documented. |
| 18 | `CHARACTER(80):: name` | Not documented. |
| 20 | `CHARACTER(max_path):: filename` | Not documented. |
| 21 | `INTEGER :: unitnum, closing` | Not documented. |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
