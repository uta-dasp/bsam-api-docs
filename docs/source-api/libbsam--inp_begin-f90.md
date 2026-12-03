# `source/libbsam/inp_begin.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `3d0ee5d260a7685ee32c20458da7fb224f7169c7945c28a5e2c14ee6a0e19ffd`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [INP_BEGIN](#routine-inp_begin-15) | `external` | 15 |

<a id="routine-inp_begin-15"></a>
## `INP_BEGIN`

Source: `source/libbsam/inp_begin.f90:15` through line 43. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE INP_BEGIN(input_id)
```

**Purpose (source comment):** Changes I/O target from iunit to inp(i)/untnum

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER :: input_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ======================================================================= |

Direct `USE` dependencies: `file_io_m`, `input_m`.
