# `source/libbsam/ufunction_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `9330c5a744dc08c7e89193c3115a419525606495bc869ef5d677b2b1a95a5479`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ufunction_INI](#routine-ufunction_ini-10) | `external` | 10 |

<a id="routine-ufunction_ini-10"></a>
## `ufunction_INI`

Source: `source/libbsam/ufunction_ini.f90:10` through line 68. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE ufunction_INI(input_id)
```

**Purpose (curated from implementation):** Read and initialize each named spline function from its outer input collection and *end-delimited bodies.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input/I/O configuration index; the current outer collector searches the global input file. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `class_string`, `file_io_m`, `input_m`, `ufunction_m`.

Direct `CALL` targets: `ending_idx%append`, `INP_BLOCK`, `ufunction_block%append`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
