# `source/libbsam/deprecated/ibn_bcm.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `3d16adb08af0dbb9896e1bca31495868b532dab7d564d5990505c326f139791b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_BCM](#routine-ibn_bcm-29) | `external` | 29 |

<a id="routine-ibn_bcm-29"></a>
## `IBN_BCM`

Source: `source/libbsam/deprecated/ibn_bcm.f:29` through line 194. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_BCM(boundary_id,     NUW,NFN,ICS,JCS,     xls, adj,     ICSS,JCSS,     ICCS,JCCS,     IPOINT,IPO1,IPO2,     bc60time,bc60id,ntype60)
```

**Purpose (source comment):** Create boundary conditions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER, INTENT(IN) :: boundary_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NUW` | `INTEGER :: NUW` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFN` | `INTEGER :: NFN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICS` | `INTEGER :: ICS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCS` | `INTEGER :: JCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xls` | `INTEGER :: xls(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `adj` | `INTEGER :: adj(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICSS` | `INTEGER :: ICSS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCSS` | `INTEGER :: JCSS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICCS` | `INTEGER :: ICCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCCS` | `INTEGER :: JCCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPOINT` | `INTEGER :: IPOINT(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPO1` | `INTEGER :: IPO1(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `IPO2` | `INTEGER :: IPO2(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bc60time` | `INTEGER, optional :: bc60time` | `not declared` | `scalar / see type` | optional; see declaration | ! rquired to change the type of boundary condition |
| `bc60id` | `INTEGER, optional :: bc60id` | `not declared` | `scalar / see type` | optional; see declaration | ! rquired to change the type of boundary condition |
| `ntype60` | `INTEGER, optional :: ntype60` | `not declared` | `scalar / see type` | optional; see declaration | ! rquired to change the type of boundary condition |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`, `file_io_m`, `global_array_m`, `structure_m`.

Direct `CALL` targets: `A_EQ_A_ADD_B`, `AllocMem1D`, `IBN_MAT`, `IBN_MKRG`, `IBN_MKRS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
