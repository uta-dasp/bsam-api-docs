# `source/libbsam/deprecated/set_mfn.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `46ad5bf23a8fd1a49798ab65e50ec64318a3080cb31dadf227ea18072128bc20`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SET_MFN](#routine-set_mfn-13) | `external` | 13 |

<a id="routine-set_mfn-13"></a>
## `SET_MFN`

Source: `source/libbsam/deprecated/set_mfn.f:13` through line 36. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE SET_MFN(set_id)
```

**Purpose (source comment):** LAF: commenting whole file since all routines deprecated/commented out. Should be removed next. Check that the mkr_fn is filled for the current set

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `set_id` | `INTEGER, INTENT(IN) :: set_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `global_array_m`.
