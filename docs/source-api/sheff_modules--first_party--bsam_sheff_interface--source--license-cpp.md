# `sheff_modules/first_party/bsam_sheff_interface/source/License.cpp`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `a09c4c5869083306fecd4ae1c4acf5179017d521654a121bd0d7fb2e28f24658`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [check_license](#routine-check_license-84) | `license` | 84 |

<a id="routine-check_license-84"></a>
## `check_license`

Source: `sheff_modules/first_party/bsam_sheff_interface/source/License.cpp:84` through line 151. Scope: `license`. Kind: C++ function/method.

```cpp
void check_license(const double bsam20_version_number)
```

**Purpose (inferred):** Check license (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `bsam20_version_number` | `const double bsam20_version_number` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.
