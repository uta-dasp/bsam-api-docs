# `source/libbsam/deprecated/geo_pol.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `24434aa27e89ad6528de514a651731b63d0bb8edbc89c4dde451493176c09f4e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_POL](#routine-geo_pol-10) | `external` | 10 |

<a id="routine-geo_pol-10"></a>
## `GEO_POL`

Source: `source/libbsam/deprecated/geo_pol.f:10` through line 58. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_POL(     x_pol,QPOL, pol_dis)
```

**Purpose (source comment):** Determine polar coordinates of a point

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `x_pol` | `REAL(8) :: X_pol(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `QPOL` | `REAL(8) :: QPOL(6,6)` | `not declared` | `(6,6)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `pol_dis` | `REAL(8) :: pol_dis(2,2)` | `not declared` | `(2,2)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `constants_m`, `geometry_m`.
