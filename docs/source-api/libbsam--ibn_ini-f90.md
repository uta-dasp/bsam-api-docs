# `source/libbsam/ibn_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `ec5237957a0e2b29cda7711f4fa4dabb92af7db3138f7d1c38f35add335f00c9`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [IBN_INI](#routine-ibn_ini-19) | `external` | 19 |

<a id="routine-ibn_ini-19"></a>
## `IBN_INI`

Source: `source/libbsam/ibn_ini.f90:19` through line 2045. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE IBN_INI(input_id)
```

**Purpose (source comment):** Get boundary parameters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `class_string`, `fe_input`, `fe_types`, `file_io_m`, `ibn_ini_tools_m`, `input_m`, `iterload_m`, `output_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `component2id`, `fe_FindNSET`, `Find_Clusters`, `FIND_VALUE`, `identify_nel_sets`, `INP_BLOCK`, `num2str`, `parse_delim`, `PAUSE`, `pause`, `readfileclean`, `str2num`, `write_ibn_ini`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
