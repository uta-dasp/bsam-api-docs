# `source/crack_library_tet/source/EntityTet.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `665b1cb7f5501bedfe3f022eed8525ae65b6fdf49698e0ecf25fac7cc4ee33e1`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CEntity::CEntity](#routine-centity-centity-11) | `tet_crack_library` | 11 |
| [CEntity::~CEntity](#routine-centity-centity-29) | `tet_crack_library` | 29 |
| [CEntity::deleteEntity](#routine-centity-deleteentity-36) | `tet_crack_library` | 36 |
| [CEntity::deleteCohesive](#routine-centity-deletecohesive-67) | `tet_crack_library` | 67 |
| [CEntity::crossProduct](#routine-centity-crossproduct-85) | `tet_crack_library` | 85 |
| [CEntity::normalize](#routine-centity-normalize-92) | `tet_crack_library` | 92 |
| [CEntity::AddNocCoor](#routine-centity-addnoccoor-105) | `tet_crack_library` | 105 |
| [CEntity::AddTetElement](#routine-centity-addtetelement-130) | `tet_crack_library` | 130 |
| [CEntity::AddTetElement](#routine-centity-addtetelement-156) | `tet_crack_library` | 156 |
| [CEntity::AddNeighbor](#routine-centity-addneighbor-192) | `tet_crack_library` | 192 |
| [CEntity::IsNeighbor](#routine-centity-isneighbor-248) | `tet_crack_library` | 248 |
| [CEntity::InitCohesive](#routine-centity-initcohesive-262) | `tet_crack_library` | 262 |
| [CEntity::InitCohesiveT](#routine-centity-initcohesivet-272) | `tet_crack_library` | 272 |
| [CEntity::AddCohesive](#routine-centity-addcohesive-342) | `tet_crack_library` | 342 |
| [CEntity::AddCohesiveElement](#routine-centity-addcohesiveelement-376) | `tet_crack_library` | 376 |
| [CEntity::signDT](#routine-centity-signdt-459) | `tet_crack_library` | 459 |
| [CEntity::Reset](#routine-centity-reset-479) | `tet_crack_library` | 479 |
| [CEntity::IsCohesive](#routine-centity-iscohesive-520) | `tet_crack_library` | 520 |
| [CEntity::SetCohesiveT](#routine-centity-setcohesivet-541) | `tet_crack_library` | 541 |
| [CEntity::IsApplied](#routine-centity-isapplied-617) | `tet_crack_library` | 617 |
| [CEntity::zoneExtendingT](#routine-centity-zoneextendingt-631) | `tet_crack_library` | 631 |
| [CEntity::getNormal](#routine-centity-getnormal-687) | `tet_crack_library` | 687 |
| [CEntity::adjustAngle](#routine-centity-adjustangle-764) | `tet_crack_library` | 764 |
| [CEntity::GrowCohesiveI](#routine-centity-growcohesivei-783) | `tet_crack_library` | 783 |
| [CEntity::preDt](#routine-centity-predt-831) | `tet_crack_library` | 831 |
| [CEntity::preCV](#routine-centity-precv-898) | `tet_crack_library` | 898 |
| [CEntity::preDamage](#routine-centity-predamage-920) | `tet_crack_library` | 920 |
| [CEntity::SetTierLevel](#routine-centity-settierlevel-945) | `tet_crack_library` | 945 |
| [CEntity::SetDtValue](#routine-centity-setdtvalue-971) | `tet_crack_library` | 971 |
| [CEntity::mySetCV](#routine-centity-mysetcv-1025) | `tet_crack_library` | 1025 |
| [CEntity::updateCV](#routine-centity-updatecv-1063) | `tet_crack_library` | 1063 |
| [CEntity::coreCohesive](#routine-centity-corecohesive-1085) | `tet_crack_library` | 1085 |
| [CEntity::SetDamageZone](#routine-centity-setdamagezone-1104) | `tet_crack_library` | 1104 |
| [CEntity::getNewNormal](#routine-centity-getnewnormal-1128) | `tet_crack_library` | 1128 |
| [CEntity::ExtendSegment](#routine-centity-extendsegment-1154) | `tet_crack_library` | 1154 |
| [CEntity::parTition](#routine-centity-partition-1224) | `tet_crack_library` | 1224 |
| [CEntity::Segmentation](#routine-centity-segmentation-1258) | `tet_crack_library` | 1258 |
| [CEntity::IsContiguous](#routine-centity-iscontiguous-1281) | `tet_crack_library` | 1281 |
| [CEntity::myFillMultiZone](#routine-centity-myfillmultizone-1303) | `tet_crack_library` | 1303 |
| [CEntity::myFillT](#routine-centity-myfillt-1370) | `tet_crack_library` | 1370 |
| [CEntity::mergeZoneT](#routine-centity-mergezonet-1425) | `tet_crack_library` | 1425 |
| [CEntity::IsMergedT](#routine-centity-ismergedt-1452) | `tet_crack_library` | 1452 |
| [CEntity::IsEdgeT](#routine-centity-isedget-1487) | `tet_crack_library` | 1487 |
| [CEntity::mergezone](#routine-centity-mergezone-1500) | `tet_crack_library` | 1500 |
| [CEntity::RemoveIdleCrack](#routine-centity-removeidlecrack-1514) | `tet_crack_library` | 1514 |
| [CEntity::IsRemovable](#routine-centity-isremovable-1555) | `tet_crack_library` | 1555 |
| [CEntity::SetTrueDt](#routine-centity-settruedt-1573) | `tet_crack_library` | 1573 |
| [CEntity::SetTrueDtT](#routine-centity-settruedtt-1598) | `tet_crack_library` | 1598 |
| [CEntity::IsSharedEdgeT](#routine-centity-issharededget-1716) | `tet_crack_library` | 1716 |
| [CEntity::ModifyZone0](#routine-centity-modifyzone0-1756) | `tet_crack_library` | 1756 |
| [CEntity::TempResetZone](#routine-centity-tempresetzone-1781) | `tet_crack_library` | 1781 |
| [CEntity::getSignZone0](#routine-centity-getsignzone0-1825) | `tet_crack_library` | 1825 |
| [CEntity::InitDt](#routine-centity-initdt-1838) | `tet_crack_library` | 1838 |
| [CEntity::AddCohesive](#routine-centity-addcohesive-1865) | `tet_crack_library` | 1865 |
| [CEntity::updateVector](#routine-centity-updatevector-1902) | `tet_crack_library` | 1902 |
| [CEntity::GrowCohesiveII](#routine-centity-growcohesiveii-1928) | `tet_crack_library` | 1928 |
| [CEntity::preMark](#routine-centity-premark-1979) | `tet_crack_library` | 1979 |
| [CEntity::dzoneCohesive](#routine-centity-dzonecohesive-2024) | `tet_crack_library` | 2024 |
| [CEntity::growCohesive](#routine-centity-growcohesive-2043) | `tet_crack_library` | 2043 |
| [CEntity::SetTierLevel](#routine-centity-settierlevel-2078) | `tet_crack_library` | 2078 |
| [CEntity::flipNorm](#routine-centity-flipnorm-2101) | `tet_crack_library` | 2101 |
| [CEntity::updateMicDmg](#routine-centity-updatemicdmg-2125) | `tet_crack_library` | 2125 |

<a id="routine-centity-centity-11"></a>
## `CEntity::CEntity`

Source: `source/crack_library_tet/source/EntityTet.cpp:11` through line 27. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
CEntity::CEntity(void)
```

**Purpose (curated from implementation):** Initialize entity options, crack-orientation defaults, gap/tier settings and growth limits; mesh and cohesive objects are populated by later calls.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-centity-centity-29"></a>
## `CEntity::~CEntity`

Source: `source/crack_library_tet/source/EntityTet.cpp:29` through line 32. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
CEntity::~CEntity(void)
```

**Purpose (curated from implementation):** Destroy the entity by calling deleteEntity to release its owned mesh, adjacency and cohesive records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-centity-deleteentity-36"></a>
## `CEntity::deleteEntity`

Source: `source/crack_library_tet/source/EntityTet.cpp:36` through line 65. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::deleteEntity()
```

**Purpose (curated from implementation):** Delete owned node/element objects and their adjacency entries, clear their pointer lists, and release cohesive records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-deletecohesive-67"></a>
## `CEntity::deleteCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:67` through line 83. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::deleteCohesive()
```

**Purpose (curated from implementation):** Delete every cohesive-connection record and its element-index entries, then clear the cohesive list.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-crossproduct-85"></a>
## `CEntity::crossProduct`

Source: `source/crack_library_tet/source/EntityTet.cpp:85` through line 90. Scope: `tet_crack_library`. Kind: C++ function/method.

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

<a id="routine-centity-normalize-92"></a>
## `CEntity::normalize`

Source: `source/crack_library_tet/source/EntityTet.cpp:92` through line 103. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::normalize(double v[])
```

**Purpose (curated from implementation):** Normalize the supplied three-component vector in place when its magnitude is nonzero; leave a zero vector unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `v` | `double v[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component vector normalized in place. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addnoccoor-105"></a>
## `CEntity::AddNocCoor`

Source: `source/crack_library_tet/source/EntityTet.cpp:105` through line 128. Scope: `tet_crack_library`. Kind: C++ function/method.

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

<a id="routine-centity-addtetelement-130"></a>
## `CEntity::AddTetElement`

Source: `source/crack_library_tet/source/EntityTet.cpp:130` through line 154. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::AddTetElement(int noc[],int moc[])
```

**Purpose (curated from implementation):** Append a tetrahedral record with corner and midside connectivity and initial crack/damage/tier state; the orientation overload additionally stores material vectors.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element corner-node indices used by the C++ entity; outer Fortran wrappers convert one-based connectivity. (curated from implementation at the stated source location) |
| `moc` | `int moc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based midside-node indices for the quadratic tetrahedral connectivity. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addtetelement-156"></a>
## `CEntity::AddTetElement`

Source: `source/crack_library_tet/source/EntityTet.cpp:156` through line 190. Scope: `tet_crack_library`. Kind: C++ function/method.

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

<a id="routine-centity-addneighbor-192"></a>
## `CEntity::AddNeighbor`

Source: `source/crack_library_tet/source/EntityTet.cpp:192` through line 246. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::AddNeighbor()
```

**Purpose (curated from implementation):** Populate node-to-element incidence and per-element neighbor lists by shared-node traversal, excluding self entries and duplicates.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-isneighbor-248"></a>
## `CEntity::IsNeighbor`

Source: `source/crack_library_tet/source/EntityTet.cpp:248` through line 261. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsNeighbor(int a,int b)
```

**Purpose (curated from implementation):** Return whether element b is eligible to be appended to element a's neighbor list: false for self or an already listed neighbor, true otherwise. It does not independently test geometric adjacency.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `int a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first element index. (curated from implementation at the stated source location) |
| `b` | `int b` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second element index. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-initcohesive-262"></a>
## `CEntity::InitCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:262` through line 270. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::InitCohesive(int na,double u[3])
```

**Purpose (curated from implementation):** Forward tetrahedral crack-candidate initialization to InitCohesiveT(na,u) and return its Boolean status.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `u` | `double u[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component spatial crack-initiation point in model length units. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-initcohesivet-272"></a>
## `CEntity::InitCohesiveT`

Source: `source/crack_library_tet/source/EntityTet.cpp:272` through line 341. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::InitCohesiveT(int na,double u[3])
```

**Purpose (curated from implementation):** Initialize a tetrahedral crack candidate through element na and point u, populate its corner-node signs/distances and append the seed cohesive record after eligibility checks.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `u` | `double u[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component spatial crack-initiation point in model length units. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-addcohesive-342"></a>
## `CEntity::AddCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:342` through line 374. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
int  CEntity::AddCohesive()
```

**Purpose (curated from implementation):** Operate on the cohesive list. The no-argument overload propagates the newest seed, updates zones/tiers/distances and returns its resulting list size or failure; the indexed overload appends one element entry using current nodal signs/distances and supplied tier.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-centity-addcohesiveelement-376"></a>
## `CEntity::AddCohesiveElement`

Source: `source/crack_library_tet/source/EntityTet.cpp:376` through line 456. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::AddCohesiveElement(int nc,int opt)
```

**Purpose (curated from implementation):** Traverse a crack's cohesive element list and append eligible neighboring elements, updating signed-distance state and applying insertion/growth, tier and damage restrictions; opt selects insertion versus existing-crack growth.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `opt` | `int opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Mode flag: zero inserts a new crack, one grows an existing crack in this implementation. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-signdt-459"></a>
## `CEntity::signDT`

Source: `source/crack_library_tet/source/EntityTet.cpp:459` through line 477. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::signDT(double Xp[][3],double p[3],double norm[3],int sign[],double dt[])
```

**Purpose (curated from implementation):** For unsigned element nodes compute absolute distance to the plane through p with normal norm and assign the side sign; preserve already signed nodes. Near-zero distance uses a fixed side convention.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element corner coordinates; three real components per corner. (curated from implementation at the stated source location) |
| `p` | `double p[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component input position; in signDT this is a point on the crack plane. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component crack normal, input or output according to the routine body. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element-corner side-sign array; zero denotes a node whose side is not yet assigned. (curated from implementation at the stated source location) |
| `dt` | `double dt[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nodal distance array updated by plane-distance evaluation; length is the element corner count. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-reset-479"></a>
## `CEntity::Reset`

Source: `source/crack_library_tet/source/EntityTet.cpp:479` through line 519. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::Reset(int nc)
```

**Purpose (curated from implementation):** Undo new element/nodal state associated with the selected cohesive record, delete that record's entries and remove the record from the list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-iscohesive-520"></a>
## `CEntity::IsCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:520` through line 539. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsCohesive(int na)
```

**Purpose (curated from implementation):** Return true when an element edge has opposite endpoint plane signs, indicating that the current signed plane cuts the element.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-setcohesivet-541"></a>
## `CEntity::SetCohesiveT`

Source: `source/crack_library_tet/source/EntityTet.cpp:541` through line 615. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetCohesiveT(CIdx *c)
```

**Purpose (curated from implementation):** Propagate the crack plane through a tetrahedral entry using the tetrahedral edge table, current/parent normals and edge interpolation; update local signs and distances.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `c` | `CIdx *c` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Cohesive element-entry pointer containing element index, parent, normal, tier and signed-distance data. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-isapplied-617"></a>
## `CEntity::IsApplied`

Source: `source/crack_library_tet/source/EntityTet.cpp:617` through line 630. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsApplied(int nc,int na)
```

**Purpose (curated from implementation):** Return true when element na already appears in cohesive record nc, preventing duplicate entries.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-zoneextendingt-631"></a>
## `CEntity::zoneExtendingT`

Source: `source/crack_library_tet/source/EntityTet.cpp:631` through line 683. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::zoneExtendingT(int nc,int ibeg,int zone,int it)
```

**Purpose (curated from implementation):** Extend the selected crack's buffer/zone list through tetrahedral neighbors, assigning the requested zone/tier and orienting new normals consistently with the parent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `ibeg` | `int ibeg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Starting entry offset within the selected cohesive record. (curated from implementation at the stated source location) |
| `zone` | `int zone` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zone label assigned to appended neighbor entries. (curated from implementation at the stated source location) |
| `it` | `int it` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Target neighbor tier/extension limit used by this pass. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-getnormal-687"></a>
## `CEntity::getNormal`

Source: `source/crack_library_tet/source/EntityTet.cpp:687` through line 762. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::getNormal(int na,double norm[3],double Xp[][3])
```

**Purpose (curated from implementation):** Collect the element node coordinates and determine its crack normal from the chosen orientation mode: averaged nodal/element material vectors, fixed global normal, or evolving stored normal.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component crack normal, input or output according to the routine body. (curated from implementation at the stated source location) |
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element corner coordinates; three real components per corner. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-adjustangle-764"></a>
## `CEntity::adjustAngle`

Source: `source/crack_library_tet/source/EntityTet.cpp:764` through line 779. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::adjustAngle(double a,double nz[3],double nx[3])
```

**Purpose (curated from implementation):** Build an orthogonal direction basis around nz and rotate nx within that perpendicular plane through angle a in radians, normalizing the result.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `double a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Rotation angle in radians. (curated from implementation at the stated source location) |
| `nz` | `double nz[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component axis/material vector defining the rotation plane. (curated from implementation at the stated source location) |
| `nx` | `double nx[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component direction rotated/updated by adjustAngle. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-growcohesivei-783"></a>
## `CEntity::GrowCohesiveI`

Source: `source/crack_library_tet/source/EntityTet.cpp:783` through line 829. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::GrowCohesiveI()
```

**Purpose (curated from implementation):** Run the multi-crack growth workflow that permits turning/merging, rebuilding distance, damage-zone, partition and nodal-zone information after propagation.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-predt-831"></a>
## `CEntity::preDt`

Source: `source/crack_library_tet/source/EntityTet.cpp:831` through line 896. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::preDt(int nc)
```

**Purpose (curated from implementation):** Reset temporary nodal signs/zones/distances and element zone markers, then restore the selected crack's stored normal/distance data for a fresh propagation pass.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-precv-898"></a>
## `CEntity::preCV`

Source: `source/crack_library_tet/source/EntityTet.cpp:898` through line 918. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::preCV()
```

**Purpose (curated from implementation):** Copy crack-normal vectors stored in cohesive entries back into the corresponding element records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-predamage-920"></a>
## `CEntity::preDamage`

Source: `source/crack_library_tet/source/EntityTet.cpp:920` through line 943. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::preDamage()
```

**Purpose (curated from implementation):** Reset temporary nodal crack data and rebuild element marks from damage-zone membership, clearing zone labels outside the retained damage zone.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-settierlevel-945"></a>
## `CEntity::SetTierLevel`

Source: `source/crack_library_tet/source/EntityTet.cpp:945` through line 968. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetTierLevel()
```

**Purpose (curated from implementation):** Transfer the minimum applicable cohesive-entry tier onto each element. The no-argument overload visits all crack records; the integer overload visits records through index n.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-setdtvalue-971"></a>
## `CEntity::SetDtValue`

Source: `source/crack_library_tet/source/EntityTet.cpp:971` through line 1023. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetDtValue()
```

**Purpose (curated from implementation):** Rebuild element marks and node-twin flags, then transfer stored cohesive signed-distance information to shared node records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-mysetcv-1025"></a>
## `CEntity::mySetCV`

Source: `source/crack_library_tet/source/EntityTet.cpp:1025` through line 1061. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::mySetCV(int n)
```

**Purpose (curated from implementation):** Update element crack-normal vectors at requested tier n using neighboring normals, while clearing remote normals beyond the gap region and preserving the protected damage zone.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element buffer tier whose normal vectors are updated. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-updatecv-1063"></a>
## `CEntity::updateCV`

Source: `source/crack_library_tet/source/EntityTet.cpp:1063` through line 1083. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::updateCV()
```

**Purpose (curated from implementation):** Copy current element crack-normal vectors into their corresponding cohesive-list entries.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-corecohesive-1085"></a>
## `CEntity::coreCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:1085` through line 1102. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::coreCohesive(int nc)
```

**Purpose (curated from implementation):** Remove and delete every nonzero-tier entry from cohesive record nc, retaining only its tier-zero core.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-setdamagezone-1104"></a>
## `CEntity::SetDamageZone`

Source: `source/crack_library_tet/source/EntityTet.cpp:1104` through line 1125. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetDamageZone(int nc)
```

**Purpose (curated from implementation):** Construct the selected crack's surrounding damage/buffer zones by neighbor extension over nGap tiers, with zone behavior controlled by nTier.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-getnewnormal-1128"></a>
## `CEntity::getNewNormal`

Source: `source/crack_library_tet/source/EntityTet.cpp:1128` through line 1152. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::getNewNormal(int na,double norm[3])
```

**Purpose (curated from implementation):** Return an element's existing nonzero crack normal; otherwise average neighboring stored normals, normalize, and store the reconstructed normal on the element.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component crack normal, input or output according to the routine body. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-extendsegment-1154"></a>
## `CEntity::ExtendSegment`

Source: `source/crack_library_tet/source/EntityTet.cpp:1154` through line 1222. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::ExtendSegment(int nc)
```

**Purpose (curated from implementation):** Restore current crack-entry signs/distances to nodes and extend its signed segment information into neighboring buffer elements.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-partition-1224"></a>
## `CEntity::parTition`

Source: `source/crack_library_tet/source/EntityTet.cpp:1224` through line 1256. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::parTition()
```

**Purpose (curated from implementation):** Reset element zone labels, reserve the base/damage region, and recursively label contiguous buffer-region components with distinct zone IDs.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-segmentation-1258"></a>
## `CEntity::Segmentation`

Source: `source/crack_library_tet/source/EntityTet.cpp:1258` through line 1279. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::Segmentation(int na,int nz)
```

**Purpose (curated from implementation):** Recursively label eligible neighboring buffer elements with zone nz, subject to gap/tier limits and the IsContiguous connectivity test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `nz` | `int nz` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer connected-component zone label assigned recursively. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-iscontiguous-1281"></a>
## `CEntity::IsContiguous`

Source: `source/crack_library_tet/source/EntityTet.cpp:1281` through line 1301. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsContiguous(int na,int nb)
```

**Purpose (curated from implementation):** Count shared corner nodes of two elements and return true when more than one node is shared. This tests shared-edge-or-more connectivity, despite an older face-connection comment.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `nb` | `int nb` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based neighboring/second element index. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-myfillmultizone-1303"></a>
## `CEntity::myFillMultiZone`

Source: `source/crack_library_tet/source/EntityTet.cpp:1303` through line 1368. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::myFillMultiZone()
```

**Purpose (curated from implementation):** Rebuild nodal zone labels from partitioned elements, fill zone labels along each crack, and adjust remote/merged zone assignments.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-myfillt-1370"></a>
## `CEntity::myFillT`

Source: `source/crack_library_tet/source/EntityTet.cpp:1370` through line 1421. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::myFillT(CConn *a)
```

**Purpose (curated from implementation):** Repeatedly propagate nodal zones across same-sign tetrahedral edges in the supplied crack record until the zone fill reaches a fixed point.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CConn *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer to the cohesive connection whose element-entry list is traversed. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-mergezonet-1425"></a>
## `CEntity::mergeZoneT`

Source: `source/crack_library_tet/source/EntityTet.cpp:1425` through line 1450. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::mergeZoneT(int nc)
```

**Purpose (curated from implementation):** Repeatedly find compatible same-side nodal-zone pairs on tetrahedral boundary edges and merge the detected labels for crack record nc.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-ismergedt-1452"></a>
## `CEntity::IsMergedT`

Source: `source/crack_library_tet/source/EntityTet.cpp:1452` through line 1485. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsMergedT(int na,int mp[2],int sign[])
```

**Purpose (curated from implementation):** Detect a compatible zone pair on a same-sign exposed tetrahedral edge and return the two zone labels in mp.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `mp` | `int mp[2]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output pair of nodal zone labels identified for merging. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element-corner side-sign array; zero denotes a node whose side is not yet assigned. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-isedget-1487"></a>
## `CEntity::IsEdgeT`

Source: `source/crack_library_tet/source/EntityTet.cpp:1487` through line 1498. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsEdgeT(int n1,int n2,int na)
```

**Purpose (curated from implementation):** Return true when the supplied node pair is not an edge in any neighboring tetrahedron.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n1` | `int n1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first node index for the exposed-edge test. (curated from implementation at the stated source location) |
| `n2` | `int n2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second node index for the exposed-edge test. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-mergezone-1500"></a>
## `CEntity::mergezone`

Source: `source/crack_library_tet/source/EntityTet.cpp:1500` through line 1512. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::mergezone(int zi,int zj)
```

**Purpose (curated from implementation):** Merge nodal zone labels. The single-crack-index form finds compatible boundary-zone pairs within that crack and merges them repeatedly; the two-zone form replaces every node labeled zj with zi.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `zi` | `int zi` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nodal zone label to retain. (curated from implementation at the stated source location) |
| `zj` | `int zj` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nodal zone label to replace by zi. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-removeidlecrack-1514"></a>
## `CEntity::RemoveIdleCrack`

Source: `source/crack_library_tet/source/EntityTet.cpp:1514` through line 1553. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
int CEntity::RemoveIdleCrack()
```

**Purpose (curated from implementation):** Delete cohesive records whose elements all satisfy IsRemovable, then rebuild affected crack geometry/zones; return the implementation's removal status, with -1 when no removal occurs.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-centity-isremovable-1555"></a>
## `CEntity::IsRemovable`

Source: `source/crack_library_tet/source/EntityTet.cpp:1555` through line 1571. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsRemovable(CConn *a)
```

**Purpose (curated from implementation):** Return true when every element in the supplied crack record has damage no greater than the entity's dmax cutoff.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CConn *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer to the cohesive connection whose element-entry list is traversed. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-settruedt-1573"></a>
## `CEntity::SetTrueDt`

Source: `source/crack_library_tet/source/EntityTet.cpp:1573` through line 1596. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetTrueDt()
```

**Purpose (curated from implementation):** Recompute nodal crack distances for the first three element tiers and clamp remaining negative sentinel distances to zero. The indexed overload performs the plane/tip distance reconstruction for one element and tier.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-settruedtt-1598"></a>
## `CEntity::SetTrueDtT`

Source: `source/crack_library_tet/source/EntityTet.cpp:1598` through line 1714. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetTrueDtT(int n,int tier)
```

**Purpose (curated from implementation):** Reconstruct tetrahedral nodal distances from a crossed-edge intersection and stored normal, with special handling of tip/zone configuration and midside data.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based tetrahedral element index for distance reconstruction. (curated from implementation at the stated source location) |
| `tier` | `int tier` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Crack-buffer tier associated with the element/entry. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-issharededget-1716"></a>
## `CEntity::IsSharedEdgeT`

Source: `source/crack_library_tet/source/EntityTet.cpp:1716` through line 1754. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::IsSharedEdgeT(int id,int jd,int na)
```

**Purpose (curated from implementation):** Check whether two node indices form an edge of the specified tetrahedron using edgeListT.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `id` | `int id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first node index for edge membership testing. (curated from implementation at the stated source location) |
| `jd` | `int jd` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second node index for edge membership testing. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-modifyzone0-1756"></a>
## `CEntity::ModifyZone0`

Source: `source/crack_library_tet/source/EntityTet.cpp:1756` through line 1779. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::ModifyZone0()
```

**Purpose (curated from implementation):** Force the nodes of every zone-zero element back to nodal zone zero.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-tempresetzone-1781"></a>
## `CEntity::TempResetZone`

Source: `source/crack_library_tet/source/EntityTet.cpp:1781` through line 1823. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::TempResetZone()
```

**Purpose (curated from implementation):** Apply the temporary two-side zone convention by merging higher zone IDs into zones 1/2 based on the seed crack signs and assigning negative distance on zone 1.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-getsignzone0-1825"></a>
## `CEntity::getSignZone0`

Source: `source/crack_library_tet/source/EntityTet.cpp:1825` through line 1836. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::getSignZone0(CTet *a)
```

**Purpose (curated from implementation):** Read an element's node zone/distance values into local temporaries; the shown body has no state mutation or returned result.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CTet *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer to the mesh element whose nodal zone/distance values are read. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-initdt-1838"></a>
## `CEntity::InitDt`

Source: `source/crack_library_tet/source/EntityTet.cpp:1838` through line 1863. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::InitDt()
```

**Purpose (curated from implementation):** Reset all nodal and element crack-distance, side, twin, mark, tier, damage and normal fields to their initial sentinel/default state.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-addcohesive-1865"></a>
## `CEntity::AddCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:1865` through line 1901. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
bool CEntity::AddCohesive(int nc,int na,int tier)
```

**Purpose (curated from implementation):** Operate on the cohesive list. The no-argument overload propagates the newest seed, updates zones/tiers/distances and returns its resulting list size or failure; the indexed overload appends one element entry using current nodal signs/distances and supplied tier.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `tier` | `int tier` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Crack-buffer tier associated with the element/entry. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-updatevector-1902"></a>
## `CEntity::updateVector`

Source: `source/crack_library_tet/source/EntityTet.cpp:1902` through line 1926. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::updateVector()
```

**Purpose (curated from implementation):** When orientation mode oriCrack equals 2, refresh stored cohesive normals from current element normals; otherwise return without changes.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-growcohesiveii-1928"></a>
## `CEntity::GrowCohesiveII`

Source: `source/crack_library_tet/source/EntityTet.cpp:1928` through line 1977. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
int CEntity::GrowCohesiveII()
```

**Purpose (curated from implementation):** Run growth of multiple existing cracks without merging: update nearby damage, process each crack, rebuild tiers/zones/distances and return the largest growth increment or -1 for an empty crack list.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-centity-premark-1979"></a>
## `CEntity::preMark`

Source: `source/crack_library_tet/source/EntityTet.cpp:1979` through line 2023. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::preMark(int nc)
```

**Purpose (curated from implementation):** Prepare one crack for growth by preserving other cracks as protected marks, trimming/rebuilding their damage zones and initializing temporary nodal data.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-dzonecohesive-2024"></a>
## `CEntity::dzoneCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:2024` through line 2042. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::dzoneCohesive(int nc)
```

**Purpose (curated from implementation):** Delete cohesive entries whose corresponding element is outside damage zone 1, retaining only the protected zone subset.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-growcohesive-2043"></a>
## `CEntity::growCohesive`

Source: `source/crack_library_tet/source/EntityTet.cpp:2043` through line 2076. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
int CEntity::growCohesive(int nc)
```

**Purpose (curated from implementation):** Restore one crack's stored element/nodal geometry, invoke the existing-crack propagation pass, and return the increase in its cohesive entry count.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-centity-settierlevel-2078"></a>
## `CEntity::SetTierLevel`

Source: `source/crack_library_tet/source/EntityTet.cpp:2078` through line 2099. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::SetTierLevel(int n)
```

**Purpose (curated from implementation):** Transfer the minimum applicable cohesive-entry tier onto each element. The no-argument overload visits all crack records; the integer overload visits records through index n.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Inclusive zero-based final cohesive-record index to inspect. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-flipnorm-2101"></a>
## `CEntity::flipNorm`

Source: `source/crack_library_tet/source/EntityTet.cpp:2101` through line 2123. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::flipNorm(double pn[],double n[])
```

**Purpose (curated from implementation):** Align n to reference pn: reverse n when their dot product is negative, then replace n by pn when their remaining alignment is below 0.7071.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pn` | `double pn[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component reference normal for orientation alignment. (curated from implementation at the stated source location) |
| `n` | `double n[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component normal changed in place to align with reference pn. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-updatemicdmg-2125"></a>
## `CEntity::updateMicDmg`

Source: `source/crack_library_tet/source/EntityTet.cpp:2125` through line 2153. Scope: `tet_crack_library`. Kind: C++ function/method.

```cpp
void CEntity::updateMicDmg()
```

**Purpose (curated from implementation):** Inspect nodes of tier-1/2 cohesive elements and set the element damage flag to 1 when any associated nodal damage exceeds 0.9.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.
