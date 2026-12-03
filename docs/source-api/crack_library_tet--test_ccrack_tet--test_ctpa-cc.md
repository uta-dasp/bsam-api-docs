# `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc`

Language: C++. Build classification: **test/support source**.

SHA-256: `fd99e3183e59661b5007b3690f67ca780c56810cb488137a85e01c54649d1284`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CIndex](#routine-cindex-32) | `CIndex` | 32 |
| [~CIndex](#routine-cindex-33) | `CIndex` | 33 |
| [operator &lt;&lt;](#routine-operator-36) | `CIndex` | 36 |
| [CValue](#routine-cvalue-52) | `CValue` | 52 |
| [operator &lt;&lt;](#routine-operator-57) | `CValue` | 57 |
| [Animal](#routine-animal-74) | `Animal` | 74 |
| [Animal](#routine-animal-76) | `Animal` | 76 |
| [Animal](#routine-animal-84) | `Animal` | 84 |
| [~Animal](#routine-animal-91) | `Animal` | 91 |
| [operator=](#routine-operator-94) | `Animal` | 94 |
| [print](#routine-print-103) | `Animal` | 103 |
| [operator &lt;&lt;](#routine-operator-109) | `Animal` | 109 |
| [get_type](#routine-get_type-116) | `Animal` | 116 |
| [get_name](#routine-get_name-119) | `Animal` | 119 |
| [printArray](#routine-printarray-139) | `external` | 139 |
| [printArray](#routine-printarray-159) | `external` | 159 |
| [test_listarray](#routine-test_listarray-176) | `external` | 176 |
| [test_CValue](#routine-test_cvalue-269) | `external` | 269 |
| [test_Animal](#routine-test_animal-529) | `external` | 529 |
| [test_int_ptr](#routine-test_int_ptr-609) | `external` | 609 |
| [main](#routine-main-719) | `external` | 719 |

<a id="routine-cindex-32"></a>
## `CIndex`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:32` through line 32. Scope: `CIndex`. Kind: C++ function/method.

```cpp
CIndex()
```

**Purpose (curated from implementation):** Default-construct the pointer-container test index object. The constructor body is empty, so its scalar x is not assigned by construction.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cindex-33"></a>
## `~CIndex`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:33` through line 33. Scope: `CIndex`. Kind: C++ function/method.

```cpp
~CIndex()
```

**Purpose (curated from implementation):** Destroy the pointer-container test index object; the explicit body is empty.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-operator-36"></a>
## `operator <<`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:36` through line 40. Scope: `CIndex`. Kind: C++ function/method.

```cpp
ostream&
    operator << (ostream& os, const CIndex& obj)
```

**Purpose (source comment):** Provide stream operator for printing */

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `os` | `ostream& os` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `obj` | `const CIndex& obj` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `ostream&`.

<a id="routine-cvalue-52"></a>
## `CValue`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:52` through line 54. Scope: `CValue`. Kind: C++ function/method.

```cpp
CValue(int val)
    :
    value(val)
```

**Purpose (curated from implementation):** Construct the pointer-container test value object by assigning the supplied integer to its value member.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `val` | `int val` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer value stored in this test object. (curated from implementation at the stated source location) |

Return type: `constructor/destructor or deduced return`.

<a id="routine-operator-57"></a>
## `operator <<`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:57` through line 61. Scope: `CValue`. Kind: C++ function/method.

```cpp
ostream&
  operator << (ostream& os, const CValue& obj)
```

**Purpose (source comment):** Provide stream operator for printing */

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `os` | `ostream& os` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `obj` | `const CValue& obj` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `ostream&`.

<a id="routine-animal-74"></a>
## `Animal`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:74` through line 74. Scope: `Animal`. Kind: C++ function/method.

```cpp
Animal ()
```

**Purpose (curated from implementation):** Default-construct the test Animal object, initialize its type/name/age from arguments, or copy those fields from another object, according to the displayed overload. Used only in the pointer-array test harness.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-animal-76"></a>
## `Animal`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:76` through line 81. Scope: `Animal`. Kind: C++ function/method.

```cpp
Animal (string type, string name, int age)
      :
      type(type),
      name(name),
      age(age)
```

**Purpose (curated from implementation):** Default-construct the test Animal object, initialize its type/name/age from arguments, or copy those fields from another object, according to the displayed overload. Used only in the pointer-array test harness.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `type` | `string type` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Test animal category string. (curated from implementation at the stated source location) |
| `name` | `string name` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Test animal name string. (curated from implementation at the stated source location) |
| `age` | `int age` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Test integer age. (curated from implementation at the stated source location) |

Return type: `constructor/destructor or deduced return`.

<a id="routine-animal-84"></a>
## `Animal`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:84` through line 89. Scope: `Animal`. Kind: C++ function/method.

```cpp
Animal (const Animal &other)
      :
      type(other.type),
      name(other.name),
      age(other.age)
```

**Purpose (curated from implementation):** Default-construct the test Animal object, initialize its type/name/age from arguments, or copy those fields from another object, according to the displayed overload. Used only in the pointer-array test harness.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `other` | `const Animal &other` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Source test object for copy construction. (curated from implementation at the stated source location) |

Return type: `constructor/destructor or deduced return`.

<a id="routine-animal-91"></a>
## `~Animal`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:91` through line 91. Scope: `Animal`. Kind: C++ function/method.

```cpp
~Animal ()
```

**Purpose (curated from implementation):** Destroy a test Animal object; the body is empty and standard string members handle their own destruction.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-operator-94"></a>
## `operator=`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:94` through line 100. Scope: `Animal`. Kind: C++ function/method.

```cpp
Animal& operator=(const Animal& other)
```

**Purpose (source comment):** Assignment operator */

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `other` | `const Animal& other` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `Animal&`.

<a id="routine-print-103"></a>
## `print`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:103` through line 106. Scope: `Animal`. Kind: C++ function/method.

```cpp
void
    print () const
```

**Purpose (source comment):** Print class contents */

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-operator-109"></a>
## `operator <<`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:109` through line 113. Scope: `Animal`. Kind: C++ function/method.

```cpp
ostream&
    operator << (ostream& os, const Animal& obj)
```

**Purpose (source comment):** Provide stream operator for printing */

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `os` | `ostream& os` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |
| `obj` | `const Animal& obj` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `ostream&`.

<a id="routine-get_type-116"></a>
## `get_type`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:116` through line 116. Scope: `Animal`. Kind: C++ function/method.

```cpp
string get_type()
```

**Purpose (source comment):** Return Animal type */

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `string`.

<a id="routine-get_name-119"></a>
## `get_name`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:119` through line 119. Scope: `Animal`. Kind: C++ function/method.

```cpp
string get_name()
```

**Purpose (source comment):** Return Animal name */

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `string`.

<a id="routine-printarray-139"></a>
## `printArray`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:139` through line 150. Scope: `external`. Kind: C++ function/method.

```cpp
void printArray(const CTypedPtrArray<T*> &arr)
```

**Purpose (curated from implementation):** Print pointer-array size/capacity and each pointed-to value, writing N for null entries. It cannot detect dangling pointers. Overloads select the printed test element type.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `const CTypedPtrArray<T*> &arr` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer container to inspect; its contents are dereferenced for printing. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-printarray-159"></a>
## `printArray`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:159` through line 167. Scope: `external`. Kind: C++ function/method.

```cpp
void printArray(const CTypedPtrArray<int> &arr)
```

**Purpose (curated from implementation):** Print pointer-array size/capacity and each pointed-to value, writing N for null entries. It cannot detect dangling pointers. Overloads select the printed test element type.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `const CTypedPtrArray<int> &arr` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer container to inspect; its contents are dereferenced for printing. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-test_listarray-176"></a>
## `test_listarray`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:176` through line 261. Scope: `external`. Kind: C++ function/method.

```cpp
void test_listarray()
```

**Purpose (source comment):** Test CTypedPtrArray with the minimal CIndex class

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-test_cvalue-269"></a>
## `test_CValue`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:269` through line 522. Scope: `external`. Kind: C++ function/method.

```cpp
void test_CValue()
```

**Purpose (source comment):** Test CTypedPtrArray with CValue struct

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-test_animal-529"></a>
## `test_Animal`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:529` through line 602. Scope: `external`. Kind: C++ function/method.

```cpp
void test_Animal()
```

**Purpose (source comment):** Test CTypedPtrArray with Animal class

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-test_int_ptr-609"></a>
## `test_int_ptr`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:609` through line 660. Scope: `external`. Kind: C++ function/method.

```cpp
void test_int_ptr()
```

**Purpose (source comment):** Test CTypedPtrArray with int pointer

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-main-719"></a>
## `main`

Source: `source/crack_library_tet/test_CCrack_tet/test_ctpa.cc:719` through line 731. Scope: `external`. Kind: C++ function/method.

```cpp
int main ()
```

**Purpose (curated from implementation):** Run the standalone CTypedPtrArray demonstration/tests covering pointer storage, copying, resizing, insertion/removal and ownership operations. This is test support, not the BSAM analysis executable.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.
