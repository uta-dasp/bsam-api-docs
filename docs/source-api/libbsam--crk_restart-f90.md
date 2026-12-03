# `source/libbsam/crk_restart.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `f81c44ffc20cba6df90201f676c27b0a3957429bc3f71a127dec9bc269a0a9b5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CRK_RESTART](#routine-crk_restart-1) | `external` | 1 |

<a id="routine-crk_restart-1"></a>
## `CRK_RESTART`

Source: `source/libbsam/crk_restart.f90:1` through line 78. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CRK_RESTART(type60begin)
```

**Purpose (curated from implementation):** Load an out_key_step.crk restart file through the crack library and reconstruct nodal distance/zone and element normal data for type 101 definitions; set next crack output counter.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `type60begin` | `integer :: type60begin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Restart step/counter selecting the .crk filename and setting icr=counter+1. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `approx_m`, `crack_m`, `file_io_m`, `sys`.

Direct `CALL` targets: `GETELEVALUE`, `GETELEVALUE_T`, `GETNODALVALUE`, `GETNODALVALUE_T`, `pause`, `READCRACK`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
