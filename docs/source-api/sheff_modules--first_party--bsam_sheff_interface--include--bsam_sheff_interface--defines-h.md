# `sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Defines.h`

Language: C++. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `052dc4b8cdae0b50acff618e4ef0f94f1f7df45d8837bb943b5c636f67fde774`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [get](#routine-get-12) | `bsam_sheff_interface::BsamSheffInterfaceGlobalOptions` | 12 |
| [BsamSheffInterfaceGlobalOptions](#routine-bsamsheffinterfaceglobaloptions-21) | `bsam_sheff_interface::BsamSheffInterfaceGlobalOptions` | 21 |

<a id="routine-get-12"></a>
## `get`

Source: `sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Defines.h:12` through line 16. Scope: `bsam_sheff_interface::BsamSheffInterfaceGlobalOptions`. Kind: C++ function/method.

```cpp
static BsamSheffInterfaceGlobalOptions& get()
```

**Purpose (inferred):** Retrieve  (name-based interpretation; inspect implementation for physical meaning).

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `static BsamSheffInterfaceGlobalOptions&`.

<a id="routine-bsamsheffinterfaceglobaloptions-21"></a>
## `BsamSheffInterfaceGlobalOptions`

Source: `sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Defines.h:21` through line 21. Scope: `bsam_sheff_interface::BsamSheffInterfaceGlobalOptions`. Kind: C++ function/method.

```cpp
BsamSheffInterfaceGlobalOptions() = default;
```

**Purpose (curated from implementation):** Default/move constructor or explicitly deleted copy constructor for BsamSheffInterfaceGlobalOptions. The precise signature states the overload. This type owns the connection-search or output state/options used by the surrounding module; deleted copies prevent duplicating ownership.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.
