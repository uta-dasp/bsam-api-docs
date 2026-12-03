# `source/libbsam/deprecated/prc_cyk.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `b30f415bc17dd93f2e997e942c70588ec4196cf3aef6f9e495ea71577ef09e5c`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [PRC_CYK](#routine-prc_cyk-41) | `external` | 41 |

<a id="routine-prc_cyk-41"></a>
## `PRC_CYK`

Source: `source/libbsam/deprecated/prc_cyk.f:41` through line 94. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE PRC_CYK(process_id,dnod)
```

**Purpose (source comment):** Problem solving and output

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `process_id` | `INTEGER, INTENT(IN) :: process_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dnod` | `REAL*8 :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ,SDER(1), SVAL(1),HWE(1) |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `file_io_m`, `global_array_m`, `mpi_util`, `output_m`, `process_m`.

Direct `CALL` targets: `IBN_DIS`, `mpi_broadcast`, `mpi_sync`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
