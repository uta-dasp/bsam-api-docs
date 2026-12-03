# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/utilsheff.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `e41b3594398b7661e39530df134760e528663c1fd58eb6d006bce9d488801182`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SHE_ShroudCopyArray](#routine-she_shroudcopyarray-18) | `external` | 18 |
| [SHE_SHROUD_memory_destructor](#routine-she_shroud_memory_destructor-29) | `external` | 29 |

<a id="routine-she_shroudcopyarray-18"></a>
## `SHE_ShroudCopyArray`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/utilsheff.cpp:18` through line 26. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_ShroudCopyArray(SHE_SHROUD_array *data, void *c_var, 
    size_t c_var_size)
```

**Purpose (curated from implementation):** Copy a temporary C++ vector described by a Shroud array into caller-provided storage, then invoke the descriptor's destructor capsule to release that vector. This is the ownership-transfer helper used by generated Fortran wrappers.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `data` | `SHE_SHROUD_array *data` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Shroud array descriptor carrying source address, element length/count and destructor capsule; its vector is destroyed after copy. (curated from implementation at the stated source location) |
| `c_var` | `void *c_var` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Caller-provided writable contiguous destination memory. (curated from implementation at the stated source location) |
| `c_var_size` | `size_t c_var_size` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Destination element count; copy uses the smaller of this count and descriptor size, multiplied by descriptor element length. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-she_shroud_memory_destructor-29"></a>
## `SHE_SHROUD_memory_destructor`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/utilsheff.cpp:29` through line 60. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_SHROUD_memory_destructor(SHE_SHROUD_capsule_data *cap)
```

**Purpose (source comment):** Release library allocated memory.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cap` | `SHE_SHROUD_capsule_data *cap` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
