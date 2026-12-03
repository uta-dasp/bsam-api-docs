# `source/crack_library_reduced_spacing/source/Crack.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `0f779ff6c675bb73b0376ae4d9839986efa0823982c9503f4d15ac3c946d3c01`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CCrack::CCrack](#routine-ccrack-ccrack-8) | `crack_library_reduced_spacing` | 8 |
| [CCrack::~CCrack](#routine-ccrack-ccrack-28) | `crack_library_reduced_spacing` | 28 |
| [CCrack::InsertCrack](#routine-ccrack-insertcrack-31) | `crack_library_reduced_spacing` | 31 |
| [CCrack::InitCohesive](#routine-ccrack-initcohesive-68) | `crack_library_reduced_spacing` | 68 |
| [CCrack::InitCohesiveH](#routine-ccrack-initcohesiveh-79) | `crack_library_reduced_spacing` | 79 |
| [CCrack::InitCohesiveT](#routine-ccrack-initcohesivet-138) | `crack_library_reduced_spacing` | 138 |
| [CCrack::AddCohesive](#routine-ccrack-addcohesive-197) | `crack_library_reduced_spacing` | 197 |
| [CCrack::AddDamageElement](#routine-ccrack-adddamageelement-254) | `crack_library_reduced_spacing` | 254 |
| [CCrack::crossProduct](#routine-ccrack-crossproduct-337) | `crack_library_reduced_spacing` | 337 |
| [CCrack::normalize](#routine-ccrack-normalize-344) | `crack_library_reduced_spacing` | 344 |
| [CCrack::signDT](#routine-ccrack-signdt-356) | `crack_library_reduced_spacing` | 356 |
| [CCrack::GrowCrack](#routine-ccrack-growcrack-411) | `crack_library_reduced_spacing` | 411 |
| [CCrack::getNormal](#routine-ccrack-getnormal-435) | `crack_library_reduced_spacing` | 435 |
| [CCrack::adjustAngle](#routine-ccrack-adjustangle-549) | `crack_library_reduced_spacing` | 549 |
| [CCrack::IsExisted](#routine-ccrack-isexisted-566) | `crack_library_reduced_spacing` | 566 |
| [CCrack::AddCohesiveElement](#routine-ccrack-addcohesiveelement-577) | `crack_library_reduced_spacing` | 577 |
| [CCrack::AddCohesiveElementT](#routine-ccrack-addcohesiveelementt-698) | `crack_library_reduced_spacing` | 698 |
| [CCrack::IsCohesive](#routine-ccrack-iscohesive-820) | `crack_library_reduced_spacing` | 820 |
| [CCrack::IsCohesiveT](#routine-ccrack-iscohesivet-854) | `crack_library_reduced_spacing` | 854 |
| [CCrack::IsShared](#routine-ccrack-isshared-888) | `crack_library_reduced_spacing` | 888 |
| [CCrack::IsSharedT](#routine-ccrack-issharedt-903) | `crack_library_reduced_spacing` | 903 |
| [CCrack::SetCohesive](#routine-ccrack-setcohesive-918) | `crack_library_reduced_spacing` | 918 |
| [CCrack::SetCohesiveT](#routine-ccrack-setcohesivet-1003) | `crack_library_reduced_spacing` | 1003 |
| [CCrack::flipNorm](#routine-ccrack-flipnorm-1088) | `crack_library_reduced_spacing` | 1088 |
| [CCrack::IsNewDt](#routine-ccrack-isnewdt-1113) | `crack_library_reduced_spacing` | 1113 |
| [CCrack::getDtSet](#routine-ccrack-getdtset-1133) | `crack_library_reduced_spacing` | 1133 |
| [CCrack::getCVSet](#routine-ccrack-getcvset-1148) | `crack_library_reduced_spacing` | 1148 |
| [CCrack::getCVSetT](#routine-ccrack-getcvsett-1162) | `crack_library_reduced_spacing` | 1162 |
| [CCrack::mySetCV](#routine-ccrack-mysetcv-1176) | `crack_library_reduced_spacing` | 1176 |
| [CCrack::getId](#routine-ccrack-getid-1245) | `crack_library_reduced_spacing` | 1245 |
| [CCrack::SetTrueDt](#routine-ccrack-settruedt-1258) | `crack_library_reduced_spacing` | 1258 |
| [CCrack::SetTrueDt](#routine-ccrack-settruedt-1291) | `crack_library_reduced_spacing` | 1291 |
| [CCrack::SetTrueDtT](#routine-ccrack-settruedtt-1362) | `crack_library_reduced_spacing` | 1362 |
| [CCrack::growCohesive](#routine-ccrack-growcohesive-1433) | `crack_library_reduced_spacing` | 1433 |
| [CCrack::coreCohesive](#routine-ccrack-corecohesive-1480) | `crack_library_reduced_spacing` | 1480 |
| [CCrack::ExtendSegment](#routine-ccrack-extendsegment-1497) | `crack_library_reduced_spacing` | 1497 |
| [CCrack::IsExtend](#routine-ccrack-isextend-1558) | `crack_library_reduced_spacing` | 1558 |
| [CCrack::IsExtendT](#routine-ccrack-isextendt-1588) | `crack_library_reduced_spacing` | 1588 |
| [CCrack::IsMerged](#routine-ccrack-ismerged-1619) | `crack_library_reduced_spacing` | 1619 |
| [CCrack::getZone](#routine-ccrack-getzone-1670) | `crack_library_reduced_spacing` | 1670 |
| [CCrack::checkNeighbor](#routine-ccrack-checkneighbor-1701) | `crack_library_reduced_spacing` | 1701 |
| [CCrack::overrideTip](#routine-ccrack-overridetip-1733) | `crack_library_reduced_spacing` | 1733 |
| [CCrack::overrideTip](#routine-ccrack-overridetip-1755) | `crack_library_reduced_spacing` | 1755 |
| [CCrack::updateDamage](#routine-ccrack-updatedamage-1795) | `crack_library_reduced_spacing` | 1795 |
| [CCrack::updateDamage](#routine-ccrack-updatedamage-1809) | `crack_library_reduced_spacing` | 1809 |
| [CCrack::myDistributeNormtoNode](#routine-ccrack-mydistributenormtonode-1869) | `crack_library_reduced_spacing` | 1869 |
| [CCrack::checkGap](#routine-ccrack-checkgap-1921) | `crack_library_reduced_spacing` | 1921 |
| [CCrack::removeShortCrack](#routine-ccrack-removeshortcrack-2036) | `crack_library_reduced_spacing` | 2036 |
| [CCrack::byFailure_mode](#routine-ccrack-byfailure_mode-2105) | `crack_library_reduced_spacing` | 2105 |

<a id="routine-ccrack-ccrack-8"></a>
## `CCrack::CCrack`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:8` through line 25. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
CCrack::CCrack(void)
```

**Purpose (curated from implementation):** Initialize crack algorithm defaults: fixed-normal mode 1, zero angle, normal (1,0,0), g_Rate=1, nodal orientation mode, one extra tier, dmin=0.5, no bifurcation, tip override enabled, nGap=2, continuous step conversion, minimum length one element and merging disabled. Entity/work pointers are not assigned by this constructor.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-ccrack-ccrack-28"></a>
## `CCrack::~CCrack`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:28` through line 30. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
CCrack::~CCrack(void)
```

**Purpose (curated from implementation):** Empty destructor body; entity and crack-list ownership is managed explicitly elsewhere.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-ccrack-insertcrack-31"></a>
## `CCrack::InsertCrack`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:31` through line 66. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::InsertCrack(int na,double u[])
```

**Purpose (curated from implementation):** Seed a new crack after spacing/branching checks, initialize its nodal signed-distance and element-normal records, expand the cohesive region, register its CDZone, recompute enrichment step values, and optionally neutralize tip zones. Returns true only when initialization/addition succeeds.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `u` | `double u[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component seed position in global/model Cartesian coordinates and model length units. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-initcohesive-68"></a>
## `CCrack::InitCohesive`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:68` through line 77. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::InitCohesive(int na, double u[], CDZone* v, int iC)
```

**Purpose (curated from implementation):** Dispatch seed initialization to InitCohesiveH for entity type 0 (C3D8) or InitCohesiveT for type 1 (C3D10 corner geometry); unsupported entity types return false.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `u` | `double u[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component seed position. (curated from implementation at the stated source location) |
| `v` | `CDZone* v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `iC` | `int iC` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based ID assigned to the prospective new crack and its nodal/element records. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-initcohesiveh-79"></a>
## `CCrack::InitCohesiveH`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:79` through line 136. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::InitCohesiveH(int na,double u[],CDZone *v, int iC)
```

**Purpose (curated from implementation):** Initialize a crack seed through the eight-node hexahedron: obtain the orientation normal, calculate plane-side signs/distances, allocate one node/crack record at every relevant node and one CEle normal record, and attach it to the element and supplied CDZone. Copies the element failure-mode ID to the new crack.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `u` | `double u[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input seed coordinates, three doubles in model length units. (curated from implementation at the stated source location) |
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `iC` | `int iC` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based new crack identifier stored on the allocated CNode and CEle entries. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-initcohesivet-138"></a>
## `CCrack::InitCohesiveT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:138` through line 195. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::InitCohesiveT(int na, double u[], CDZone* v, int iC)
```

**Purpose (curated from implementation):** Initialize a crack seed through the four corner nodes of a C3D10 tetrahedron: obtain the orientation normal, calculate plane-side signs/distances, allocate one node/crack record at every relevant node and one CEle normal record, and attach it to the element and supplied CDZone. Copies the element failure-mode ID to the new crack.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `u` | `double u[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input seed coordinates, three doubles in model length units. (curated from implementation at the stated source location) |
| `v` | `CDZone* v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `iC` | `int iC` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based new crack identifier stored on the allocated CNode and CEle entries. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-addcohesive-197"></a>
## `CCrack::AddCohesive`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:197` through line 252. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::AddCohesive(CDZone *v)
```

**Purpose (curated from implementation):** Expand a new seed through eligible cohesive elements, reject and remove a crack shorter than min_Length, reset accepted core tiers, add extension/damage-neighborhood tiers, fill normals and distances, and return whether the new crack was accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. Rejected short cracks are deleted by removeShortCrack, invalidating this pointer. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-adddamageelement-254"></a>
## `CCrack::AddDamageElement`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:254` through line 334. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::AddDamageElement(CDZone *v,int tier)
```

**Purpose (curated from implementation):** Add one layer of previously absent neighboring element records around entries at a selected tier for either supported topology. New entries receive tier+1, mark0, zero normal/failure and the crack's failure mode; returns true after processing.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `tier` | `int tier` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nonnegative discrete neighborhood tier from which neighbors are collected; not a physical length. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-crossproduct-337"></a>
## `CCrack::crossProduct`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:337` through line 342. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::crossProduct(double v1[],double v2[],double v3[])
```

**Purpose (curated from implementation):** Compute a three-dimensional Cartesian cross product v3=v1?v2. Does not normalize the output.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v1` | `double v1[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first three-component vector. (curated from implementation at the stated source location) |
| `v2` | `double v2[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second three-component vector. (curated from implementation at the stated source location) |
| `v3` | `double v3[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output three-component cross-product storage; should not alias input arrays because components are assigned sequentially. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-normalize-344"></a>
## `CCrack::normalize`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:344` through line 354. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::normalize(double v[])
```

**Purpose (curated from implementation):** Normalize a three-component vector in place using its Euclidean magnitude; a zero vector is left unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `double v[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output vector with at least three doubles. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-signdt-356"></a>
## `CCrack::signDT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:356` through line 409. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::signDT(double Xp[][3],double p[],double norm[],int sign[],double dt[])
```

**Purpose (curated from implementation):** Populate unsigned plane distances and side-sign codes for zero-sign nodes using Xp and the plane through p with normal norm. Eight hexahedral nodes or four tetrahedral corners are processed. Negative plane projection gives sign +1, positive projection gives -1; unresolved on-plane signs inherit a consistent neighboring sign.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node coordinates shaped [8][3] for C3D8 or [4][3] for tetrahedral corners. (curated from implementation at the stated source location) |
| `p` | `double p[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component point on the crack plane. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component plane normal; unit length is needed for dt to equal physical distance. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output side-code array; nonzero entries preserve their prior signs/distances. (curated from implementation at the stated source location) |
| `dt` | `double dt[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output unsigned distance magnitudes for processed nodes, in model length units when norm is unit. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-growcrack-411"></a>
## `CCrack::GrowCrack`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:411` through line 433. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::GrowCrack(int failure_mode)
```

**Purpose (curated from implementation):** Grow all existing CDZone records with the requested failure mode, return the largest per-crack growth count, then recompute nodal enrichment step values and apply optional tip overrides. A zero return means no matching crack added entries.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `failure_mode` | `int failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Failure/crack-family ID used to select which existing crack records advance. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-getnormal-435"></a>
## `CCrack::getNormal`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:435` through line 547. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::getNormal(int na,double norm[])
```

**Purpose (curated from implementation):** Determine one element's crack normal from the configured orientation mode: rotated material directions (0), fixed normCrack (1), or element candidate normal (2). Handles nodal versus element material directions and either supported topology.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `norm` | `double norm[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output three-component global/model Cartesian normal; modes0/1 normalize it, mode2 copies the element candidate. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-adjustangle-549"></a>
## `CCrack::adjustAngle`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:549` through line 564. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::adjustAngle(double a,double nz[],double nx[])
```

**Purpose (curated from implementation):** Rotate direction nx by angle a in the plane perpendicular to nz, rebuilding and normalizing the orthogonal basis before rotation. Used by fiber-oriented crack-normal construction.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input rotation angle in radians. (curated from implementation at the stated source location) |
| `nz` | `double nz[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component axis/material vector. (curated from implementation at the stated source location) |
| `nx` | `double nx[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output three-component transverse direction; overwritten by the normalized rotated direction. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-isexisted-566"></a>
## `CCrack::IsExisted`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:566` through line 575. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsExisted(CDZone *v,int n)
```

**Purpose (curated from implementation):** Return true if an element index is already present in the supplied crack's ele_list; false otherwise.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. searched among v-&gt;ele_list entries. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-addcohesiveelement-577"></a>
## `CCrack::AddCohesiveElement`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:577` through line 696. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::AddCohesiveElement(CDZone *v, int opt)
```

**Purpose (curated from implementation):** Expand a crack across eligible neighboring C3D8 elements, respecting failure/damage thresholds, normal continuity, gap and merge rules, and tier limits. New CEle entries are shared between the crack ele_list and the element cv_list. opt selects insertion, propagation or the extra-tier envelope.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `opt` | `int opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Operation code: 0 insert core; 1 propagate core; 2 extend extra tiers after insertion; 3 extend extra tiers after propagation. Core operations require sufficient failure measure; extra-tier operations use nTier. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-addcohesiveelementt-698"></a>
## `CCrack::AddCohesiveElementT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:698` through line 818. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::AddCohesiveElementT(CDZone* v, int opt)
```

**Purpose (curated from implementation):** Expand a crack across eligible neighboring C3D10 corner geometry elements, respecting failure/damage thresholds, normal continuity, gap and merge rules, and tier limits. New CEle entries are shared between the crack ele_list and the element cv_list. opt selects insertion, propagation or the extra-tier envelope.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone* v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `opt` | `int opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Operation code: 0 insert core; 1 propagate core; 2 extend extra tiers after insertion; 3 extend extra tiers after propagation. Core operations require sufficient failure measure; extra-tier operations use nTier. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-iscohesive-820"></a>
## `CCrack::IsCohesive`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:820` through line 852. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsCohesive(int ic,int na, int nb)
```

**Purpose (curated from implementation):** Return whether candidate C3D8 element nb has an edge with opposite nodal crack signs that is also contained in source element na. This tests geometric continuation of the selected crack, not constitutive traction law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based source element position containing the current crack segment. (curated from implementation at the stated source location) |
| `nb` | `int nb` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based neighboring candidate element position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-iscohesivet-854"></a>
## `CCrack::IsCohesiveT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:854` through line 886. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsCohesiveT(int ic, int na, int nb)
```

**Purpose (curated from implementation):** Return whether candidate tetrahedral corner element nb has an edge with opposite nodal crack signs that is also contained in source element na. This tests geometric continuation of the selected crack, not constitutive traction law.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based source element position containing the current crack segment. (curated from implementation at the stated source location) |
| `nb` | `int nb` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based neighboring candidate element position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-isshared-888"></a>
## `CCrack::IsShared`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:888` through line 901. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsShared(CC3D8 *a, int na, int nb)
```

**Purpose (curated from implementation):** Return true when both supplied node indices occur in the eight-node C3D8 element connectivity; used to identify a shared crack-cut edge.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D8 *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element record containing the connectivity to search. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | First zero-based node position. (curated from implementation at the stated source location) |
| `nb` | `int nb` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Second zero-based node position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-issharedt-903"></a>
## `CCrack::IsSharedT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:903` through line 916. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsSharedT(CC3D10* a, int na, int nb)
```

**Purpose (curated from implementation):** Return true when both supplied node indices occur in the four-corner tetrahedral element connectivity; used to identify a shared crack-cut edge.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D10* a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input element record containing the connectivity to search. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | First zero-based node position. (curated from implementation at the stated source location) |
| `nb` | `int nb` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Second zero-based node position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-setcohesive-918"></a>
## `CCrack::SetCohesive`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:918` through line 1001. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::SetCohesive(CEle *c, int failure_mode)
```

**Purpose (curated from implementation):** Mark a C3D8 crack-element record active, find a plane point on an already signed edge, and create missing per-crack nodal sign/distance records with zero damage and uninitialized-step sentinel -1. Assumes a suitable cut edge and valid prior distance records exist.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `c` | `CEle *c` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Mutable CEle record supplying element index, crack ID and normal; mark is set to1. (curated from implementation at the stated source location) |
| `failure_mode` | `int failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Failure-mode ID attached to newly created nodal crack records. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-setcohesivet-1003"></a>
## `CCrack::SetCohesiveT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1003` through line 1086. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::SetCohesiveT(CEle* c, int failure_mode)
```

**Purpose (curated from implementation):** Mark a tetrahedral corner crack-element record active, find a plane point on an already signed edge, and create missing per-crack nodal sign/distance records with zero damage and uninitialized-step sentinel -1. Assumes a suitable cut edge and valid prior distance records exist.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `c` | `CEle* c` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Mutable CEle record supplying element index, crack ID and normal; mark is set to1. (curated from implementation at the stated source location) |
| `failure_mode` | `int failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Failure-mode ID attached to newly created nodal crack records. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-flipnorm-1088"></a>
## `CCrack::flipNorm`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1088` through line 1111. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::flipNorm(double pn[], double n[])
```

**Purpose (curated from implementation):** Align a candidate normal with a parent normal: flip its sign when their dot product is negative, then replace it by the parent when the aligned dot product is below 0.7071 (approximately a 45-degree turning limit for unit normals).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pn` | `double pn[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three-component parent/reference unit normal. (curated from implementation at the stated source location) |
| `n` | `double n[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input/output three-component candidate normal, flipped or replaced in place. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-isnewdt-1113"></a>
## `CCrack::IsNewDt`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1113` through line 1131. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsNewDt(int na,int ic)
```

**Purpose (curated from implementation):** Return true if a node has no distance record for this crack or the found record is still unsigned (tsign 0); false when a signed record already exists.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based node position in myEntity-&gt;Noc_list. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-getdtset-1133"></a>
## `CCrack::getDtSet`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1133` through line 1146. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::getDtSet(CNoc *a, int ic)
```

**Purpose (curated from implementation):** Find the first node dt_list entry with matching crack ID and return its zero-based local list position; return -1 when absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CNoc *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node record whose per-crack dt_list is searched. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-getcvset-1148"></a>
## `CCrack::getCVSet`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1148` through line 1160. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::getCVSet(CC3D8 *a, int ic)
```

**Purpose (curated from implementation):** Find the first C3D8 element cv_list entry with matching crack ID and return its zero-based local list position; return -1 when absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D8 *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input C3D8 element record with per-crack normal/failure entries. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-getcvsett-1162"></a>
## `CCrack::getCVSetT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1162` through line 1174. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::getCVSetT(CC3D10* a, int ic)
```

**Purpose (curated from implementation):** Find the first C3D10 element cv_list entry with matching crack ID and return its zero-based local list position; return -1 when absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D10* a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input C3D10 element record with per-crack normal/failure entries. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-mysetcv-1176"></a>
## `CCrack::mySetCV`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1176` through line 1243. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::mySetCV(CDZone *v)
```

**Purpose (curated from implementation):** Fill zero-valued normals on non-core crack-envelope entries by summing normals of neighboring entries in the same CDZone and normalizing the sum. Existing nonzero normals and tier 0 core normals are preserved.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-getid-1245"></a>
## `CCrack::getId`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1245` through line 1256. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::getId(CDZone *v, int ie)
```

**Purpose (curated from implementation):** Return the zero-based ele_list position corresponding to an entity element index in a CDZone, or -1 if it is absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `ie` | `int ie` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-settruedt-1258"></a>
## `CCrack::SetTrueDt`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1258` through line 1289. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::SetTrueDt(CDZone *v)
```

**Purpose (curated from implementation):** Populate missing nodal distance records in the crack envelope. The CDZone overload dispatches its non-core elements by topology and distributes normals to nodes; the C3D8 overload extends distances from the nearest known nodal distance using the element crack normal.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. Whole-zone overload processes only entries with nonzero tier. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-settruedt-1291"></a>
## `CCrack::SetTrueDt`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1291` through line 1360. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::SetTrueDt(CC3D8 *a, int ic, int failure_mode)
```

**Purpose (curated from implementation):** Populate missing nodal distance records in the crack envelope. The CDZone overload dispatches its non-core elements by topology and distributes normals to nodes; the C3D8 overload extends distances from the nearest known nodal distance using the element crack normal.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D8 *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | C3D8 element record used by the element overload. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |
| `failure_mode` | `int failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Failure-mode ID stored on any newly allocated nodal records. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-settruedtt-1362"></a>
## `CCrack::SetTrueDtT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1362` through line 1431. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::SetTrueDtT(CC3D10* a, int ic, int failure_mode)
```

**Purpose (curated from implementation):** Extend missing tetrahedral-corner distance records from the nearest known nodal distance using the selected crack normal; allocate missing node/crack records with zero damage and step sentinel -1.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D10* a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | C3D10 element record; this geometric routine uses its four corner nodes. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |
| `failure_mode` | `int failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Failure-mode ID attached to newly allocated nodal records. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-growcohesive-1433"></a>
## `CCrack::growCohesive`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1433` through line 1478. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::growCohesive(CDZone *v)
```

**Purpose (curated from implementation):** Advance one existing crack: keep its core, propagate by failure state, rebuild extension/damage tiers, update normals/distances, and return the difference between final and original ele_list sizes. This count includes the implementation's rebuilt envelope.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-corecohesive-1480"></a>
## `CCrack::coreCohesive`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1480` through line 1494. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::coreCohesive(CDZone *v)
```

**Purpose (curated from implementation):** Remove nonzero-tier entries from the supplied crack's ele_list so only the tier 0 core remains. This removes pointer entries without deleting shared CEle targets, which can remain referenced by element cv_list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-extendsegment-1497"></a>
## `CCrack::ExtendSegment`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1497` through line 1556. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::ExtendSegment(CDZone *v)
```

**Purpose (curated from implementation):** Iteratively extend partially signed crack-envelope elements until no further sign completion is possible; update normals, align evolving normals to parent entries, and create the required nodal distance records.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-isextend-1558"></a>
## `CCrack::IsExtend`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1558` through line 1586. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsExtend(CC3D8 *a, int ic)
```

**Purpose (curated from implementation):** Return true when the C3D8 element has some unsigned nodes and the known signs include both crack sides; false if all nodes are signed or all known signs lie on one side.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D8 *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input C3D8 element whose nodal per-crack sign records are examined. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-isextendt-1588"></a>
## `CCrack::IsExtendT`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1588` through line 1616. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsExtendT(CC3D10* a, int ic)
```

**Purpose (curated from implementation):** Return true when the tetrahedral corner element has some unsigned nodes and the known signs include both crack sides; false if all nodes are signed or all known signs lie on one side.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D10* a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input tetrahedral corner element whose nodal per-crack sign records are examined. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-ismerged-1619"></a>
## `CCrack::IsMerged`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1619` through line 1668. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::IsMerged(int na, int ic)
```

**Purpose (curated from implementation):** Return true when another crack has an active (mark 1) element record at the selected entity element. Dispatches between C3D8/C3D10 lists; does not modify crack topology itself.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. to exclude while searching other cracks. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-getzone-1670"></a>
## `CCrack::getZone`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1670` through line 1699. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CCrack::getZone(int na,int ic)
```

**Purpose (curated from implementation):** Return the first different crack ID attached to the selected element, or -1 if no other crack record exists. Despite its name this returns a crack ID, not a0/1 side-zone flag.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. excluded from the search. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-ccrack-checkneighbor-1701"></a>
## `CCrack::checkNeighbor`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1701` through line 1731. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::checkNeighbor(int na, int ic)
```

**Purpose (curated from implementation):** Return true if an immediate neighboring element has another crack zone under active gap control or is actively merged with another crack. Used as a local seed-exclusion check.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. excluded from the other-crack search. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-overridetip-1733"></a>
## `CCrack::overrideTip`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1733` through line 1753. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::overrideTip()
```

**Purpose (curated from implementation):** Neutralize crack-tip nodal zone flags. The no-argument overload scans all cracks for active tier 1 entries; the CDZone/element overload sets a node's selected crack record zone to 0 when it also touches an element outside that crack list.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-ccrack-overridetip-1755"></a>
## `CCrack::overrideTip`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1755` through line 1793. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::overrideTip(CDZone *v,int ie,int ic)
```

**Purpose (curated from implementation):** Neutralize crack-tip nodal zone flags. The no-argument overload scans all cracks for active tier 1 entries; the CDZone/element overload sets a node's selected crack record zone to 0 when it also touches an element outside that crack list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |
| `ie` | `int ie` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. at the candidate tip. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-updatedamage-1795"></a>
## `CCrack::updateDamage`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1795` through line 1807. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::updateDamage(int failure_mode)
```

**Purpose (curated from implementation):** Transfer nodal per-crack damage into active element/crack failure measures. The integer overload selects all CDZone records of the requested failure mode; the zone overload assigns 3*(damage-1)+1 when a matching nodal damage is at least1.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `failure_mode` | `int failure_mode` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Failure-mode ID selecting crack records in the integer overload. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-updatedamage-1809"></a>
## `CCrack::updateDamage`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1809` through line 1866. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::updateDamage(CDZone *v)
```

**Purpose (curated from implementation):** Transfer nodal per-crack damage into active element/crack failure measures. The integer overload selects all CDZone records of the requested failure mode; the zone overload assigns 3*(damage-1)+1 when a matching nodal damage is at least1.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone *v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. in the per-zone overload; only mark 1 entries are processed. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-mydistributenormtonode-1869"></a>
## `CCrack::myDistributeNormtoNode`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1869` through line 1919. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::myDistributeNormtoNode(CDZone* v)
```

**Purpose (curated from implementation):** Copy each crack-element normal into matching per-crack records on its nodes. Shared nodes can be overwritten by later visited elements; this is assignment, not a nodal normal average.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone* v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-checkgap-1921"></a>
## `CCrack::checkGap`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:1921` through line 2034. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::checkGap(int na, int ic)
```

**Purpose (curated from implementation):** Temporarily expand the candidate element's neighbor list by entity hGap graph layers, detect a different crack of matching failure mode in that neighborhood, then delete added neighbor records and restore the original list. Returns true when the configured spacing rule blocks the candidate.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element position in the topology-specific entity array; not an arbitrary original mesh label. whose neighborhood is searched. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. excluded from the other-crack search. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-ccrack-removeshortcrack-2036"></a>
## `CCrack::removeShortCrack`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:2036` through line 2103. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CCrack::removeShortCrack(CDZone* v)
```

**Purpose (curated from implementation):** Roll back a rejected short crack: delete its matching per-element normal and nodal distance records, clear its element list and delete the CDZone itself. The input pointer is invalid after this call.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `CDZone* v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Existing mutable CDZone crack record and its element-list membership in myEntity; it supplies crack ID/failure mode and shared CEle entries. to destroy; must not be used afterward. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-ccrack-byfailure_mode-2105"></a>
## `CCrack::byFailure_mode`

Source: `source/crack_library_reduced_spacing/source/Crack.cpp:2105` through line 2121. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
bool CCrack::byFailure_mode(int fail_a, int ic)
```

**Purpose (curated from implementation):** Return true if a crack with ID ic has failure mode fail_a; false otherwise. Gap/merging code uses matching modes to block same-type crack merging.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `fail_a` | `int fail_a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input failure-mode identifier to compare. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. to locate. (curated from implementation at the stated source location) |

Return type: `bool`.
