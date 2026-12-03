# `source/crack_library_reduced_spacing/source/CPreCrack.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `5a5860ad46fb74b98f90b5e1903752d523a4b6671f1cc79002deea54645a9524`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 30 | `void INIT_S(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *h_opt)` |
| 74 | `void INIT_ELE_S(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *h_opt)` |
| 127 | `void INIT_TS(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* h_opt)` |
| 175 | `void INIT_ELE_TS(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* h_opt)` |
| 232 | `void INSERTCRACK_S(int *ngap, int *ent, int *ele, double norm[],int *min_Length, double u[],double *ang, int *oriCrack, int *isCrack, int *opt_merge)` |
| 284 | `void GETNODALZT_S(int *n, int *e,int *zt)` |
| 298 | `void GETNODALVALUE_S(int *n, int *e, int *zt, double *hi, double *dt, double norm[], int *z, int *failure_mode)` |
| 331 | `void GETELEZT_S(int *n, int *e, int *zt)` |
| 355 | `void GETELEVALUE_S(int *n, int *e,int *zt, double norm[], int *failure_mode)` |
| 390 | `void PUTELEVALUE_S(int *n, int *e, int *failure_mode, double norm[], double *damage)` |
| 426 | `void GROWCRACKS_S(int *ngap, int *n, double norm[],double *ang,int *oriCrack,int *f, int *failure_mode)` |
| 458 | `void PUTNODALDAMAGE_S(int *n, int *e, int *zt,double *dmg)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init_s_](#routine-init_s_-32) | `external` | 32 |
| [init_ele_s_](#routine-init_ele_s_-76) | `external` | 76 |
| [init_ts_](#routine-init_ts_-129) | `external` | 129 |
| [init_ele_ts_](#routine-init_ele_ts_-177) | `external` | 177 |
| [insertcrack_s_](#routine-insertcrack_s_-234) | `external` | 234 |
| [deleteentity_s_](#routine-deleteentity_s_-269) | `external` | 269 |
| [getnodalzt_s_](#routine-getnodalzt_s_-286) | `external` | 286 |
| [getnodalvalue_s_](#routine-getnodalvalue_s_-300) | `external` | 300 |
| [getelezt_s_](#routine-getelezt_s_-333) | `external` | 333 |
| [getelevalue_s_](#routine-getelevalue_s_-357) | `external` | 357 |
| [putelevalue_s_](#routine-putelevalue_s_-392) | `external` | 392 |
| [growcracks_s_](#routine-growcracks_s_-428) | `external` | 428 |
| [putnodaldamage_s_](#routine-putnodaldamage_s_-460) | `external` | 460 |

<a id="routine-init_s_-32"></a>
## `init_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:32` through line 71. Scope: `external`. Kind: C++ function/method.

```cpp
void init_s_(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *h_opt)
#endif)
```

**Purpose (curated from implementation):** Append a reduced-spacing C3D8 crack entity, store coordinates/connectivity and nodal material directions, set the shared step-conversion option, and build neighbors. C3D8 and C3D10 entities share this reduced-spacing library's Entity_list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node count; Nod contains 3*n doubles. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element count. (curated from implementation at the stated source location) |
| `Hex` | `int *Hex` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input eight 1-based node positions per C3D8 element, 8*e integers. (curated from implementation at the stated source location) |
| `Nod` | `double *Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates, three contiguous doubles per node, in model length units. (curated from implementation at the stated source location) |
| `v1` | `double *v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction, three doubles per node (3*n entries). (curated from implementation at the stated source location) |
| `v2` | `double *v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second/surface direction, three doubles per node (3*n entries). (curated from implementation at the stated source location) |
| `h_opt` | `int *h_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input step-function conversion option stored on the shared CCrack object and used when converting nodal crack-distance fields into enrichment step values. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_ele_s_-76"></a>
## `init_ele_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:76` through line 120. Scope: `external`. Kind: C++ function/method.

```cpp
void init_ele_s_(int *n, int *e, int *Hex, double *Nod, double *v1, double *v2, int *h_opt)
#endif
```

**Purpose (curated from implementation):** Append a reduced-spacing C3D8 crack entity, store coordinates/connectivity and element-based material directions, set the shared step-conversion option, and build neighbors. C3D8 and C3D10 entities share this reduced-spacing library's Entity_list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node count; Nod contains 3*n doubles. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element count. (curated from implementation at the stated source location) |
| `Hex` | `int *Hex` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input eight 1-based node positions per C3D8 element, 8*e integers. (curated from implementation at the stated source location) |
| `Nod` | `double *Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates, three contiguous doubles per node, in model length units. (curated from implementation at the stated source location) |
| `v1` | `double *v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction, three doubles per element (3*e entries). (curated from implementation at the stated source location) |
| `v2` | `double *v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second/surface direction, three doubles per element (3*e entries). (curated from implementation at the stated source location) |
| `h_opt` | `int *h_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input step-function conversion option stored on the shared CCrack object and used when converting nodal crack-distance fields into enrichment step values. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_ts_-129"></a>
## `init_ts_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:129` through line 172. Scope: `external`. Kind: C++ function/method.

```cpp
void init_ts_(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* h_opt)
#endif)
```

**Purpose (curated from implementation):** Append a reduced-spacing C3D10 crack entity, store coordinates/connectivity and nodal material directions, set the shared step-conversion option, and build neighbors. C3D8 and C3D10 entities share this reduced-spacing library's Entity_list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node count; Nod contains 3*n doubles. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element count. (curated from implementation at the stated source location) |
| `Tet` | `int* Tet` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input four 1-based corner positions and six midside positions per C3D10 element, 10*e integers. (curated from implementation at the stated source location) |
| `Nod` | `double* Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates, three contiguous doubles per node, in model length units. (curated from implementation at the stated source location) |
| `v1` | `double* v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction, three doubles per node (3*n entries). (curated from implementation at the stated source location) |
| `v2` | `double* v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second/surface direction, three doubles per node (3*n entries). (curated from implementation at the stated source location) |
| `h_opt` | `int* h_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input step-function conversion option stored on the shared CCrack object and used when converting nodal crack-distance fields into enrichment step values. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-init_ele_ts_-177"></a>
## `init_ele_ts_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:177` through line 226. Scope: `external`. Kind: C++ function/method.

```cpp
void init_ele_ts_(int* n, int* e, int* Tet, double* Nod, double* v1, double* v2, int* h_opt)
#endif
```

**Purpose (curated from implementation):** Append a reduced-spacing C3D10 crack entity, store coordinates/connectivity and element-based material directions, set the shared step-conversion option, and build neighbors. C3D8 and C3D10 entities share this reduced-spacing library's Entity_list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int* n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node count; Nod contains 3*n doubles. (curated from implementation at the stated source location) |
| `e` | `int* e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element count. (curated from implementation at the stated source location) |
| `Tet` | `int* Tet` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input four 1-based corner positions and six midside positions per C3D10 element, 10*e integers. (curated from implementation at the stated source location) |
| `Nod` | `double* Nod` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates, three contiguous doubles per node, in model length units. (curated from implementation at the stated source location) |
| `v1` | `double* v1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first/material direction, three doubles per element (3*e entries). (curated from implementation at the stated source location) |
| `v2` | `double* v2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second/surface direction, three doubles per element (3*e entries). (curated from implementation at the stated source location) |
| `h_opt` | `int* h_opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input step-function conversion option stored on the shared CCrack object and used when converting nodal crack-distance fields into enrichment step values. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-insertcrack_s_-234"></a>
## `insertcrack_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:234` through line 264. Scope: `external`. Kind: C++ function/method.

```cpp
void insertcrack_s_(int *ngap, int *ent, int *ele, double norm[], int* min_Length, double u[],double *ang,int *oriCrack, int *isCrack, int * opt_merge)
#endif
```

**Purpose (curated from implementation):** Seed a reduced-spacing crack for a C3D8/C3D10 entity, set spacing/orientation/minimum-length/merging rules, normalize the caller's normal in place, and run InsertCrack. Initializes isCrack=-1 before entity validation and returns 1 only after successful insertion; this interface differs from legacy INSERTCRACK.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ngap` | `int *ngap` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input discrete gap-control count; absolute value sets both entity hGap and CCrack nGap. nGap 0/1 permits branching behavior; 2 uses same-zone/neighbor exclusion; larger counts use gap checks in InsertCrack. (curated from implementation at the stated source location) |
| `ent` | `int *ent` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `ele` | `int *ele` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output three-component crack normal; normalized in place, then stored as the fixed normal for mode 1. Supply a nonzero vector. (curated from implementation at the stated source location) |
| `min_Length` | `int* min_Length` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input integer minimum crack length measured by the crack-element list count, not physical length units. (curated from implementation at the stated source location) |
| `u` | `double u[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component seed point in mesh/global coordinates and model length units. (curated from implementation at the stated source location) |
| `ang` | `double *ang` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rotation angle in radians, consumed by adjustAngle; distinct from degree-valued input-deck angles that the Fortran caller may convert. (curated from implementation at the stated source location) |
| `oriCrack` | `int *oriCrack` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rule: 0 derives the crack plane from material/fiber directions with angular rotation, 1 uses a fixed supplied normal, 2 uses evolving element normals. (curated from implementation at the stated source location) |
| `isCrack` | `int *isCrack` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output 1 on successful insertion, -1 on rejected insertion or invalid entity index. (curated from implementation at the stated source location) |
| `opt_merge` | `int * opt_merge` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input merging control: zero forbids same-type crack merging in the shown growth checks; nonzero permits that path. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-deleteentity_s_-269"></a>
## `deleteentity_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:269` through line 281. Scope: `external`. Kind: C++ function/method.

```cpp
void deleteentity_s_()
#endif
```

**Purpose (curated from implementation):** Delete and clear all reduced-spacing crack entities, including either supported element topology. Existing entity/node/element/zone indices become invalid.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-getnodalzt_s_-286"></a>
## `getnodalzt_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:286` through line 294. Scope: `external`. Kind: C++ function/method.

```cpp
void getnodalzt_s_(int *n, int *e,int *zt)
#endif
```

**Purpose (curated from implementation):** Return the number of per-crack distance/step records stored at one node. Use this count before GETNODALVALUE_S/PUTNODALDAMAGE_S; zt is a list count here, not a crack ID.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `zt` | `int *zt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output integer count of the node's dt_list entries; query records using 1-based positions 1..zt. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getnodalvalue_s_-300"></a>
## `getnodalvalue_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:300` through line 328. Scope: `external`. Kind: C++ function/method.

```cpp
void getnodalvalue_s_(int *n, int *e,int *zt, double *hi, double *dt, double norm[], int *z, int* failure_mode)
#endif
```

**Purpose (curated from implementation):** Read one node's per-crack distance/step/normal/failure record. Returns a signed distance, enrichment step and a combined crack/side code; does not change the state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `zt` | `int *zt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based position in this node's dt_list, obtained from GETNODALZT_S; not a global crack ID. (curated from implementation at the stated source location) |
| `hi` | `double *hi` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output step/enrichment value stored for this node/crack record, typically within 0..1 after step conversion. (curated from implementation at the stated source location) |
| `dt` | `double *dt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output tsign * stored dt for this node/crack record; signed geometric crack-distance field. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output three-component normal from the selected node/crack record. (curated from implementation at the stated source location) |
| `z` | `int *z` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output combined code (record crack_id+1)*10+2 if hi&lt;0.5, otherwise (crack_id+1)*10+1. It differs from the legacy bare 0/1/2 zone code. (curated from implementation at the stated source location) |
| `failure_mode` | `int* failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output failure-mode identifier associated with this node/crack record. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getelezt_s_-333"></a>
## `getelezt_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:333` through line 352. Scope: `external`. Kind: C++ function/method.

```cpp
void getelezt_s_(int *n, int *e, int *zt) 
#endif
```

**Purpose (curated from implementation):** Return the count of per-crack normal/failure records attached to a C3D8/C3D10 element, selecting the corresponding topology list from entity type.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `zt` | `int *zt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output integer count of this element's cv_list entries; valid GETELEVALUE_S record positions are 1..zt. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-getelevalue_s_-357"></a>
## `getelevalue_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:357` through line 387. Scope: `external`. Kind: C++ function/method.

```cpp
void getelevalue_s_(int *n, int *e,int *zt, double norm[], int *failure_mode)
#endif
```

**Purpose (curated from implementation):** Return one C3D8/C3D10 element's normal and failure-mode record from its per-crack cv_list. The zt argument selects a local list position; there is no legacy twin output in this variant.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `zt` | `int *zt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based index of this element's cv_list record; bounded by GETELEZT_S. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output three-component crack normal from that record. (curated from implementation at the stated source location) |
| `failure_mode` | `int *failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output failure-mode identifier stored with that crack-normal record. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-putelevalue_s_-392"></a>
## `putelevalue_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:392` through line 423. Scope: `external`. Kind: C++ function/method.

```cpp
void putelevalue_s_(int *n, int *e, int *failure_mode, double norm[], double *damage)
#endif
```

**Purpose (curated from implementation):** Update the selected element's failure measure, failure-mode identifier and candidate crack normal in the reduced-spacing library. It writes the element's scalar failure field, not the legacy element damage field or a selected cv_list entry.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based element position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary element label. (curated from implementation at the stated source location) |
| `failure_mode` | `int *failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input failure-mode identifier selecting the fracture family used by subsequent update/growth. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component candidate element crack normal, copied without normalization here. (curated from implementation at the stated source location) |
| `damage` | `double *damage` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input scalar copied to element.failure; physical scaling follows the Fortran failure-evaluation caller and is not established solely by the argument name. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-growcracks_s_-428"></a>
## `growcracks_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:428` through line 455. Scope: `external`. Kind: C++ function/method.

```cpp
void growcracks_s_(int *ngap, int *n, double norm[],double *ang,int *oriCrack,int *f, int *failure_mode)
#endif
```

**Purpose (curated from implementation):** Advance existing reduced-spacing cracks of the requested failure mode. Sets bifurcation mode, updates shared orientation/gap controls, normalizes the caller's normal, propagates matching damage, grows matching crack records and recomputes nodal step fields. Invalid entity indices return without assigning f.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ngap` | `int *ngap` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input gap/neighborhood count assigned directly (unlike INSERTCRACK_S, no abs conversion here); zero is explicitly associated with the 301 path in the wrapper comment. (curated from implementation at the stated source location) |
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output three-component normal normalized in place and stored for the current orientation rule. (curated from implementation at the stated source location) |
| `ang` | `double *ang` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rotation angle in radians, consumed by adjustAngle; distinct from degree-valued input-deck angles that the Fortran caller may convert. (curated from implementation at the stated source location) |
| `oriCrack` | `int *oriCrack` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input orientation rule: 0 derives the crack plane from material/fiber directions with angular rotation, 1 uses a fixed supplied normal, 2 uses evolving element normals. (curated from implementation at the stated source location) |
| `f` | `int *f` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output largest per-crack growth increment for matching failure mode, zero if none grows. Unchanged on invalid entity index. (curated from implementation at the stated source location) |
| `failure_mode` | `int *failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input fracture/failure-mode selector; only matching crack records receive updateDamage and GrowCrack processing. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-putnodaldamage_s_-460"></a>
## `putnodaldamage_s_`

Source: `source/crack_library_reduced_spacing/source/CPreCrack.cpp:460` through line 469. Scope: `external`. Kind: C++ function/method.

```cpp
void putnodaldamage_s_(int *n, int *e, int *zt,double *dmg)
#endif
```

**Purpose (curated from implementation):** Set damage for one per-crack nodal record. It indexes a selected dt_list entry rather than the legacy node-wide damage field.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int *n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based entity index in this crack library's global Entity_list, established by the corresponding INIT call; converted to zero-based internally. It is not automatically the same as a BSAM cluster number when only a subset has crack entities. (curated from implementation at the stated source location) |
| `e` | `int *e` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based node position within this entity; converted to zero-based. This indexes the initialization order, not an arbitrary mesh label. (curated from implementation at the stated source location) |
| `zt` | `int *zt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 1-based position in the node's dt_list; use GETNODALZT_S to establish available entries. (curated from implementation at the stated source location) |
| `dmg` | `double *dmg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input scalar copied into the selected node/crack record's damage field; no wrapper range validation. (curated from implementation at the stated source location) |

Return type: `void`.
