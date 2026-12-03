# `source/libbsam/mod_fe_output.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `ed725f2550a1ffd63a0300945a116e59829a5cc58cbc01526bba211434be809d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_write_results](#routine-fe_write_results-27) | `fe_output` | 27 |

<a id="routine-fe_write_results-27"></a>
## `fe_write_results`

Source: `source/libbsam/mod_fe_output.f90:27` through line 116. Scope: `fe_output`. Kind: subroutine.

```fortran
subroutine fe_write_results(iUnit, iCluster, sCluster, group,ksyst)
```

**Purpose (source comment):** Write data in a BSAM compatible format

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `iUnit` | `integer :: iUnit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | file unit number |
| `iCluster` | `integer :: iCluster` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a integer number |
| `sCluster` | `character(*) :: sCluster` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a string label |
| `group` | `type(fe_group),target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | fe group |
| `ksyst` | `integer :: ksyst` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
