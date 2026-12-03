# `source/libbsam/deprecated/str_embed.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `a0a01b11301ed5c136e5766b3f18118522ef895e18a401a8e6d29b196457c569`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STR_EMBED](#routine-str_embed-10) | `external` | 10 |

<a id="routine-str_embed-10"></a>
## `STR_EMBED`

Source: `source/libbsam/deprecated/str_embed.f:10` through line 172. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STR_EMBED(structure_id,NUW,NFN,ICS,JCS,ICCS,JCCS)
```

**Purpose (source comment):** Calculate and store step functions for the envelope cluster

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `structure_id` | `INTEGER, INTENT(IN) :: structure_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NUW` | `INTEGER :: NUW` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `NFN` | `INTEGER :: NFN` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICS` | `INTEGER :: ICS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCS` | `INTEGER :: JCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ICCS` | `INTEGER :: ICCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `JCCS` | `INTEGER :: JCCS(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `cluster_m`, `global_array_m`, `set_m`, `structure_m`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `DEAllocMem1D`, `DeAllocMem1D`, `LSR_EMBED`, `LSR_emOUTcon`, `SET_IDE`, `STR_ORG`, `TRANS`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
