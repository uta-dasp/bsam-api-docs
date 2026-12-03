# `source/libbsam/inp_end.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `1296378cd327cd076c192bf2717bb2bdadea1b230a5c6948dc1ed490a83efec4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [INP_END](#routine-inp_end-18) | `external` | 18 |

<a id="routine-inp_end-18"></a>
## `INP_END`

Source: `source/libbsam/inp_end.f90:18` through line 44. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INP_END(input_id)
```

**Purpose (source comment):** Resets the input target to *.lst

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER :: input_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Note this is NOT the INPUT ID, it is iut@%param(2) used to identify a different output file (use zero for default .lst) |

Direct `USE` dependencies: `file_io_m`, `input_m`.
