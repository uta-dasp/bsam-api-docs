# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_license.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `335e240d75e2b9e244c6b539cb2e6318a9e9777b6654417e69b8f816c78819e1`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SHE_license_check_license](#routine-she_license_check_license-15) | `external` | 15 |

<a id="routine-she_license_check_license-15"></a>
## `SHE_license_check_license`

Source: `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_license.cpp:15` through line 20. Scope: `external`. Kind: C++ function/method.

```cpp
void SHE_license_check_license(const double bsam20_version_number)
```

**Purpose (source comment):** splicer begin namespace.license.C_definitions splicer end namespace.license.C_definitions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `bsam20_version_number` | `const double bsam20_version_number` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
