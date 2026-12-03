# `source/crack_library_reduced_spacing/source/Entity.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `d532c5249e9cc510e7cbc1b3fdded44227a1ea39757c0e3dfc12d9d631dc019f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CEntity::CEntity](#routine-centity-centity-9) | `crack_library_reduced_spacing` | 9 |
| [CEntity::~CEntity](#routine-centity-centity-16) | `crack_library_reduced_spacing` | 16 |
| [CEntity::AddNocCoor](#routine-centity-addnoccoor-22) | `crack_library_reduced_spacing` | 22 |
| [CEntity::AddHexElement](#routine-centity-addhexelement-40) | `crack_library_reduced_spacing` | 40 |
| [CEntity::AddHexElement](#routine-centity-addhexelement-56) | `crack_library_reduced_spacing` | 56 |
| [CEntity::AddTetElement](#routine-centity-addtetelement-79) | `crack_library_reduced_spacing` | 79 |
| [CEntity::AddTetElement](#routine-centity-addtetelement-98) | `crack_library_reduced_spacing` | 98 |
| [CEntity::deleteEntity](#routine-centity-deleteentity-126) | `crack_library_reduced_spacing` | 126 |
| [CEntity::AddNeighbor](#routine-centity-addneighbor-200) | `crack_library_reduced_spacing` | 200 |
| [CEntity::IsNeighbor](#routine-centity-isneighbor-287) | `crack_library_reduced_spacing` | 287 |
| [CEntity::crossProduct](#routine-centity-crossproduct-315) | `crack_library_reduced_spacing` | 315 |

<a id="routine-centity-centity-9"></a>
## `CEntity::CEntity`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:9` through line 14. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
CEntity::CEntity(void)
```

**Purpose (curated from implementation):** Initialize entity options, crack-orientation defaults, gap/tier settings and growth limits; mesh and cohesive objects are populated by later calls.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-centity-centity-16"></a>
## `CEntity::~CEntity`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:16` through line 19. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
CEntity::~CEntity(void)
```

**Purpose (curated from implementation):** Destroy the entity by calling deleteEntity to release its owned mesh, adjacency and cohesive records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-centity-addnoccoor-22"></a>
## `CEntity::AddNocCoor`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:22` through line 38. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::AddNocCoor(double p[3],double nv1[3],double nv2[3])
```

**Purpose (curated from implementation):** Append a node with position and first material vector, form its transverse auxiliary vector from nv1 cross nv2, and initialize crack sign/distance/zone/damage flags.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `p` | `double p[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component input position; in signDT this is a point on the crack plane. (curated from implementation at the stated source location) |
| `nv1` | `double nv1[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component first material/fiber direction vector. (curated from implementation at the stated source location) |
| `nv2` | `double nv2[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component second supplied direction; its cross product with nv1 defines the stored auxiliary orientation. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addhexelement-40"></a>
## `CEntity::AddHexElement`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:40` through line 54. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::AddHexElement(int noc[])
```

**Purpose (curated from implementation):** Append a hexahedral connectivity record and initialize crack/damage/tier state. The overload with direction vectors also stores the first material vector and their cross product.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element corner-node indices used by the C++ entity; outer Fortran wrappers convert one-based connectivity. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addhexelement-56"></a>
## `CEntity::AddHexElement`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:56` through line 77. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::AddHexElement(int noc[],double nv1[],double nv2[])
```

**Purpose (curated from implementation):** Append a hexahedral connectivity record and initialize crack/damage/tier state. The overload with direction vectors also stores the first material vector and their cross product.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element corner-node indices used by the C++ entity; outer Fortran wrappers convert one-based connectivity. (curated from implementation at the stated source location) |
| `nv1` | `double nv1[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component first material/fiber direction vector. (curated from implementation at the stated source location) |
| `nv2` | `double nv2[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component second supplied direction; its cross product with nv1 defines the stored auxiliary orientation. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addtetelement-79"></a>
## `CEntity::AddTetElement`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:79` through line 97. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::AddTetElement(int noc[], int moc[])
```

**Purpose (curated from implementation):** Append a tetrahedral record with corner and midside connectivity and initial crack/damage/tier state; the orientation overload additionally stores material vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element corner-node indices used by the C++ entity; outer Fortran wrappers convert one-based connectivity. (curated from implementation at the stated source location) |
| `moc` | `int moc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based midside-node indices for the quadratic tetrahedral connectivity. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addtetelement-98"></a>
## `CEntity::AddTetElement`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:98` through line 123. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::AddTetElement(int noc[], int moc[], double nv1[], double nv2[])
```

**Purpose (curated from implementation):** Append a tetrahedral record with corner and midside connectivity and initial crack/damage/tier state; the orientation overload additionally stores material vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element corner-node indices used by the C++ entity; outer Fortran wrappers convert one-based connectivity. (curated from implementation at the stated source location) |
| `moc` | `int moc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based midside-node indices for the quadratic tetrahedral connectivity. (curated from implementation at the stated source location) |
| `nv1` | `double nv1[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component first material/fiber direction vector. (curated from implementation at the stated source location) |
| `nv2` | `double nv2[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component second supplied direction; its cross product with nv1 defines the stored auxiliary orientation. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-deleteentity-126"></a>
## `CEntity::deleteEntity`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:126` through line 198. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::deleteEntity()
```

**Purpose (curated from implementation):** Delete owned node/element objects and their adjacency entries, clear their pointer lists, and release cohesive records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-addneighbor-200"></a>
## `CEntity::AddNeighbor`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:200` through line 285. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::AddNeighbor()
```

**Purpose (curated from implementation):** Populate node-to-element incidence and per-element neighbor lists by shared-node traversal, excluding self entries and duplicates.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-isneighbor-287"></a>
## `CEntity::IsNeighbor`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:287` through line 313. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CEntity::IsNeighbor(int a,int b)
```

**Purpose (curated from implementation):** Return whether element b is eligible to be appended to element a's neighbor list: false for self or an already listed neighbor, true otherwise. It does not independently test geometric adjacency.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `int a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first element index. (curated from implementation at the stated source location) |
| `b` | `int b` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second element index. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-crossproduct-315"></a>
## `CEntity::crossProduct`

Source: `source/crack_library_reduced_spacing/source/Entity.cpp:315` through line 320. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CEntity::crossProduct(double v1[],double v2[],double v3[])
```

**Purpose (curated from implementation):** Calculate the three-component cross product v1 cross v2 and write v3.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v1` | `double v1[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component first input vector. (curated from implementation at the stated source location) |
| `v2` | `double v2[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component second input vector. (curated from implementation at the stated source location) |
| `v3` | `double v3[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component output cross-product vector. (curated from implementation at the stated source location) |

Return type: `void`.
