# `source/libbsam/deprecated/con_dam.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `759149d06eaa9d97ffdba7570e11f41e1bd9efa8b19bcb32c080b891c4445776`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_DAM](#routine-con_dam-38) | `external` | 38 |

<a id="routine-con_dam-38"></a>
## `CON_DAM`

Source: `source/libbsam/deprecated/con_dam.f:38` through line 305. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_DAM(constit_id,kl,     A,B,Q,SX,S,ep,     NZ, NY, NX)
```

**Purpose (source comment):** Calculate stiffness matrix in global coordinates

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `constit_id` | `INTEGER, INTENT(IN) :: constit_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `kl` | `INTEGER :: kl` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | unused... |
| `A` | `REAL(8), INTENT(OUT) :: A(6,6)` | `OUT` | `(6,6)` | required / not marked OPTIONAL | (6x6 matrix) |
| `B` | `REAL(8), INTENT(OUT) :: B(6,6)` | `OUT` | `(6,6)` | required / not marked OPTIONAL | (6x6 matrix) |
| `Q` | `REAL(8), INTENT(OUT) :: Q(6,6)` | `OUT` | `(6,6)` | required / not marked OPTIONAL | z-axis rotation? (6x6 matrix) |
| `SX` | `REAL(8), INTENT(OUT) :: SX(6)` | `OUT` | `(6)` | required / not marked OPTIONAL | thermal stress coefficient? (6 vector) |
| `S` | `REAL(8), INTENT(OUT) :: S(6)` | `OUT` | `(6)` | required / not marked OPTIONAL | (6 vector) |
| `ep` | `REAL(8) :: ep(6)` | `not declared` | `(6)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NZ` | `INTEGER :: Nz` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NY` | `INTEGER :: Ny` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NX` | `INTEGER :: Nx` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `constants_m`, `constit_m`, `mat_stiffness`, `process_m`, `sys`.

Direct `CALL` targets: `mat_stf_init`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
