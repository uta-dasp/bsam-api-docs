# `source/libbsam/deprecated/crk_CPO.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `c09e30d4b97d15188607bc23cfa369c0870d1d99fc5335c716bf4a85908cbbd5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CRK_SPC](#routine-crk_spc-24) | `external` | 24 |
| [CRACK_NORMAL](#routine-crack_normal-1046) | `external` | 1046 |

<a id="routine-crk_spc-24"></a>
## `CRK_SPC`

Source: `source/libbsam/deprecated/crk_CPO.f:24` through line 1032. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CRK_SPC(crack_id, X_gl, Press,                   CR_PO, X_crk,                   nx,ny,nz)
```

**Purpose (source comment):** Insert cracks

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `crack_id` | `INTEGER :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `X_gl` | `REAL(8) :: X_gl(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Press` | `REAL(8) :: Press` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `CR_PO` | `REAL(8) :: cr_po(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | , x_0(3) |
| `X_crk` | `REAL(8) :: X_crk(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | , x_0(3) |
| `nx` | `INTEGER :: nx` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , def_cluster_id |
| `ny` | `INTEGER :: ny` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , def_cluster_id |
| `nz` | `INTEGER :: nz` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | , def_cluster_id |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `constants_m`, `CRACK_m`, `fe_element_library`, `fe_module`, `file_io_m`, `function_m`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DeAllocMem1D`, `DeAllocMem2D`, `fe_reverse_locate`, `USF_VAL`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-crack_normal-1046"></a>
## `CRACK_NORMAL`

Source: `source/libbsam/deprecated/crk_CPO.f:1046` through line 1072. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CRACK_NORMAL(norm,Tr, Ar)
```

**Purpose (source comment):** Compute normal to crack surface

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `norm` | `REAL(8) :: norm(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | normal to crack |
| `Tr` | `REAL(8) :: Tr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | fiber orientation angle |
| `Ar` | `REAL(8) :: Ar` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | inclination angle ======================================================================= |

Direct `USE` dependencies: `constants_m`.
