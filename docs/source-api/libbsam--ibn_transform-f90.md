# `source/libbsam/ibn_transform.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `05fab18698372816537e49df2b58e8ae0983e79492bb3d846b9ab511d0e14d5f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_TRANSFORM](#routine-ibn_transform-9) | `external` | 9 |

<a id="routine-ibn_transform-9"></a>
## `IBN_TRANSFORM`

Source: `source/libbsam/ibn_transform.f90:9` through line 43. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_TRANSFORM(boundary_id,DNOD)
```

**Purpose (source comment):** Maps old solution onto new one with more cracks

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `INTEGER :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `boundary_m`.
