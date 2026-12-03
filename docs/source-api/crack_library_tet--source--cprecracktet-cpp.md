# `source/crack_library_tet/source/CPreCrackTet.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `744fcef863ae80d4e2758f3dcd2ca0bc8e9216958cf11273f112c17b332b3880`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 12 | `void INIT_T(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* opt, int* min);` |
| 14 | `void INIT_ELE_T(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* opt, int* min);` |
| 16 | `void INSERTCRACK_T(int* np, int* n, int* e, int* g, double u[3], int* f);` |
| 17 | `void DELETEENTITY_T();` |
| 18 | `void SETOPTION_T(int* n, int* ori, double* ang, double norm[3]);` |
| 19 | `void GETNODALVALUE_T(int* n, int* e, double* dt, int* z);` |
| 20 | `void GETELEVALUE_T(int* n, int* e, double* norm, int* twin);` |
| 21 | `void REMOVECRACK_T(int* n, double* val, int* f);` |
| 22 | `void WRITECRACK_T(char* str, unsigned int str_len);` |
| 23 | `void READCRACK_T(char* str, int* flg, unsigned int str_len);` |
| 24 | `void PUTELEVALUE_T(int* n, int* e, double* norm, double* damage);` |
| 25 | `void GROWCRACKS_T(int* n, int* f);` |
| 26 | `void PUTNODALDAMAGE_T(int* n, int* e, double* dmg);` |
| 39 | `void INIT_T(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* opt, int* min)` |
| 89 | `void INIT_ELE_T(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* opt, int* min)` |
| 144 | `void INSERTCRACK_T(int* np, int* n, int* e, int* g, double u[3], int* f)` |
| 192 | `void SETOPTION_T(int* n, int* ori, double* ang, double norm[3])` |
| 208 | `void GETNODALVALUE_T(int* n, int* e, double* dt, int* z)` |
| 233 | `void GETELEVALUE_T(int* n, int* e, double* norm, int* twin)` |
| 250 | `void REMOVECRACK_T(int* n, double* val, int* f)` |
| 265 | `void WRITECRACK_T(char* str, unsigned int str_len)` |
| 362 | `void READCRACK_T(char* str, int* flg, unsigned int str_len)` |
| 492 | `void PUTELEVALUE_T(int* n, int* e, double* norm, double* damage)` |
| 529 | `void GROWCRACKS_T(int* n, int* f)` |
| 541 | `void PUTNODALDAMAGE_T(int* n, int* e, double* dmg)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init_t_](#routine-init_t_-41) | `external` | 41 |
| [init_ele_t_](#routine-init_ele_t_-91) | `external` | 91 |
| [insertcrack_t_](#routine-insertcrack_t_-146) | `external` | 146 |
| [deleteentity_t_](#routine-deleteentity_t_-177) | `external` | 177 |
| [setoption_t_](#routine-setoption_t_-194) | `external` | 194 |
| [getnodalvalue_t_](#routine-getnodalvalue_t_-210) | `external` | 210 |
| [getelevalue_t_](#routine-getelevalue_t_-235) | `external` | 235 |
| [removecrack_t_](#routine-removecrack_t_-252) | `external` | 252 |
| [writecrack_t_](#routine-writecrack_t_-267) | `external` | 267 |
| [readcrack_t_](#routine-readcrack_t_-364) | `external` | 364 |
| [putelevalue_t_](#routine-putelevalue_t_-494) | `external` | 494 |
| [growcracks_t_](#routine-growcracks_t_-531) | `external` | 531 |
| [putnodaldamage_t_](#routine-putnodaldamage_t_-543) | `external` | 543 |

<a id="routine-init_t_-41"></a>
## `init_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:41` through line 86. Scope: `external`. Kind: C++ function/method.

```cpp
void init_t_(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* opt, int* min)
#endif
```

**Purpose (curated from implementation):** Append a tetrahedral (four corner plus six midside connectivity entries) crack entity, copy nodal coordinates and nodal material directions, convert supplied 1-based connectivity to zero-based, and build element-neighbor information. Uses global state; call the matching DELETEENTITY variant to release it.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of nodes; Nod, v1 and v2 each contain 3*n contiguous double entries. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of elements. (curated from implementation at the stated source location) |
| `Tet` | `int* Tet` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 10*e connectivity integers, four corner positions then six midside positions per tetrahedron, each 1-based. (curated from implementation at the stated source location) |
| `Nod` | `double* Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input coordinates laid out x,y,z for node 1, then node 2, and so on; 3*n entries in model length units. (curated from implementation at the stated source location) |
| `v1` | `double* v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction laid out as three components per node; used by fiber-based crack orientation. (curated from implementation at the stated source location) |
| `v2` | `double* v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second direction laid out as three components per node; stored as nx for crack-plane construction. (curated from implementation at the stated source location) |
| `opt` | `int* opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input crack-zone/length rule stored as opt_zone; 0 selects finite tier-limited propagation in the shown growth code. (curated from implementation at the stated source location) |
| `min` | `int* min` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input lower bound g_Min on the discrete growth-tier limit; INSERTCRACK clamps its g argument to at least this value. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_ele_t_-91"></a>
## `init_ele_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:91` through line 141. Scope: `external`. Kind: C++ function/method.

```cpp
void init_ele_t_(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* opt, int* min)
#endif
```

**Purpose (curated from implementation):** Append a tetrahedral (four corner plus six midside connectivity entries) crack entity with element-based material directions. Nodal direction vectors are zeroed; v1/v2 supply three components for each element rather than each node. Builds element-neighbor information.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of nodes; Nod contains 3*n doubles. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of elements; v1 and v2 each contain 3*e doubles. (curated from implementation at the stated source location) |
| `Tet` | `int* Tet` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 10*e connectivity integers, four corner positions then six midside positions per tetrahedron, each 1-based. (curated from implementation at the stated source location) |
| `Nod` | `double* Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input coordinates laid out x,y,z for node 1, then node 2, and so on; 3*n entries in model length units. (curated from implementation at the stated source location) |
| `v1` | `double* v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction, three contiguous components per element (3*e doubles). (curated from implementation at the stated source location) |
| `v2` | `double* v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second direction, three contiguous components per element (3*e doubles). (curated from implementation at the stated source location) |
| `opt` | `int* opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input crack-zone/length rule stored as opt_zone; 0 selects finite tier-limited propagation in the shown growth code. (curated from implementation at the stated source location) |
| `min` | `int* min` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input lower bound g_Min on the discrete growth-tier limit; INSERTCRACK clamps its g argument to at least this value. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-insertcrack_t_-146"></a>
## `insertcrack_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:146` through line 172. Scope: `external`. Kind: C++ function/method.

```cpp
void insertcrack_t_(int* np, int* n, int* e, int* g, double u[3], int* f)
#endif
```

**Purpose (curated from implementation):** Initialize a cohesive crack at the selected element and insertion point, enforce the entity minimum growth-tier limit, then extend/partition the crack geometry. Sets dmin=0.2 and refreshes orientation vectors. If InitCohesive rejects insertion, f is left unchanged; initialize it before calling.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `np` | `int* np` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input discrete crack-gap/neighborhood tier parameter stored as nGap; this is not a physical length in model units. (curated from implementation at the stated source location) |
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `g` | `int* g` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input discrete growth-tier limit g_Rate, clamped to at least the entity g_Min. (curated from implementation at the stated source location) |
| `u` | `double u[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component insertion point in the same coordinate system and length units as Nod. (curated from implementation at the stated source location) |
| `f` | `int* f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output AddCohesive result only when initialization succeeds: positive cohesive-list element count on success, -1 on failed addition. Otherwise unchanged by this wrapper. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-deleteentity_t_-177"></a>
## `deleteentity_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:177` through line 189. Scope: `external`. Kind: C++ function/method.

```cpp
void deleteentity_t_()
#endif
```

**Purpose (curated from implementation):** Delete all crack entities, their owned geometry/cohesive data, and clear this library's global Entity_list. Invalidates entity/node/element references from prior initialization; takes no selector.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-setoption_t_-194"></a>
## `setoption_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:194` through line 205. Scope: `external`. Kind: C++ function/method.

```cpp
void setoption_t_(int* n, int* ori, double* ang, double norm[3])
#endif
```

**Purpose (curated from implementation):** Set orientation mode, rotation angle and fixed normal for one existing crack entity. It stores these values for subsequent insertion/growth; it does not itself insert a crack.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `ori` | `int* ori` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rule: 0 derives the crack plane from material/fiber directions with angular rotation, 1 uses a fixed supplied normal, 2 uses evolving element normals. (curated from implementation at the stated source location) |
| `ang` | `double* ang` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rotation angle in radians, consumed by adjustAngle; distinct from degree-valued input-deck angles that the Fortran caller may convert. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input Three-component crack-normal vector in the mesh/global Cartesian frame; dimensionless direction components. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getnodalvalue_t_-210"></a>
## `getnodalvalue_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:210` through line 230. Scope: `external`. Kind: C++ function/method.

```cpp
void getnodalvalue_t_(int* n, int* e, double* dt, int* z)
#endif
```

**Purpose (curated from implementation):** Return the node's signed crack-distance value and current zone code. Zone 1 forces negative absolute distance, zone 2 forces positive absolute distance; other zones preserve the stored sign.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `dt` | `double* dt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output signed distance/level-set value from CNoc::dt, in model length units where it represents distance. The wrapper enforces sign by zone for codes 1 and 2. (curated from implementation at the stated source location) |
| `z` | `int* z` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output nodal zone code stored by crack partitioning; 1 and 2 denote opposite crack sides and 0 is neutral/unsigned. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getelevalue_t_-235"></a>
## `getelevalue_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:235` through line 247. Scope: `external`. Kind: C++ function/method.

```cpp
void getelevalue_t_(int* n, int* e, double* norm, int* twin)
#endif
```

**Purpose (curated from implementation):** Return the selected element's stored crack-normal vector and zone/twin indicator without changing state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `norm` | `double* norm` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Three-component crack-normal vector in the mesh/global Cartesian frame; dimensionless direction components. (curated from implementation at the stated source location) |
| `twin` | `int* twin` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output element zone value. Despite its name it is not the number of enriched twins. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-removecrack_t_-252"></a>
## `removecrack_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:252` through line 262. Scope: `external`. Kind: C++ function/method.

```cpp
void removecrack_t_(int* n, double* val, int* f)
#endif
```

**Purpose (curated from implementation):** Remove idle cohesive crack groups whose constituent element damage does not exceed the supplied threshold, rebuild crack/zone geometry, and return whether removal occurred. This is a state-changing topology operation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `val` | `double* val` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input damage threshold stored as dmax; a crack is removable when no constituent element has damage greater than this value. (curated from implementation at the stated source location) |
| `f` | `int* f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output 1 when at least one crack group was removed; -1 when none was removable. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-writecrack_t_-267"></a>
## `writecrack_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:267` through line 359. Scope: `external`. Kind: C++ function/method.

```cpp
void writecrack_t_(char* str, unsigned int str_len)
#endif
```

**Purpose (curated from implementation):** Write all entities' crack restart geometry to a textual file: entity/node/element/crack counts, nodal zones and distances, element zone/damage-zone/tier/normals, and cohesive element/tier lists. Does not serialize the original mesh or all material damage state. Returns without writing when no entities exist; no explicit I/O status is returned. In this tetrahedral implementation, zero-crack entities still emit nodal/element records while READCRACK_T skips them; mixed/empty-entity round trips require verification.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `char* str` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename character pointer. The implementation constructs std::string(str) before truncating, so this C++ path expects a NUL-terminated accessible string; trim trailing Fortran padding deliberately. (curated from implementation at the stated source location) |
| `str_len` | `unsigned int str_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename substring length passed by value as unsigned int; ordinary Fortran calls rely on a compiler-specific trailing character-length ABI, not a portable BIND(C) declaration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-readcrack_t_-364"></a>
## `readcrack_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:364` through line 489. Scope: `external`. Kind: C++ function/method.

```cpp
void readcrack_t_(char* str, int* flg, unsigned int str_len)
#endif
```

**Purpose (curated from implementation):** Load crack geometry into already initialized entities of matching node/element counts. Deletes existing cohesive lists before attempting file open/validation, restores nodal signed zones/distances and cohesive topology, then marks active crack elements. Formatted extraction is used even though the stream is opened with ios::binary; this is the textual WRITECRACK format, not a portable binary schema.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `char* str` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename character pointer. The implementation constructs std::string(str) before truncating, so this C++ path expects a NUL-terminated accessible string; trim trailing Fortran padding deliberately. (curated from implementation at the stated source location) |
| `flg` | `int* flg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output status: 1 initially/success path, -1 if no initialized entities, -2 if file open fails, -3 if entity count mismatches, -4 if a node/element count mismatches. Midstream malformed/truncated records are not comprehensively checked. Existing cohesive lists may already have been cleared when an error is returned. (curated from implementation at the stated source location) |
| `str_len` | `unsigned int str_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename substring length passed by value as unsigned int; ordinary Fortran calls rely on a compiler-specific trailing character-length ABI, not a portable BIND(C) declaration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-putelevalue_t_-494"></a>
## `putelevalue_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:494` through line 526. Scope: `external`. Kind: C++ function/method.

```cpp
void putelevalue_t_(int* n, int* e, double* norm, double* damage)
#endif
```

**Purpose (curated from implementation):** Update one element's damage scalar and, unless its tier is zero or damage-zone code is one, its evolving crack normal. A damage update still occurs when the normal-update guard returns early.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `norm` | `double* norm` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input Three-component crack-normal vector in the mesh/global Cartesian frame; dimensionless direction components. Ignored for normal replacement when tier==0 or dzone==1. (curated from implementation at the stated source location) |
| `damage` | `double* damage` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element damage scalar copied to the crack library's element damage field; consumed by subsequent propagation/removal logic. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-growcracks_t_-531"></a>
## `growcracks_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:531` through line 538. Scope: `external`. Kind: C++ function/method.

```cpp
void growcracks_t_(int* n, int* f)
#endif
```

**Purpose (curated from implementation):** Propagate existing cohesive cracks in one entity through GrowCohesiveII, updating crack zones, distances, normals and damage neighborhoods. Its internal algorithm grows multiple cracks without merging; no new seed point is provided here.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `f` | `int* f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output -1 if no cohesive crack groups exist, otherwise the largest per-crack growth return from this update (zero when no growth). It is not a sum over all cracks. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-putnodaldamage_t_-543"></a>
## `putnodaldamage_t_`

Source: `source/crack_library_tet/source/CPreCrackTet.cpp:543` through line 551. Scope: `external`. Kind: C++ function/method.

```cpp
void putnodaldamage_t_(int* n, int* e, double* dmg)
#endif
```

**Purpose (curated from implementation):** Store one nodal damage scalar for subsequent crack propagation/damage updates; this wrapper does not itself advance a crack.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `dmg` | `double* dmg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal damage value copied directly into CNoc::dmg; no range clamp is performed by this wrapper. (curated from implementation at the stated source location) |

Return type: `void`.
