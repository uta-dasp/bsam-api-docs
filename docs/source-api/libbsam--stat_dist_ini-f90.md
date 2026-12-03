# `source/libbsam/stat_dist_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `bf9ba3c8e193b0478a40613c7a22f9ea9f15847fd3d386652029740a3af01628`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [STAT_DIST_INI](#routine-stat_dist_ini-27) | `external` | 27 |

<a id="routine-stat_dist_ini-27"></a>
## `STAT_DIST_INI`

Source: `source/libbsam/stat_dist_ini.f90:27` through line 80. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE STAT_DIST_INI(input_id)
```

**Purpose (curated from implementation):** Read and initialize each named statistical distribution from its outer input collection and *end-delimited bodies.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input/I/O configuration index; the current outer collector searches the global input file. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `class_string`, `file_io_m`, `stat_dist_m`.

Direct `CALL` targets: `dist_block%append`, `ending_idx%append`, `INP_BLOCK`, `stat_dist_arr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
