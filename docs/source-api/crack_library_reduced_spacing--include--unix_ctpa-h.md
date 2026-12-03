# `source/crack_library_reduced_spacing/include/unix_ctpa.h`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `b8db9a6d7ad4ace8fe668bb23cc4768215250bbb988c0683cc10069b1dc8e6f1`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 110 | `CTypedPtrArray ();` |
| 111 | `~CTypedPtrArray ();` |
| 119 | `void SetCapacity(int NewCapacity, int NewGrowBy = 128);` |
| 124 | `void SetSize(int NewSize, int NewGrowBy = 128);` |
| 129 | `void FreeExtra();` |
| 137 | `int      Add (T ptr);` |
| 144 | `int      Append (const CTypedPtrArray<T> &src);` |
| 150 | `void       InsertAt (int index, T ptr, int count = 1);` |
| 156 | `void      InsertAt (int index, const CTypedPtrArray<T> &src);` |
| 162 | `void      SetAt (int index, T ptr);` |
| 169 | `void      SetAtGrow (int index, T ptr);` |
| 176 | `void     Copy (const CTypedPtrArray<T> &src);` |
| 185 | `T&      ElementAt (int index);` |
| 191 | `T      GetAt(int index) const;` |
| 198 | `T&      operator [] (int index);` |
| 205 | `T      operator [] (int index) const;` |
| 214 | `void      DeleteTargetAt (int index, int count = 1);` |
| 220 | `void      DeleteTargetFrom (int index);` |
| 226 | `void      DeleteAllTargets ();` |
| 232 | `void      NullifyAll ();` |
| 242 | `void      RemoveAt (int index, int count = 1);` |
| 248 | `void      RemoveAll ();` |
| 254 | `void     DeleteAndRemoveAll ();` |
| 264 | `int     GetCapacity() const;` |
| 270 | `int      GetSize() const;` |
| 277 | `int      GetCount() const;` |
| 283 | `int      GetUpperBound() const;` |
| 289 | `bool      IsEmpty () const;` |
| 299 | `void debug_msg (string msg);` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CTypedPtrArray&lt;T&gt;::CTypedPtrArray](#routine-ctypedptrarray-t-ctypedptrarray-322) | `external` | 322 |
| [CTypedPtrArray&lt;T&gt;::~CTypedPtrArray](#routine-ctypedptrarray-t-ctypedptrarray-336) | `external` | 336 |
| [CTypedPtrArray&lt;T&gt;::SetCapacity](#routine-ctypedptrarray-t-setcapacity-371) | `external` | 371 |
| [CTypedPtrArray&lt;T&gt;::SetSize](#routine-ctypedptrarray-t-setsize-429) | `external` | 429 |
| [CTypedPtrArray&lt;T&gt;::FreeExtra](#routine-ctypedptrarray-t-freeextra-453) | `external` | 453 |
| [CTypedPtrArray&lt;T&gt;::Add](#routine-ctypedptrarray-t-add-484) | `external` | 484 |
| [CTypedPtrArray&lt;T&gt;::Append](#routine-ctypedptrarray-t-append-527) | `external` | 527 |
| [CTypedPtrArray&lt;T&gt;::InsertAt](#routine-ctypedptrarray-t-insertat-600) | `external` | 600 |
| [CTypedPtrArray&lt;T&gt;::InsertAt](#routine-ctypedptrarray-t-insertat-662) | `external` | 662 |
| [CTypedPtrArray&lt;T&gt;::SetAt](#routine-ctypedptrarray-t-setat-706) | `external` | 706 |
| [CTypedPtrArray&lt;T&gt;::SetAtGrow](#routine-ctypedptrarray-t-setatgrow-743) | `external` | 743 |
| [CTypedPtrArray&lt;T&gt;::Copy](#routine-ctypedptrarray-t-copy-793) | `external` | 793 |
| [CTypedPtrArray&lt;T&gt;::ElementAt](#routine-ctypedptrarray-t-elementat-820) | `external` | 820 |
| [CTypedPtrArray&lt;T&gt;::GetAt](#routine-ctypedptrarray-t-getat-837) | `external` | 837 |
| [CTypedPtrArray&lt;T&gt;::operator []](#routine-ctypedptrarray-t-operator-848) | `external` | 848 |
| [CTypedPtrArray&lt;T&gt;::operator []](#routine-ctypedptrarray-t-operator-859) | `external` | 859 |
| [CTypedPtrArray&lt;T&gt;::DeleteTargetAt](#routine-ctypedptrarray-t-deletetargetat-889) | `external` | 889 |
| [CTypedPtrArray&lt;T&gt;::DeleteTargetFrom](#routine-ctypedptrarray-t-deletetargetfrom-916) | `external` | 916 |
| [CTypedPtrArray&lt;T&gt;::DeleteAllTargets](#routine-ctypedptrarray-t-deletealltargets-923) | `external` | 923 |
| [CTypedPtrArray&lt;T&gt;::NullifyAll](#routine-ctypedptrarray-t-nullifyall-942) | `external` | 942 |
| [CTypedPtrArray&lt;T&gt;::RemoveAt](#routine-ctypedptrarray-t-removeat-968) | `external` | 968 |
| [CTypedPtrArray&lt;T&gt;::RemoveAll](#routine-ctypedptrarray-t-removeall-990) | `external` | 990 |
| [CTypedPtrArray&lt;T&gt;::DeleteAndRemoveAll](#routine-ctypedptrarray-t-deleteandremoveall-1007) | `external` | 1007 |
| [CTypedPtrArray&lt;T&gt;::GetCapacity](#routine-ctypedptrarray-t-getcapacity-1021) | `external` | 1021 |
| [CTypedPtrArray&lt;T&gt;::GetSize](#routine-ctypedptrarray-t-getsize-1027) | `external` | 1027 |
| [CTypedPtrArray&lt;T&gt;::GetCount](#routine-ctypedptrarray-t-getcount-1033) | `external` | 1033 |
| [CTypedPtrArray&lt;T&gt;::GetUpperBound](#routine-ctypedptrarray-t-getupperbound-1046) | `external` | 1046 |
| [CTypedPtrArray&lt;T&gt;::IsEmpty](#routine-ctypedptrarray-t-isempty-1053) | `external` | 1053 |
| [CTypedPtrArray&lt;T&gt;::debug_msg](#routine-ctypedptrarray-t-debug_msg-1064) | `external` | 1064 |
| [CTypedPtrArray&lt;T&gt;::debug_msg](#routine-ctypedptrarray-t-debug_msg-1070) | `external` | 1070 |

<a id="routine-ctypedptrarray-t-ctypedptrarray-322"></a>
## `CTypedPtrArray<T>::CTypedPtrArray`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:322` through line 328. Scope: `external`. Kind: C++ function/method.

```cpp
CTypedPtrArray<T>::CTypedPtrArray ()
 :
 GrowBy(128)
```

**Purpose (curated from implementation):** Construct an empty pointer-array wrapper with GrowBy=128 and assert in debug builds that the template parameter is a pointer type. Member vector storage starts empty; pointee objects are not created.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-ctypedptrarray-t-ctypedptrarray-336"></a>
## `CTypedPtrArray<T>::~CTypedPtrArray`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:336` through line 337. Scope: `external`. Kind: C++ function/method.

```cpp
CTypedPtrArray<T>::~CTypedPtrArray ()
```

**Purpose (curated from implementation):** Destroy the wrapper and its vector storage. The destructor body is empty and does not delete the objects addressed by stored pointers; explicit target deletion is a separate operation.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-ctypedptrarray-t-setcapacity-371"></a>
## `CTypedPtrArray<T>::SetCapacity`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:371` through line 393. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::SetCapacity(int NewCapacity, int NewGrowBy)
```

**Purpose (curated from implementation):** Change allocation capacity while preserving existing pointer entries and set the future growth increment. Growth reserves at least the requested capacity; a smaller request copies/swaps the existing vector and does not truncate its logical size. Nonpositive requests assert in debug and otherwise return.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NewCapacity` | `int NewCapacity` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Requested positive pointer-slot capacity, independent of logical entry count. (curated from implementation at the stated source location) |
| `NewGrowBy` | `int NewGrowBy` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | New capacity growth increment (default 128 in the declaration); nonpositive values disable automatic growth in Add/Append/InsertAt/SetAtGrow. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-setsize-429"></a>
## `CTypedPtrArray<T>::SetSize`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:429` through line 444. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::SetSize(int NewSize, int NewGrowBy)
```

**Purpose (curated from implementation):** Set the growth increment and resize when the request exceeds capacity or is smaller than current size. New entries created by the allocation branch are NULL. In this implementation a requested increase within existing capacity performs no resize; callers must not assume full std::vector::resize behavior. Shrinking removes pointer entries without deleting targets.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `NewSize` | `int NewSize` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Requested positive logical pointer count; zero asserts in debug and otherwise does nothing. (curated from implementation at the stated source location) |
| `NewGrowBy` | `int NewGrowBy` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Capacity growth increment saved for subsequent operations, default 128 at declaration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-freeextra-453"></a>
## `CTypedPtrArray<T>::FreeExtra`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:453` through line 456. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::FreeExtra()
```

**Purpose (curated from implementation):** Attempt to reduce surplus vector capacity by calling SetCapacity(GetSize()). On an empty array this passes zero and can trigger the debug assertion; it does not delete any pointee.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-ctypedptrarray-t-add-484"></a>
## `CTypedPtrArray<T>::Add`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:484` through line 502. Scope: `external`. Kind: C++ function/method.

```cpp
int CTypedPtrArray<T>::Add(T ptr)
```

**Purpose (curated from implementation):** Append one pointer value and return its new zero-based index. Reserve additional storage when permitted; return -1 without adding when capacity is exhausted and automatic growth is disabled. Pointee ownership is not transferred or deleted by this operation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ptr` | `T ptr` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer value to append; no object copy is made. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ctypedptrarray-t-append-527"></a>
## `CTypedPtrArray<T>::Append`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:527` through line 548. Scope: `external`. Kind: C++ function/method.

```cpp
int CTypedPtrArray<T>::Append(const CTypedPtrArray<T> &src)
```

**Purpose (curated from implementation):** Append shallow copies of all pointer entries from another wrapper, preserving source order, and return the first appended zero-based index. Return -1 when more capacity is needed but growth is disabled. The pointees remain shared.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `src` | `const CTypedPtrArray<T> &src` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Source wrapper whose pointer values are read; source targets are not cloned. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ctypedptrarray-t-insertat-600"></a>
## `CTypedPtrArray<T>::InsertAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:600` through line 629. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::InsertAt (int index, T ptr, int count)
```

**Purpose (curated from implementation):** Insert either count copies of ptr or a shallow copy of src at a zero-based index, shifting later entries. Indices beyond the end create intervening NULL slots. Automatic allocation follows GrowBy and the method returns without insertion when growth is disabled. The overloads share this contract; neither deletes pointees.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nonnegative insertion position; values beyond current size produce a gap of NULL slots. (curated from implementation at the stated source location) |
| `ptr` | `T ptr` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer value inserted count times in the scalar-pointer overload. Repeated values alias the same target. (curated from implementation at the stated source location) |
| `count` | `int count` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Positive number of pointer copies, default 1 at declaration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-insertat-662"></a>
## `CTypedPtrArray<T>::InsertAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:662` through line 690. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::InsertAt (int index, const CTypedPtrArray<T> &src)
```

**Purpose (curated from implementation):** Insert either count copies of ptr or a shallow copy of src at a zero-based index, shifting later entries. Indices beyond the end create intervening NULL slots. Automatic allocation follows GrowBy and the method returns without insertion when growth is disabled. The overloads share this contract; neither deletes pointees.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nonnegative insertion position; values beyond current size produce a gap of NULL slots. (curated from implementation at the stated source location) |
| `src` | `const CTypedPtrArray<T> &src` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Source pointer wrapper in the array overload; entries are shallow-copied in order. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-setat-706"></a>
## `CTypedPtrArray<T>::SetAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:706` through line 712. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::SetAt (int index, T ptr)
```

**Purpose (curated from implementation):** Replace a pointer at an existing zero-based position. Debug assertions check bounds; neither the overwritten pointee nor the new pointee is copied or deleted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing entry index in 0..GetSize()-1. (curated from implementation at the stated source location) |
| `ptr` | `T ptr` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Replacement pointer value; caller remains responsible for displaced target ownership. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-setatgrow-743"></a>
## `CTypedPtrArray<T>::SetAtGrow`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:743` through line 769. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::SetAtGrow (int index, T ptr)
```

**Purpose (curated from implementation):** Replace an existing pointer or extend the array through a requested position, filling any gap with NULLs. When new allocation is needed but GrowBy disallows it, returns without adding. Replacing an entry does not delete its old target.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nonnegative target position; can lie beyond current logical size. (curated from implementation at the stated source location) |
| `ptr` | `T ptr` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer value to store at that position. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-copy-793"></a>
## `CTypedPtrArray<T>::Copy`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:793` through line 807. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::Copy(const CTypedPtrArray<T> &src)
```

**Purpose (curated from implementation):** Replace this wrapper with shallow copies of another wrapper's pointer entries. Debug builds assert that the destination is empty; release builds clear it without deleting previous targets. Capacity is grown as necessary. Source and destination then refer to the same pointees.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `src` | `const CTypedPtrArray<T> &src` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Source pointer wrapper; targets are not cloned. Avoid self-copy because the destination is cleared first. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-elementat-820"></a>
## `CTypedPtrArray<T>::ElementAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:820` through line 827. Scope: `external`. Kind: C++ function/method.

```cpp
T&
CTypedPtrArray<T>::ElementAt(int index)
```

**Purpose (curated from implementation):** Return a mutable reference to the pointer stored at an existing index, allowing assignment of that slot. Debug assertions check bounds; assigning through it does not delete the prior target.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing zero-based pointer-slot index. (curated from implementation at the stated source location) |

Return type: `T&`.

<a id="routine-ctypedptrarray-t-getat-837"></a>
## `CTypedPtrArray<T>::GetAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:837` through line 843. Scope: `external`. Kind: C++ function/method.

```cpp
T CTypedPtrArray<T>::GetAt(int index) const
```

**Purpose (curated from implementation):** Return a copy of the pointer stored at an existing index. Debug assertions check bounds; the returned pointer aliases the stored target.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing zero-based pointer-slot index. (curated from implementation at the stated source location) |

Return type: `T`.

<a id="routine-ctypedptrarray-t-operator-848"></a>
## `CTypedPtrArray<T>::operator []`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:848` through line 854. Scope: `external`. Kind: C++ function/method.

```cpp
T& CTypedPtrArray<T>::operator [] (int index)
```

**Purpose (curated from implementation):** Access a pointer slot by zero-based index. The nonconst overload returns a mutable reference to the pointer; the const overload returns a pointer value. Debug assertions check bounds; no target ownership change occurs.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing zero-based pointer-slot index. (curated from implementation at the stated source location) |

Return type: `T&`.

<a id="routine-ctypedptrarray-t-operator-859"></a>
## `CTypedPtrArray<T>::operator []`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:859` through line 865. Scope: `external`. Kind: C++ function/method.

```cpp
T CTypedPtrArray<T>::operator [] (int index) const
```

**Purpose (curated from implementation):** Access a pointer slot by zero-based index. The nonconst overload returns a mutable reference to the pointer; the const overload returns a pointer value. Debug assertions check bounds; no target ownership change occurs.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing zero-based pointer-slot index. (curated from implementation at the stated source location) |

Return type: `T`.

<a id="routine-ctypedptrarray-t-deletetargetat-889"></a>
## `CTypedPtrArray<T>::DeleteTargetAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:889` through line 901. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::DeleteTargetAt(int index, int count)
```

**Purpose (curated from implementation):** Delete each dynamically allocated target in a contiguous range and set those pointer slots to NULL. Logical size and entry positions are retained; duplicate alias pointers in the range can lead to repeated deletion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | First existing zero-based pointer-slot index. (curated from implementation at the stated source location) |
| `count` | `int count` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Positive number of consecutive targets to delete, default 1; index+count must not exceed logical size. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-deletetargetfrom-916"></a>
## `CTypedPtrArray<T>::DeleteTargetFrom`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:916` through line 919. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::DeleteTargetFrom(int index)
```

**Purpose (curated from implementation):** Delete targets from the selected index through the final entry, setting those slots to NULL while retaining size. Delegates to DeleteTargetAt.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | First existing zero-based slot whose target will be deleted. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-deletealltargets-923"></a>
## `CTypedPtrArray<T>::DeleteAllTargets`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:923` through line 930. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::DeleteAllTargets()
```

**Purpose (curated from implementation):** Delete every stored dynamic target and set each entry to NULL, retaining logical size/capacity. Targets must be owned uniquely enough to avoid deleting aliases twice.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-ctypedptrarray-t-nullifyall-942"></a>
## `CTypedPtrArray<T>::NullifyAll`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:942` through line 946. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::NullifyAll()
```

**Purpose (curated from implementation):** Set every stored pointer to NULL without deleting any target or changing size. Save/release target ownership separately before this call when required.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-ctypedptrarray-t-removeat-968"></a>
## `CTypedPtrArray<T>::RemoveAt`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:968` through line 978. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::RemoveAt(int index, int count)
```

**Purpose (curated from implementation):** Erase a contiguous range of pointer entries and shift later entries down; target objects are not deleted. Debug assertions check the range.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `index` | `int index` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | First existing zero-based pointer index to erase. (curated from implementation at the stated source location) |
| `count` | `int count` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Positive number of entries to erase, default 1; index+count must not exceed logical size. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-removeall-990"></a>
## `CTypedPtrArray<T>::RemoveAll`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:990` through line 994. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::RemoveAll()
```

**Purpose (curated from implementation):** Remove all pointer entries by popping the vector; no target objects are deleted. Logical size becomes zero and vector capacity is retained.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-ctypedptrarray-t-deleteandremoveall-1007"></a>
## `CTypedPtrArray<T>::DeleteAndRemoveAll`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1007` through line 1015. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::DeleteAndRemoveAll()
```

**Purpose (curated from implementation):** Delete each pointer target and remove its entry until the array is empty. This combines target deletion with logical clearing; duplicate aliases must not represent independently owned targets.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-ctypedptrarray-t-getcapacity-1021"></a>
## `CTypedPtrArray<T>::GetCapacity`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1021` through line 1024. Scope: `external`. Kind: C++ function/method.

```cpp
int CTypedPtrArray<T>::GetCapacity () const
```

**Purpose (curated from implementation):** Return the std::vector capacity as int: the number of pointer slots currently reserved, not the logical entry count.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-ctypedptrarray-t-getsize-1027"></a>
## `CTypedPtrArray<T>::GetSize`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1027` through line 1030. Scope: `external`. Kind: C++ function/method.

```cpp
int CTypedPtrArray<T>::GetSize () const
```

**Purpose (curated from implementation):** Return the current logical pointer-entry count as int, including NULL entries.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-ctypedptrarray-t-getcount-1033"></a>
## `CTypedPtrArray<T>::GetCount`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1033` through line 1036. Scope: `external`. Kind: C++ function/method.

```cpp
int CTypedPtrArray<T>::GetCount () const
```

**Purpose (curated from implementation):** Return the current logical pointer-entry count as int; equivalent to GetSize.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-ctypedptrarray-t-getupperbound-1046"></a>
## `CTypedPtrArray<T>::GetUpperBound`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1046` through line 1049. Scope: `external`. Kind: C++ function/method.

```cpp
int CTypedPtrArray<T>::GetUpperBound () const
```

**Purpose (curated from implementation):** Return GetSize()-1, the largest valid zero-based index; returns -1 when empty.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-ctypedptrarray-t-isempty-1053"></a>
## `CTypedPtrArray<T>::IsEmpty`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1053` through line 1059. Scope: `external`. Kind: C++ function/method.

```cpp
bool CTypedPtrArray<T>::IsEmpty () const
```

**Purpose (curated from implementation):** Return true exactly when the underlying vector contains zero logical entries.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `bool`.

<a id="routine-ctypedptrarray-t-debug_msg-1064"></a>
## `CTypedPtrArray<T>::debug_msg`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1064` through line 1067. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::debug_msg(string msg)
```

**Purpose (curated from implementation):** Conditional diagnostic helper: the debug-enabled definition writes msg to standard output followed by a newline; the alternative build definition does nothing.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `msg` | `string msg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Message string passed by value; no formatting substitution is performed. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ctypedptrarray-t-debug_msg-1070"></a>
## `CTypedPtrArray<T>::debug_msg`

Source: `source/crack_library_reduced_spacing/include/unix_ctpa.h:1070` through line 1071. Scope: `external`. Kind: C++ function/method.

```cpp
void CTypedPtrArray<T>::debug_msg(string msg)
```

**Purpose (curated from implementation):** Conditional diagnostic helper: the debug-enabled definition writes msg to standard output followed by a newline; the alternative build definition does nothing.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `msg` | `string msg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Message string passed by value; no formatting substitution is performed. (curated from implementation at the stated source location) |

Return type: `void`.
