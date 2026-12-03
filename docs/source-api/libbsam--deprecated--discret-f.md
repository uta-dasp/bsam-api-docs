# `source/libbsam/deprecated/discret.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `b6371c935dbb5429cf7225079b45fb993d893c42810776f4e28d002971432b83`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DISCRET](#routine-discret-25) | `discret_sub_m` | 25 |

<a id="routine-discret-25"></a>
## `DISCRET`

Source: `source/libbsam/deprecated/discret.f:25` through line 61. Scope: `discret_sub_m`. Kind: subroutine.

```fortran
SUBROUTINE DISCRET(discret_id, iflag,     ninterval,del_x)
```

**Purpose (source comment):** Return discretization information

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `discret_id` | `INTEGER, INTENT(IN) :: discret_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Discretization ID |
| `iflag` | `INTEGER, INTENT(IN) :: iflag` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Return flag: if 0, returns without filling @bp{del_x} |
| `ninterval` | `INTEGER, INTENT(OUT) :: ninterval` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | # of discretization intervals |
| `del_x` | `REAL(8), DIMENSION(:), POINTER :: del_x` | `not declared` | `(:)` | required / not marked OPTIONAL | Stores interval lengths, for i=1:@bp{ninterval}, then stores the left endpoints and final right endpoint of the discretization applied to the unit interval (0,1), for i=1+@bp{ninterval}:1+2*@bp{ninterval} ======================================================================= |

Direct `USE` dependencies: `allocmem_m`, `discret_m`.

Direct `CALL` targets: `AllocMem1D`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
