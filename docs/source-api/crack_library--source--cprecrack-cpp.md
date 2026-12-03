# `source/crack_library/source/CPreCrack.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `8fb1f590bd06ecdfd3e199f54acb96c986b28757439a4496531f8783be07f37d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 31 | `void INIT(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *opt, int *min)` |
| 76 | `void INIT_ELE(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *opt, int *min)` |
| 130 | `void INSERTCRACK(int *np, int *n, int *e, int *g, double u[3], int *f)` |
| 184 | `void SETOPTION(int *n, int *ori, double *ang, double norm[3])` |
| 206 | `void GETNODALVALUE(int *n, int *e, double *dt, int *z)` |
| 230 | `void GETELEVALUE(int *n, int *e, double *norm, int *twin)` |
| 252 | `void REMOVECRACK(int *n, double *val, int *f)` |
| 277 | `void WRITECRACK(char *str, unsigned int str_len)` |
| 371 | `void READCRACK(char *str, int *flg, unsigned int str_len)` |
| 496 | `void PUTELEVALUE(int *n, int *e, double *norm, double *damage)` |
| 532 | `void GROWCRACKS(int *n, int *f)` |
| 548 | `void PUTNODALDAMAGE(int *n, int *e, double *dmg)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init_](#routine-init_-33) | `external` | 33 |
| [init_ele_](#routine-init_ele_-78) | `external` | 78 |
| [insertcrack_](#routine-insertcrack_-132) | `external` | 132 |
| [deleteentity_](#routine-deleteentity_-164) | `external` | 164 |
| [setoption_](#routine-setoption_-186) | `external` | 186 |
| [getnodalvalue_](#routine-getnodalvalue_-208) | `external` | 208 |
| [getelevalue_](#routine-getelevalue_-232) | `external` | 232 |
| [removecrack_](#routine-removecrack_-254) | `external` | 254 |
| [writecrack_](#routine-writecrack_-279) | `external` | 279 |
| [readcrack_](#routine-readcrack_-373) | `external` | 373 |
| [putelevalue_](#routine-putelevalue_-498) | `external` | 498 |
| [growcracks_](#routine-growcracks_-534) | `external` | 534 |
| [putnodaldamage_](#routine-putnodaldamage_-550) | `external` | 550 |

<a id="routine-init_-33"></a>
## `init_`

Source: `source/crack_library/source/CPreCrack.cpp:33` through line 72. Scope: `external`. Kind: C++ function/method.

```cpp
void init_(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *opt, int *min)
#endif
```

**Purpose (curated from implementation):** Append a eight-node hexahedral crack entity, copy nodal coordinates and nodal material directions, convert supplied 1-based connectivity to zero-based, and build element-neighbor information. Uses global state; call the matching DELETEENTITY variant to release it.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of nodes; Nod, v1 and v2 each contain 3*n contiguous double entries. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of elements. (curated from implementation at the stated source location) |
| `Hex` | `int *Hex` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 8*e connectivity integers, eight node positions per hexahedron, each 1-based. (curated from implementation at the stated source location) |
| `Nod` | `double *Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input coordinates laid out x,y,z for node 1, then node 2, and so on; 3*n entries in model length units. (curated from implementation at the stated source location) |
| `v1` | `double *v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction laid out as three components per node; used by fiber-based crack orientation. (curated from implementation at the stated source location) |
| `v2` | `double *v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second direction laid out as three components per node; stored as nx for crack-plane construction. (curated from implementation at the stated source location) |
| `opt` | `int *opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input crack-zone/length rule stored as opt_zone; 0 selects finite tier-limited propagation in the shown growth code. (curated from implementation at the stated source location) |
| `min` | `int *min` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input lower bound g_Min on the discrete growth-tier limit; INSERTCRACK clamps its g argument to at least this value. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_ele_-78"></a>
## `init_ele_`

Source: `source/crack_library/source/CPreCrack.cpp:78` through line 122. Scope: `external`. Kind: C++ function/method.

```cpp
void init_ele_(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *opt, int *min)
#endif
```

**Purpose (curated from implementation):** Append a eight-node hexahedral crack entity with element-based material directions. Nodal direction vectors are zeroed; v1/v2 supply three components for each element rather than each node. Builds element-neighbor information.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of nodes; Nod contains 3*n doubles. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input number of elements; v1 and v2 each contain 3*e doubles. (curated from implementation at the stated source location) |
| `Hex` | `int *Hex` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 8*e connectivity integers, eight node positions per hexahedron, each 1-based. (curated from implementation at the stated source location) |
| `Nod` | `double *Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input coordinates laid out x,y,z for node 1, then node 2, and so on; 3*n entries in model length units. (curated from implementation at the stated source location) |
| `v1` | `double *v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction, three contiguous components per element (3*e doubles). (curated from implementation at the stated source location) |
| `v2` | `double *v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second direction, three contiguous components per element (3*e doubles). (curated from implementation at the stated source location) |
| `opt` | `int *opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input crack-zone/length rule stored as opt_zone; 0 selects finite tier-limited propagation in the shown growth code. (curated from implementation at the stated source location) |
| `min` | `int *min` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input lower bound g_Min on the discrete growth-tier limit; INSERTCRACK clamps its g argument to at least this value. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-insertcrack_-132"></a>
## `insertcrack_`

Source: `source/crack_library/source/CPreCrack.cpp:132` through line 154. Scope: `external`. Kind: C++ function/method.

```cpp
void insertcrack_(int *np, int *n, int *e, int *g, double u[3], int *f)
#endif
```

**Purpose (curated from implementation):** Initialize a cohesive crack at the selected element and insertion point, enforce the entity minimum growth-tier limit, then extend/partition the crack geometry. Sets dmin=0.2 and refreshes orientation vectors. If InitCohesive rejects insertion, f is left unchanged; initialize it before calling.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `np` | `int *np` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input discrete crack-gap/neighborhood tier parameter stored as nGap; this is not a physical length in model units. (curated from implementation at the stated source location) |
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `g` | `int *g` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input discrete growth-tier limit g_Rate, clamped to at least the entity g_Min. (curated from implementation at the stated source location) |
| `u` | `double u[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component insertion point in the same coordinate system and length units as Nod. (curated from implementation at the stated source location) |
| `f` | `int *f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output AddCohesive result only when initialization succeeds: positive cohesive-list element count on success, -1 on failed addition. Otherwise unchanged by this wrapper. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-deleteentity_-164"></a>
## `deleteentity_`

Source: `source/crack_library/source/CPreCrack.cpp:164` through line 176. Scope: `external`. Kind: C++ function/method.

```cpp
void deleteentity_()
#endif
```

**Purpose (curated from implementation):** Delete all crack entities, their owned geometry/cohesive data, and clear this library's global Entity_list. Invalidates entity/node/element references from prior initialization; takes no selector.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-setoption_-186"></a>
## `setoption_`

Source: `source/crack_library/source/CPreCrack.cpp:186` through line 198. Scope: `external`. Kind: C++ function/method.

```cpp
void setoption_(int *n, int *ori, double *ang, double norm[3])
#endif
```

**Purpose (curated from implementation):** Set orientation mode, rotation angle and fixed normal for one existing crack entity. It stores these values for subsequent insertion/growth; it does not itself insert a crack.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `ori` | `int *ori` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rule: 0 derives the crack plane from material/fiber directions with angular rotation, 1 uses a fixed supplied normal, 2 uses evolving element normals. (curated from implementation at the stated source location) |
| `ang` | `double *ang` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rotation angle in radians, consumed by adjustAngle; distinct from degree-valued input-deck angles that the Fortran caller may convert. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input Three-component crack-normal vector in the mesh/global Cartesian frame; dimensionless direction components. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getnodalvalue_-208"></a>
## `getnodalvalue_`

Source: `source/crack_library/source/CPreCrack.cpp:208` through line 222. Scope: `external`. Kind: C++ function/method.

```cpp
void getnodalvalue_(int *n, int *e, double *dt, int *z)
#endif
```

**Purpose (curated from implementation):** Return the node's signed crack-distance value and current zone code. Zone 1 forces negative absolute distance, zone 2 forces positive absolute distance; other zones preserve the stored sign.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `dt` | `double *dt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output signed distance/level-set value from CNoc::dt, in model length units where it represents distance. The wrapper enforces sign by zone for codes 1 and 2. (curated from implementation at the stated source location) |
| `z` | `int *z` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output nodal zone code stored by crack partitioning; 1 and 2 denote opposite crack sides and 0 is neutral/unsigned. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getelevalue_-232"></a>
## `getelevalue_`

Source: `source/crack_library/source/CPreCrack.cpp:232` through line 244. Scope: `external`. Kind: C++ function/method.

```cpp
void getelevalue_(int *n, int *e, double *norm, int *twin)
#endif
```

**Purpose (curated from implementation):** Return the selected element's stored crack-normal vector and zone/twin indicator without changing state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `norm` | `double *norm` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output Three-component crack-normal vector in the mesh/global Cartesian frame; dimensionless direction components. (curated from implementation at the stated source location) |
| `twin` | `int *twin` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output element zone value. Despite its name it is not the number of enriched twins. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-removecrack_-254"></a>
## `removecrack_`

Source: `source/crack_library/source/CPreCrack.cpp:254` through line 264. Scope: `external`. Kind: C++ function/method.

```cpp
void removecrack_(int *n, double *val, int *f)
#endif
```

**Purpose (curated from implementation):** Remove idle cohesive crack groups whose constituent element damage does not exceed the supplied threshold, rebuild crack/zone geometry, and return whether removal occurred. This is a state-changing topology operation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `val` | `double *val` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input damage threshold stored as dmax; a crack is removable when no constituent element has damage greater than this value. (curated from implementation at the stated source location) |
| `f` | `int *f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output 1 when at least one crack group was removed; -1 when none was removable. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-writecrack_-279"></a>
## `writecrack_`

Source: `source/crack_library/source/CPreCrack.cpp:279` through line 363. Scope: `external`. Kind: C++ function/method.

```cpp
void writecrack_(char *str, unsigned int str_len)
#endif
```

**Purpose (curated from implementation):** Write all entities' crack restart geometry to a textual file: entity/node/element/crack counts, nodal zones and distances, element zone/damage-zone/tier/normals, and cohesive element/tier lists. Does not serialize the original mesh or all material damage state. Returns without writing when no entities exist; no explicit I/O status is returned.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `char *str` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename character pointer. The implementation constructs std::string(str) before truncating, so this C++ path expects a NUL-terminated accessible string; trim trailing Fortran padding deliberately. (curated from implementation at the stated source location) |
| `str_len` | `unsigned int str_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename substring length passed by value as unsigned int; ordinary Fortran calls rely on a compiler-specific trailing character-length ABI, not a portable BIND(C) declaration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-readcrack_-373"></a>
## `readcrack_`

Source: `source/crack_library/source/CPreCrack.cpp:373` through line 488. Scope: `external`. Kind: C++ function/method.

```cpp
void readcrack_(char *str, int *flg, unsigned int str_len)
#endif
```

**Purpose (curated from implementation):** Load crack geometry into already initialized entities of matching node/element counts. Deletes existing cohesive lists before attempting file open/validation, restores nodal signed zones/distances and cohesive topology, then marks active crack elements. Formatted extraction is used even though the stream is opened with ios::binary; this is the textual WRITECRACK format, not a portable binary schema.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `char *str` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename character pointer. The implementation constructs std::string(str) before truncating, so this C++ path expects a NUL-terminated accessible string; trim trailing Fortran padding deliberately. (curated from implementation at the stated source location) |
| `flg` | `int *flg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output status: 1 initially/success path, -1 if no initialized entities, -2 if file open fails, -3 if entity count mismatches, -4 if a node/element count mismatches. Midstream malformed/truncated records are not comprehensively checked. Existing cohesive lists may already have been cleared when an error is returned. (curated from implementation at the stated source location) |
| `str_len` | `unsigned int str_len` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input filename substring length passed by value as unsigned int; ordinary Fortran calls rely on a compiler-specific trailing character-length ABI, not a portable BIND(C) declaration. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-putelevalue_-498"></a>
## `putelevalue_`

Source: `source/crack_library/source/CPreCrack.cpp:498` through line 524. Scope: `external`. Kind: C++ function/method.

```cpp
void putelevalue_(int *n, int *e, double *norm, double *damage)
#endif
```

**Purpose (curated from implementation):** Update one element's damage scalar and, unless its tier is zero or damage-zone code is one, its evolving crack normal. A damage update still occurs when the normal-update guard returns early.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `norm` | `double *norm` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input Three-component crack-normal vector in the mesh/global Cartesian frame; dimensionless direction components. Ignored for normal replacement when tier==0 or dzone==1. (curated from implementation at the stated source location) |
| `damage` | `double *damage` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element damage scalar copied to the crack library's element damage field; consumed by subsequent propagation/removal logic. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-growcracks_-534"></a>
## `growcracks_`

Source: `source/crack_library/source/CPreCrack.cpp:534` through line 541. Scope: `external`. Kind: C++ function/method.

```cpp
void growcracks_(int *n, int *f)
#endif
```

**Purpose (curated from implementation):** Propagate existing cohesive cracks in one entity through GrowCohesiveII, updating crack zones, distances, normals and damage neighborhoods. Its internal algorithm grows multiple cracks without merging; no new seed point is provided here.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `f` | `int *f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output -1 if no cohesive crack groups exist, otherwise the largest per-crack growth return from this update (zero when no growth). It is not a sum over all cracks. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-putnodaldamage_-550"></a>
## `putnodaldamage_`

Source: `source/crack_library/source/CPreCrack.cpp:550` through line 558. Scope: `external`. Kind: C++ function/method.

```cpp
void putnodaldamage_(int *n, int *e, double *dmg)
#endif
```

**Purpose (curated from implementation):** Store one nodal damage scalar for subsequent crack propagation/damage updates; this wrapper does not itself advance a crack.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `dmg` | `double *dmg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal damage value copied directly into CNoc::dmg; no range clamp is performed by this wrapper. (curated from implementation at the stated source location) |

Return type: `void`.
