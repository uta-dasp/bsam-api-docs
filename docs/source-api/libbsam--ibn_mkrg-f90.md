# `source/libbsam/ibn_mkrg.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `4fc944e45d0926a92262bc961101adeaa708200b967fd0ad310d9037346c6eb5`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_MKRG](#routine-ibn_mkrg-17) | `external` | 17 |

<a id="routine-ibn_mkrg-17"></a>
## `IBN_MKRG`

Source: `source/libbsam/ibn_mkrg.f90:17` through line 36. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_MKRG(boundry_id, nsize)
```

**Purpose (source comment):** Load ibn@%mkr into mkr_fn

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundry_id` | `INTEGER , INTENT(IN) :: boundry_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nsize` | `INTEGER , INTENT(OUT) :: nsize` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | = size(@bc{ibn@%mkr}) (typically 2 + nclusters) |

Direct `USE` dependencies: `allocmem_m`, `boundary_m`.
