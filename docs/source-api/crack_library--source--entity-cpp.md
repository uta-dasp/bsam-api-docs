# `source/crack_library/source/Entity.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `4cc228dcdc345a27531b2806819c5b38a4e59faa071cc5d668a90e507ed3320f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CEntity::CEntity](#routine-centity-centity-9) | `external` | 9 |
| [CEntity::~CEntity](#routine-centity-centity-29) | `external` | 29 |
| [CEntity::deleteEntity](#routine-centity-deleteentity-36) | `external` | 36 |
| [CEntity::deleteCohesive](#routine-centity-deletecohesive-67) | `external` | 67 |
| [CEntity::crossProduct](#routine-centity-crossproduct-85) | `external` | 85 |
| [CEntity::normalize](#routine-centity-normalize-92) | `external` | 92 |
| [CEntity::AddNocCoor](#routine-centity-addnoccoor-105) | `external` | 105 |
| [CEntity::AddHexElement](#routine-centity-addhexelement-130) | `external` | 130 |
| [CEntity::AddHexElement](#routine-centity-addhexelement-152) | `external` | 152 |
| [CEntity::AddNeighbor](#routine-centity-addneighbor-183) | `external` | 183 |
| [CEntity::IsNeighbor](#routine-centity-isneighbor-239) | `external` | 239 |
| [CEntity::InitCohesive](#routine-centity-initcohesive-255) | `external` | 255 |
| [CEntity::AddCohesive](#routine-centity-addcohesive-325) | `external` | 325 |
| [CEntity::AddCohesiveElement](#routine-centity-addcohesiveelement-359) | `external` | 359 |
| [CEntity::signDT](#routine-centity-signdt-444) | `external` | 444 |
| [CEntity::Reset](#routine-centity-reset-464) | `external` | 464 |
| [CEntity::IsCohesive](#routine-centity-iscohesive-501) | `external` | 501 |
| [CEntity::SetCohesive](#routine-centity-setcohesive-522) | `external` | 522 |
| [CEntity::IsApplied](#routine-centity-isapplied-598) | `external` | 598 |
| [CEntity::zoneExtending](#routine-centity-zoneextending-612) | `external` | 612 |
| [CEntity::getNormal](#routine-centity-getnormal-667) | `external` | 667 |
| [CEntity::adjustAngle](#routine-centity-adjustangle-742) | `external` | 742 |
| [CEntity::GrowCohesiveI](#routine-centity-growcohesivei-761) | `external` | 761 |
| [CEntity::preDt](#routine-centity-predt-809) | `external` | 809 |
| [CEntity::preCV](#routine-centity-precv-876) | `external` | 876 |
| [CEntity::preDamage](#routine-centity-predamage-898) | `external` | 898 |
| [CEntity::SetTierLevel](#routine-centity-settierlevel-923) | `external` | 923 |
| [CEntity::SetDtValue](#routine-centity-setdtvalue-949) | `external` | 949 |
| [CEntity::mySetCV](#routine-centity-mysetcv-1003) | `external` | 1003 |
| [CEntity::updateCV](#routine-centity-updatecv-1041) | `external` | 1041 |
| [CEntity::coreCohesive](#routine-centity-corecohesive-1063) | `external` | 1063 |
| [CEntity::SetDamageZone](#routine-centity-setdamagezone-1082) | `external` | 1082 |
| [CEntity::getNewNormal](#routine-centity-getnewnormal-1106) | `external` | 1106 |
| [CEntity::ExtendSegment](#routine-centity-extendsegment-1132) | `external` | 1132 |
| [CEntity::parTition](#routine-centity-partition-1202) | `external` | 1202 |
| [CEntity::Segmentation](#routine-centity-segmentation-1236) | `external` | 1236 |
| [CEntity::IsContiguous](#routine-centity-iscontiguous-1259) | `external` | 1259 |
| [CEntity::myFillMultiZone](#routine-centity-myfillmultizone-1281) | `external` | 1281 |
| [CEntity::myFill](#routine-centity-myfill-1348) | `external` | 1348 |
| [CEntity::mergeZone](#routine-centity-mergezone-1403) | `external` | 1403 |
| [CEntity::IsMerged](#routine-centity-ismerged-1430) | `external` | 1430 |
| [CEntity::IsEdge](#routine-centity-isedge-1465) | `external` | 1465 |
| [CEntity::mergezone](#routine-centity-mergezone-1478) | `external` | 1478 |
| [CEntity::RemoveIdleCrack](#routine-centity-removeidlecrack-1492) | `external` | 1492 |
| [CEntity::IsRemovable](#routine-centity-isremovable-1533) | `external` | 1533 |
| [CEntity::SetTrueDt](#routine-centity-settruedt-1551) | `external` | 1551 |
| [CEntity::SetTrueDt](#routine-centity-settruedt-1576) | `external` | 1576 |
| [CEntity::IsSharedEdge](#routine-centity-issharededge-1654) | `external` | 1654 |
| [CEntity::ModifyZone0](#routine-centity-modifyzone0-1694) | `external` | 1694 |
| [CEntity::TempResetZone](#routine-centity-tempresetzone-1713) | `external` | 1713 |
| [CEntity::getSignZone0](#routine-centity-getsignzone0-1757) | `external` | 1757 |
| [CEntity::InitDt](#routine-centity-initdt-1770) | `external` | 1770 |
| [CEntity::AddCohesive](#routine-centity-addcohesive-1797) | `external` | 1797 |
| [CEntity::updateVector](#routine-centity-updatevector-1834) | `external` | 1834 |
| [CEntity::GrowCohesiveII](#routine-centity-growcohesiveii-1860) | `external` | 1860 |
| [CEntity::preMark](#routine-centity-premark-1911) | `external` | 1911 |
| [CEntity::dzoneCohesive](#routine-centity-dzonecohesive-1956) | `external` | 1956 |
| [CEntity::growCohesive](#routine-centity-growcohesive-1975) | `external` | 1975 |
| [CEntity::SetTierLevel](#routine-centity-settierlevel-2010) | `external` | 2010 |
| [CEntity::flipNorm](#routine-centity-flipnorm-2033) | `external` | 2033 |
| [CEntity::updateMicDmg](#routine-centity-updatemicdmg-2058) | `external` | 2058 |

<a id="routine-centity-centity-9"></a>
## `CEntity::CEntity`

Source: `source/crack_library/source/Entity.cpp:9` through line 26. Scope: `external`. Kind: C++ function/method.

```cpp
CEntity::CEntity(void)
```

**Purpose (curated from implementation):** Initialize entity options, crack-orientation defaults, gap/tier settings and growth limits; mesh and cohesive objects are populated by later calls.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-centity-centity-29"></a>
## `CEntity::~CEntity`

Source: `source/crack_library/source/Entity.cpp:29` through line 32. Scope: `external`. Kind: C++ function/method.

```cpp
CEntity::~CEntity(void)
```

**Purpose (curated from implementation):** Destroy the entity by calling deleteEntity to release its owned mesh, adjacency and cohesive records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-centity-deleteentity-36"></a>
## `CEntity::deleteEntity`

Source: `source/crack_library/source/Entity.cpp:36` through line 65. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::deleteEntity()
```

**Purpose (curated from implementation):** Delete owned node/element objects and their adjacency entries, clear their pointer lists, and release cohesive records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-deletecohesive-67"></a>
## `CEntity::deleteCohesive`

Source: `source/crack_library/source/Entity.cpp:67` through line 83. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::deleteCohesive()
```

**Purpose (curated from implementation):** Delete every cohesive-connection record and its element-index entries, then clear the cohesive list.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-crossproduct-85"></a>
## `CEntity::crossProduct`

Source: `source/crack_library/source/Entity.cpp:85` through line 90. Scope: `external`. Kind: C++ function/method.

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

Source: `source/crack_library/source/Entity.cpp:92` through line 103. Scope: `external`. Kind: C++ function/method.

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

Source: `source/crack_library/source/Entity.cpp:105` through line 128. Scope: `external`. Kind: C++ function/method.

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

<a id="routine-centity-addhexelement-130"></a>
## `CEntity::AddHexElement`

Source: `source/crack_library/source/Entity.cpp:130` through line 150. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::AddHexElement(int noc[])
```

**Purpose (curated from implementation):** Append a hexahedral connectivity record and initialize crack/damage/tier state. The overload with direction vectors also stores the first material vector and their cross product.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element corner-node indices used by the C++ entity; outer Fortran wrappers convert one-based connectivity. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-addhexelement-152"></a>
## `CEntity::AddHexElement`

Source: `source/crack_library/source/Entity.cpp:152` through line 181. Scope: `external`. Kind: C++ function/method.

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

<a id="routine-centity-addneighbor-183"></a>
## `CEntity::AddNeighbor`

Source: `source/crack_library/source/Entity.cpp:183` through line 237. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::AddNeighbor()
```

**Purpose (curated from implementation):** Populate node-to-element incidence and per-element neighbor lists by shared-node traversal, excluding self entries and duplicates.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-isneighbor-239"></a>
## `CEntity::IsNeighbor`

Source: `source/crack_library/source/Entity.cpp:239` through line 252. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsNeighbor(int a,int b)
```

**Purpose (curated from implementation):** Return whether element b is eligible to be appended to element a's neighbor list: false for self or an already listed neighbor, true otherwise. It does not independently test geometric adjacency.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `int a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first element index. (curated from implementation at the stated source location) |
| `b` | `int b` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second element index. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-initcohesive-255"></a>
## `CEntity::InitCohesive`

Source: `source/crack_library/source/Entity.cpp:255` through line 324. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::InitCohesive(int na,double u[3])
```

**Purpose (curated from implementation):** Initialize a candidate crack through element na and spatial point u, establishing nodal plane signs/distances and a cohesive record when element eligibility checks pass.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `u` | `double u[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component spatial crack-initiation point in model length units. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-addcohesive-325"></a>
## `CEntity::AddCohesive`

Source: `source/crack_library/source/Entity.cpp:325` through line 357. Scope: `external`. Kind: C++ function/method.

```cpp
int  CEntity::AddCohesive()
```

**Purpose (curated from implementation):** Operate on the cohesive list. The no-argument overload propagates the newest seed, updates zones/tiers/distances and returns its resulting list size or failure; the indexed overload appends one element entry using current nodal signs/distances and supplied tier.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-centity-addcohesiveelement-359"></a>
## `CEntity::AddCohesiveElement`

Source: `source/crack_library/source/Entity.cpp:359` through line 441. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::AddCohesiveElement(int nc,int opt)
```

**Purpose (curated from implementation):** Traverse a crack's cohesive element list and append eligible neighboring elements, updating signed-distance state and applying insertion/growth, tier and damage restrictions; opt selects insertion versus existing-crack growth.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `opt` | `int opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Mode flag: zero inserts a new crack, one grows an existing crack in this implementation. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-signdt-444"></a>
## `CEntity::signDT`

Source: `source/crack_library/source/Entity.cpp:444` through line 462. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::signDT(double Xp[8][3],double p[3],double norm[3],int sign[8],double dt[8])
```

**Purpose (curated from implementation):** For unsigned element nodes compute absolute distance to the plane through p with normal norm and assign the side sign; preserve already signed nodes. Near-zero distance uses a fixed side convention.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Xp` | `double Xp[8][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element corner coordinates; three real components per corner. (curated from implementation at the stated source location) |
| `p` | `double p[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component input position; in signDT this is a point on the crack plane. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component crack normal, input or output according to the routine body. (curated from implementation at the stated source location) |
| `sign` | `int sign[8]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element-corner side-sign array; zero denotes a node whose side is not yet assigned. (curated from implementation at the stated source location) |
| `dt` | `double dt[8]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nodal distance array updated by plane-distance evaluation; length is the element corner count. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-reset-464"></a>
## `CEntity::Reset`

Source: `source/crack_library/source/Entity.cpp:464` through line 498. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::Reset(int nc)
```

**Purpose (curated from implementation):** Undo new element/nodal state associated with the selected cohesive record, delete that record's entries and remove the record from the list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-iscohesive-501"></a>
## `CEntity::IsCohesive`

Source: `source/crack_library/source/Entity.cpp:501` through line 520. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsCohesive(int na)
```

**Purpose (curated from implementation):** Return true when an element edge has opposite endpoint plane signs, indicating that the current signed plane cuts the element.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-setcohesive-522"></a>
## `CEntity::SetCohesive`

Source: `source/crack_library/source/Entity.cpp:522` through line 596. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetCohesive(CIdx *c)
```

**Purpose (curated from implementation):** Propagate a crack plane into the indexed element using an existing crossed edge, local/parent normal orientation and interpolated intersection point; update nodal signs and distances.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `c` | `CIdx *c` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Cohesive element-entry pointer containing element index, parent, normal, tier and signed-distance data. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-isapplied-598"></a>
## `CEntity::IsApplied`

Source: `source/crack_library/source/Entity.cpp:598` through line 611. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsApplied(int nc,int na)
```

**Purpose (curated from implementation):** Return true when element na already appears in cohesive record nc, preventing duplicate entries.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-zoneextending-612"></a>
## `CEntity::zoneExtending`

Source: `source/crack_library/source/Entity.cpp:612` through line 664. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::zoneExtending(int nc,int ibeg,int zone,int it)
```

**Purpose (curated from implementation):** Append neighboring elements to a selected crack's buffer/zone list, with supplied zone and tier, starting from entry ibeg and skipping already marked elements.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |
| `ibeg` | `int ibeg` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Starting entry offset within the selected cohesive record. (curated from implementation at the stated source location) |
| `zone` | `int zone` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zone label assigned to appended neighbor entries. (curated from implementation at the stated source location) |
| `it` | `int it` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Target neighbor tier/extension limit used by this pass. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-getnormal-667"></a>
## `CEntity::getNormal`

Source: `source/crack_library/source/Entity.cpp:667` through line 740. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::getNormal(int na,double norm[3],double Xp[8][3])
```

**Purpose (curated from implementation):** Collect the element node coordinates and determine its crack normal from the chosen orientation mode: averaged nodal/element material vectors, fixed global normal, or evolving stored normal.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component crack normal, input or output according to the routine body. (curated from implementation at the stated source location) |
| `Xp` | `double Xp[8][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element corner coordinates; three real components per corner. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-adjustangle-742"></a>
## `CEntity::adjustAngle`

Source: `source/crack_library/source/Entity.cpp:742` through line 757. Scope: `external`. Kind: C++ function/method.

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

<a id="routine-centity-growcohesivei-761"></a>
## `CEntity::GrowCohesiveI`

Source: `source/crack_library/source/Entity.cpp:761` through line 807. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::GrowCohesiveI()
```

**Purpose (curated from implementation):** Run the multi-crack growth workflow that permits turning/merging, rebuilding distance, damage-zone, partition and nodal-zone information after propagation.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-predt-809"></a>
## `CEntity::preDt`

Source: `source/crack_library/source/Entity.cpp:809` through line 874. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::preDt(int nc)
```

**Purpose (curated from implementation):** Reset temporary nodal signs/zones/distances and element zone markers, then restore the selected crack's stored normal/distance data for a fresh propagation pass.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-precv-876"></a>
## `CEntity::preCV`

Source: `source/crack_library/source/Entity.cpp:876` through line 896. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::preCV()
```

**Purpose (curated from implementation):** Copy crack-normal vectors stored in cohesive entries back into the corresponding element records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-predamage-898"></a>
## `CEntity::preDamage`

Source: `source/crack_library/source/Entity.cpp:898` through line 921. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::preDamage()
```

**Purpose (curated from implementation):** Reset temporary nodal crack data and rebuild element marks from damage-zone membership, clearing zone labels outside the retained damage zone.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-settierlevel-923"></a>
## `CEntity::SetTierLevel`

Source: `source/crack_library/source/Entity.cpp:923` through line 946. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetTierLevel()
```

**Purpose (curated from implementation):** Transfer the minimum applicable cohesive-entry tier onto each element. The no-argument overload visits all crack records; the integer overload visits records through index n.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-setdtvalue-949"></a>
## `CEntity::SetDtValue`

Source: `source/crack_library/source/Entity.cpp:949` through line 1001. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetDtValue()
```

**Purpose (curated from implementation):** Rebuild element marks and node-twin flags, then transfer stored cohesive signed-distance information to shared node records.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-mysetcv-1003"></a>
## `CEntity::mySetCV`

Source: `source/crack_library/source/Entity.cpp:1003` through line 1039. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::mySetCV(int n)
```

**Purpose (curated from implementation):** Update element crack-normal vectors at requested tier n using neighboring normals, while clearing remote normals beyond the gap region and preserving the protected damage zone.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element buffer tier whose normal vectors are updated. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-updatecv-1041"></a>
## `CEntity::updateCV`

Source: `source/crack_library/source/Entity.cpp:1041` through line 1061. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::updateCV()
```

**Purpose (curated from implementation):** Copy current element crack-normal vectors into their corresponding cohesive-list entries.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-corecohesive-1063"></a>
## `CEntity::coreCohesive`

Source: `source/crack_library/source/Entity.cpp:1063` through line 1080. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::coreCohesive(int nc)
```

**Purpose (curated from implementation):** Remove and delete every nonzero-tier entry from cohesive record nc, retaining only its tier-zero core.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-setdamagezone-1082"></a>
## `CEntity::SetDamageZone`

Source: `source/crack_library/source/Entity.cpp:1082` through line 1103. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetDamageZone(int nc)
```

**Purpose (curated from implementation):** Construct the selected crack's surrounding damage/buffer zones by neighbor extension over nGap tiers, with zone behavior controlled by nTier.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-getnewnormal-1106"></a>
## `CEntity::getNewNormal`

Source: `source/crack_library/source/Entity.cpp:1106` through line 1130. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::getNewNormal(int na,double norm[3])
```

**Purpose (curated from implementation):** Return an element's existing nonzero crack normal; otherwise average neighboring stored normals, normalize, and store the reconstructed normal on the element.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `norm` | `double norm[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component crack normal, input or output according to the routine body. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-extendsegment-1132"></a>
## `CEntity::ExtendSegment`

Source: `source/crack_library/source/Entity.cpp:1132` through line 1200. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::ExtendSegment(int nc)
```

**Purpose (curated from implementation):** Restore current crack-entry signs/distances to nodes and extend its signed segment information into neighboring buffer elements.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-partition-1202"></a>
## `CEntity::parTition`

Source: `source/crack_library/source/Entity.cpp:1202` through line 1234. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::parTition()
```

**Purpose (curated from implementation):** Reset element zone labels, reserve the base/damage region, and recursively label contiguous buffer-region components with distinct zone IDs.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-segmentation-1236"></a>
## `CEntity::Segmentation`

Source: `source/crack_library/source/Entity.cpp:1236` through line 1257. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::Segmentation(int na,int nz)
```

**Purpose (curated from implementation):** Recursively label eligible neighboring buffer elements with zone nz, subject to gap/tier limits and the IsContiguous connectivity test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `nz` | `int nz` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Integer connected-component zone label assigned recursively. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-iscontiguous-1259"></a>
## `CEntity::IsContiguous`

Source: `source/crack_library/source/Entity.cpp:1259` through line 1279. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsContiguous(int na,int nb)
```

**Purpose (curated from implementation):** Count shared corner nodes of two elements and return true when more than one node is shared. This tests shared-edge-or-more connectivity, despite an older face-connection comment.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `nb` | `int nb` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based neighboring/second element index. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-myfillmultizone-1281"></a>
## `CEntity::myFillMultiZone`

Source: `source/crack_library/source/Entity.cpp:1281` through line 1346. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::myFillMultiZone()
```

**Purpose (curated from implementation):** Rebuild nodal zone labels from partitioned elements, fill zone labels along each crack, and adjust remote/merged zone assignments.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-myfill-1348"></a>
## `CEntity::myFill`

Source: `source/crack_library/source/Entity.cpp:1348` through line 1399. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::myFill(CConn *a)
```

**Purpose (curated from implementation):** Repeatedly propagate an existing nodal zone across same-sign element edges within the supplied crack record until no further node label changes.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CConn *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer to the cohesive connection whose element-entry list is traversed. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-mergezone-1403"></a>
## `CEntity::mergeZone`

Source: `source/crack_library/source/Entity.cpp:1403` through line 1428. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::mergeZone(int nc)
```

**Purpose (curated from implementation):** Merge nodal zone labels. The single-crack-index form finds compatible boundary-zone pairs within that crack and merges them repeatedly; the two-zone form replaces every node labeled zj with zi.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Parameter meaning is not independently established by the signature. Refer to the class purpose and implementation. |

Return type: `void`.

<a id="routine-centity-ismerged-1430"></a>
## `CEntity::IsMerged`

Source: `source/crack_library/source/Entity.cpp:1430` through line 1463. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsMerged(int na,int mp[2],int sign[])
```

**Purpose (curated from implementation):** Detect distinct nonzero nodal zones joined by a same-sign exposed element edge; return the pair in mp and true when a merge is indicated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |
| `mp` | `int mp[2]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output pair of nodal zone labels identified for merging. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element-corner side-sign array; zero denotes a node whose side is not yet assigned. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-isedge-1465"></a>
## `CEntity::IsEdge`

Source: `source/crack_library/source/Entity.cpp:1465` through line 1476. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsEdge(int n1,int n2,int na)
```

**Purpose (curated from implementation):** Return true when the node pair is not a shared edge of any neighboring element, identifying an exposed edge relative to the stored neighbor list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n1` | `int n1` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first node index for the exposed-edge test. (curated from implementation at the stated source location) |
| `n2` | `int n2` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second node index for the exposed-edge test. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-mergezone-1478"></a>
## `CEntity::mergezone`

Source: `source/crack_library/source/Entity.cpp:1478` through line 1490. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::mergezone(int zi,int zj)
```

**Purpose (curated from implementation):** Merge nodal zone labels. The single-crack-index form finds compatible boundary-zone pairs within that crack and merges them repeatedly; the two-zone form replaces every node labeled zj with zi.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `zi` | `int zi` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nodal zone label to retain. (curated from implementation at the stated source location) |
| `zj` | `int zj` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Nodal zone label to replace by zi. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-removeidlecrack-1492"></a>
## `CEntity::RemoveIdleCrack`

Source: `source/crack_library/source/Entity.cpp:1492` through line 1531. Scope: `external`. Kind: C++ function/method.

```cpp
int CEntity::RemoveIdleCrack()
```

**Purpose (curated from implementation):** Delete cohesive records whose elements all satisfy IsRemovable, then rebuild affected crack geometry/zones; return the implementation's removal status, with -1 when no removal occurs.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-centity-isremovable-1533"></a>
## `CEntity::IsRemovable`

Source: `source/crack_library/source/Entity.cpp:1533` through line 1549. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsRemovable(CConn *a)
```

**Purpose (curated from implementation):** Return true when every element in the supplied crack record has damage no greater than the entity's dmax cutoff.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CConn *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer to the cohesive connection whose element-entry list is traversed. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-settruedt-1551"></a>
## `CEntity::SetTrueDt`

Source: `source/crack_library/source/Entity.cpp:1551` through line 1574. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetTrueDt()
```

**Purpose (curated from implementation):** Recompute nodal crack distances for the first three element tiers and clamp remaining negative sentinel distances to zero. The indexed overload performs the plane/tip distance reconstruction for one element and tier.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-settruedt-1576"></a>
## `CEntity::SetTrueDt`

Source: `source/crack_library/source/Entity.cpp:1576` through line 1652. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetTrueDt(int n,int tier)
```

**Purpose (curated from implementation):** Recompute nodal crack distances for the first three element tiers and clamp remaining negative sentinel distances to zero. The indexed overload performs the plane/tip distance reconstruction for one element and tier.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based mesh-element index for the indexed distance-reconstruction overload. (curated from implementation at the stated source location) |
| `tier` | `int tier` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Crack-buffer tier associated with the element/entry. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-issharededge-1654"></a>
## `CEntity::IsSharedEdge`

Source: `source/crack_library/source/Entity.cpp:1654` through line 1692. Scope: `external`. Kind: C++ function/method.

```cpp
bool CEntity::IsSharedEdge(int id,int jd,int na)
```

**Purpose (curated from implementation):** Check whether two node indices appear as an actual edge of the specified hexahedral element using its local edge table.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `id` | `int id` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based first node index for edge membership testing. (curated from implementation at the stated source location) |
| `jd` | `int jd` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based second node index for edge membership testing. (curated from implementation at the stated source location) |
| `na` | `int na` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based element index in the entity mesh list. (curated from implementation at the stated source location) |

Return type: `bool`.

<a id="routine-centity-modifyzone0-1694"></a>
## `CEntity::ModifyZone0`

Source: `source/crack_library/source/Entity.cpp:1694` through line 1711. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::ModifyZone0()
```

**Purpose (curated from implementation):** Force the nodes of every zone-zero element back to nodal zone zero.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-tempresetzone-1713"></a>
## `CEntity::TempResetZone`

Source: `source/crack_library/source/Entity.cpp:1713` through line 1755. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::TempResetZone()
```

**Purpose (curated from implementation):** Apply the temporary two-side zone convention by merging higher zone IDs into zones 1/2 based on the seed crack signs and assigning negative distance on zone 1.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-getsignzone0-1757"></a>
## `CEntity::getSignZone0`

Source: `source/crack_library/source/Entity.cpp:1757` through line 1768. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::getSignZone0(CHex *a)
```

**Purpose (curated from implementation):** Read an element's node zone/distance values into local temporaries; the shown body has no state mutation or returned result.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CHex *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Pointer to the mesh element whose nodal zone/distance values are read. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-initdt-1770"></a>
## `CEntity::InitDt`

Source: `source/crack_library/source/Entity.cpp:1770` through line 1795. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::InitDt()
```

**Purpose (curated from implementation):** Reset all nodal and element crack-distance, side, twin, mark, tier, damage and normal fields to their initial sentinel/default state.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-addcohesive-1797"></a>
## `CEntity::AddCohesive`

Source: `source/crack_library/source/Entity.cpp:1797` through line 1833. Scope: `external`. Kind: C++ function/method.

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

<a id="routine-centity-updatevector-1834"></a>
## `CEntity::updateVector`

Source: `source/crack_library/source/Entity.cpp:1834` through line 1858. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::updateVector()
```

**Purpose (curated from implementation):** When orientation mode oriCrack equals 2, refresh stored cohesive normals from current element normals; otherwise return without changes.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.

<a id="routine-centity-growcohesiveii-1860"></a>
## `CEntity::GrowCohesiveII`

Source: `source/crack_library/source/Entity.cpp:1860` through line 1909. Scope: `external`. Kind: C++ function/method.

```cpp
int CEntity::GrowCohesiveII()
```

**Purpose (curated from implementation):** Run growth of multiple existing cracks without merging: update nearby damage, process each crack, rebuild tiers/zones/distances and return the largest growth increment or -1 for an empty crack list.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `int`.

<a id="routine-centity-premark-1911"></a>
## `CEntity::preMark`

Source: `source/crack_library/source/Entity.cpp:1911` through line 1955. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::preMark(int nc)
```

**Purpose (curated from implementation):** Prepare one crack for growth by preserving other cracks as protected marks, trimming/rebuilding their damage zones and initializing temporary nodal data.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-dzonecohesive-1956"></a>
## `CEntity::dzoneCohesive`

Source: `source/crack_library/source/Entity.cpp:1956` through line 1974. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::dzoneCohesive(int nc)
```

**Purpose (curated from implementation):** Delete cohesive entries whose corresponding element is outside damage zone 1, retaining only the protected zone subset.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-growcohesive-1975"></a>
## `CEntity::growCohesive`

Source: `source/crack_library/source/Entity.cpp:1975` through line 2008. Scope: `external`. Kind: C++ function/method.

```cpp
int CEntity::growCohesive(int nc)
```

**Purpose (curated from implementation):** Restore one crack's stored element/nodal geometry, invoke the existing-crack propagation pass, and return the increase in its cohesive entry count.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nc` | `int nc` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based cohesive/crack record index in Cohesive_list. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-centity-settierlevel-2010"></a>
## `CEntity::SetTierLevel`

Source: `source/crack_library/source/Entity.cpp:2010` through line 2031. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::SetTierLevel(int n)
```

**Purpose (curated from implementation):** Transfer the minimum applicable cohesive-entry tier onto each element. The no-argument overload visits all crack records; the integer overload visits records through index n.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `n` | `int n` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Inclusive zero-based final cohesive-record index to inspect. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-flipnorm-2033"></a>
## `CEntity::flipNorm`

Source: `source/crack_library/source/Entity.cpp:2033` through line 2056. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::flipNorm(double pn[],double n[])
```

**Purpose (curated from implementation):** Align n to reference pn: reverse n when their dot product is negative, then replace n by pn when their remaining alignment is below 0.7071.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `pn` | `double pn[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component reference normal for orientation alignment. (curated from implementation at the stated source location) |
| `n` | `double n[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Three-component normal changed in place to align with reference pn. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-centity-updatemicdmg-2058"></a>
## `CEntity::updateMicDmg`

Source: `source/crack_library/source/Entity.cpp:2058` through line 2086. Scope: `external`. Kind: C++ function/method.

```cpp
void CEntity::updateMicDmg()
```

**Purpose (curated from implementation):** Inspect nodes of tier-1/2 cohesive elements and set the element damage flag to 1 when any associated nodal damage exceeds 0.9.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `void`.
