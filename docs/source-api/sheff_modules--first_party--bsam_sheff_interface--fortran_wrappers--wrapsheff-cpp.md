# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `1303cce33c0ec61579c671a7b0dd42b2918b760816a01908413c0aefbbcd330a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SHE_SHROUD_memory_destructor](#routine-she_shroud_memory_destructor-16) | `external` | 16 |

<a id="routine-she_shroud_memory_destructor-16"></a>
## `SHE_SHROUD_memory_destructor`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff.cpp:16` through line 47. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_SHROUD_memory_destructor(SHE_SHROUD_capsule_data *cap)
```

**Purpose (source comment):** Release library allocated memory.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cap` | `SHE_SHROUD_capsule_data *cap` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
