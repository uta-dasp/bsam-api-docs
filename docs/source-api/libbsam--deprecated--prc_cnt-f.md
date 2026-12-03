# `source/libbsam/deprecated/prc_cnt.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `2e7ff6fc9f812f4c2377f309fe5ebff0b1447e23f3d913125f008b893795e237`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [PRC_CNT](#routine-prc_cnt-11) | `external` | 11 |

<a id="routine-prc_cnt-11"></a>
## `PRC_CNT`

Source: `source/libbsam/deprecated/prc_cnt.f:11` through line 34. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE PRC_CNT(fmax)
```

**Purpose (source comment):** Read failure mode and coefficients

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `fmax` | `REAL(8), INTENT(OUT) :: fmax` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `file_io_m`, `process_m`.
