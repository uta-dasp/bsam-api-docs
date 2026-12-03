# `source/libbsam/deprecated/oxd_file.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `8e3dbf80d5211d81b3052fcf6583e04f5868e0999f4b74bba6b6a368493a171e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [OXD_File](#routine-oxd_file-13) | `external` | 13 |
| [OXD_KS_t3Dfile](#routine-oxd_ks_t3dfile-196) | `external` | 196 |

<a id="routine-oxd_file-13"></a>
## `OXD_File`

Source: `source/libbsam/deprecated/oxd_file.f:13` through line 188. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OXD_File(crack_id, cluster_id, nm1,flagtype2)
```

**Purpose (source comment):** Read the @%oxd_vector from file

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `crack_id` | `INTEGER :: crack_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cluster_id` | `INTEGER :: cluster_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nm1` | `INTEGER :: nm1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `flagtype2` | `LOGICAL :: flagtype2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `cluster_m`, `constants_m`, `file_io_m`, `function_m`, `geometry_m`, `input_m`, `oxd_m`, `process_m`.

Direct `CALL` targets: `OXD_KS_t3Dfile`, `SYSTEM`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-oxd_ks_t3dfile-196"></a>
## `OXD_KS_t3Dfile`

Source: `source/libbsam/deprecated/oxd_file.f:196` through line 281. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE OXD_KS_t3Dfile(oxd_id,iunit,Time,restart)
```

**Purpose (source comment):** Read the @%oxd_vector from file

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `oxd_id` | `INTEGER :: oxd_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `iunit` | `INTEGER :: iunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `Time` | `REAL(8) :: time(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `restart` | `logical :: restart` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `oxd_m`.
