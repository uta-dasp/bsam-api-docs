# `source/crack_library_tet/include/EntityTet.h`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `dd8e5f40f1981c4e2f0890ee334014ba1317a2ac55d803929f18204133c1747e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 98 | `CEntity(void);` |
| 99 | `int AddCohesive();` |
| 100 | `int RemoveIdleCrack();` |
| 101 | `void AddNocCoor(double p[3],double nv1[3],double nv2[3]);` |
| 102 | `void AddTetElement(int noc[],int moc[]);` |
| 103 | `void AddTetElement(int noc[], int moc[], double nv1[], double nv2[]);` |
| 104 | `void deleteEntity();` |
| 105 | `void AddNeighbor();` |
| 106 | `void GrowCohesiveI();` |
| 107 | `int GrowCohesiveII();` |
| 108 | `void deleteCohesive();` |
| 109 | `void SetTrueDt();` |
| 110 | `void TempResetZone();` |
| 111 | `bool InitCohesive(int na,double u[3]);` |
| 112 | `bool InitCohesiveT(int na, double u[3]);` |
| 113 | `void InitDt();` |
| 114 | `bool AddCohesive(int nc, int na, int tier);` |
| 115 | `void updateVector();` |
| 146 | `~CEntity(void);` |
| 150 | `bool AddCohesiveElement(int nc,int opt);` |
| 151 | `void SetDamageZone(int nc);` |
| 152 | `void coreCohesive(int nc);` |
| 153 | `void dzoneCohesive(int nc);` |
| 154 | `void ExtendSegment(int nc);` |
| 155 | `void parTition();` |
| 156 | `void myFillMultiZone();` |
| 157 | `void SetDtValue();` |
| 158 | `void mySetCV(int n);` |
| 159 | `int growCohesive(int nc);` |
| 160 | `void updateCV();` |
| 161 | `void preDt(int nc);` |
| 162 | `void preCV();` |
| 163 | `void preDamage();` |
| 164 | `void preMark(int nc);` |
| 165 | `bool IsNeighbor(int a, int b);` |
| 166 | `bool IsRemovable(CConn* a);` |
| 167 | `void SetTierLevel();` |
| 168 | `void SetTierLevel(int n);` |
| 170 | `void Reset(int nc);` |
| 171 | `void SetCohesiveT(CIdx *c);` |
| 172 | `void zoneExtendingT(int nc,int ibeg,int zone,int it);` |
| 173 | `void Segmentation(int na,int nz);` |
| 174 | `void myFillT(CConn *a);` |
| 175 | `void mergeZoneT(int nc);` |
| 176 | `void SetTrueDtT(int n,int tier);` |
| 177 | `bool IsApplied(int nc, int na);` |
| 178 | `bool IsCohesive(int na);` |
| 180 | `void getNormal(int na,double norm[3],double Xp[][3]);` |
| 181 | `void signDT(double Xp[][3],double p[3],double norm[3],int sign[],double dt[]);` |
| 182 | `void crossProduct(double v1[],double v2[],double v3[]);` |
| 183 | `void normalize(double v[]);` |
| 184 | `void adjustAngle(double a,double nz[3],double nx[3]);` |
| 185 | `void getNewNormal(int na,double norm[3]);` |
| 186 | `void mergezone(int zi,int zj);` |
| 187 | `bool IsContiguous(int na, int nb);` |
| 188 | `bool IsSharedEdgeT(int id, int jd, int na);` |
| 189 | `bool IsMergedT(int na, int mp[2], int sign[]);` |
| 190 | `bool IsEdgeT(int n1, int n2, int na);` |
| 194 | `void ModifyZone0();` |
| 195 | `void getSignZone0(CTet *a);` |
| 196 | `void flipNorm(double pn[],double n[]);` |
| 197 | `void updateMicDmg();` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CIdx](#routine-cidx-16) | `CIdx` | 16 |
| [~CIdx](#routine-cidx-25) | `CIdx` | 25 |
| [CNoc](#routine-cnoc-35) | `CNoc` | 35 |
| [~CNoc](#routine-cnoc-46) | `CNoc` | 46 |
| [CConn](#routine-cconn-56) | `CConn` | 56 |
| [~CConn](#routine-cconn-63) | `CConn` | 63 |
| [CTet](#routine-ctet-73) | `CTet` | 73 |
| [~CTet](#routine-ctet-88) | `CTet` | 88 |

<a id="routine-cidx-16"></a>
## `CIdx`

Source: `source/crack_library_tet/include/EntityTet.h:16` through line 16. Scope: `CIdx`. Kind: C++ function/method.

```cpp
CIdx()
```

**Purpose (curated from implementation):** Empty-body constructor for integer element/neighborhood reference and crack bookkeeping record. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cidx-25"></a>
## `~CIdx`

Source: `source/crack_library_tet/include/EntityTet.h:25` through line 25. Scope: `CIdx`. Kind: C++ function/method.

```cpp
~CIdx()
```

**Purpose (curated from implementation):** Empty-body destructor for integer element/neighborhood reference and crack bookkeeping record. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cnoc-35"></a>
## `CNoc`

Source: `source/crack_library_tet/include/EntityTet.h:35` through line 35. Scope: `CNoc`. Kind: C++ function/method.

```cpp
CNoc()
```

**Purpose (curated from implementation):** Empty-body constructor for node geometry, material directions and crack/adjacency lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cnoc-46"></a>
## `~CNoc`

Source: `source/crack_library_tet/include/EntityTet.h:46` through line 46. Scope: `CNoc`. Kind: C++ function/method.

```cpp
~CNoc()
```

**Purpose (curated from implementation):** Empty-body destructor for node geometry, material directions and crack/adjacency lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cconn-56"></a>
## `CConn`

Source: `source/crack_library_tet/include/EntityTet.h:56` through line 56. Scope: `CConn`. Kind: C++ function/method.

```cpp
CConn()
```

**Purpose (curated from implementation):** Empty-body constructor for cohesive/crack connection containing element-reference lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cconn-63"></a>
## `~CConn`

Source: `source/crack_library_tet/include/EntityTet.h:63` through line 63. Scope: `CConn`. Kind: C++ function/method.

```cpp
~CConn()
```

**Purpose (curated from implementation):** Empty-body destructor for cohesive/crack connection containing element-reference lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-ctet-73"></a>
## `CTet`

Source: `source/crack_library_tet/include/EntityTet.h:73` through line 73. Scope: `CTet`. Kind: C++ function/method.

```cpp
CTet()
```

**Purpose (curated from implementation):** Empty-body constructor for tetrahedral element geometry/connectivity and crack state. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-ctet-88"></a>
## `~CTet`

Source: `source/crack_library_tet/include/EntityTet.h:88` through line 88. Scope: `CTet`. Kind: C++ function/method.

```cpp
~CTet()
```

**Purpose (curated from implementation):** Empty-body destructor for tetrahedral element geometry/connectivity and crack state. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.
