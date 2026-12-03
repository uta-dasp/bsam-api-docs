# `source/crack_library/include/Entity.h`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `45f73cd1f92f5ab2bd6c45f835c91624611984c6c14ba359318d3fe690e086c9`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 97 | `CEntity(void);` |
| 98 | `int AddCohesive();` |
| 99 | `int RemoveIdleCrack();` |
| 100 | `void AddNocCoor(double p[3],double nv1[3],double nv2[3]);` |
| 101 | `void AddHexElement(int noc[]);` |
| 102 | `void AddHexElement(int noc[],double nv1[],double nv2[]);` |
| 103 | `void deleteEntity();` |
| 104 | `void AddNeighbor();` |
| 105 | `void GrowCohesiveI();` |
| 106 | `int GrowCohesiveII();` |
| 107 | `void deleteCohesive();` |
| 108 | `void SetTrueDt();` |
| 109 | `void TempResetZone();` |
| 110 | `bool InitCohesive(int na,double u[3]);` |
| 111 | `void InitDt();` |
| 112 | `bool AddCohesive(int nc,int na,int tier);` |
| 113 | `void updateVector();` |
| 145 | `~CEntity(void);` |
| 149 | `bool AddCohesiveElement(int nc,int opt);` |
| 150 | `void SetDamageZone(int nc);` |
| 151 | `void coreCohesive(int nc);` |
| 152 | `void dzoneCohesive(int nc);` |
| 153 | `void ExtendSegment(int nc);` |
| 154 | `void parTition();` |
| 155 | `void myFillMultiZone();` |
| 156 | `void SetDtValue();` |
| 157 | `void mySetCV(int n);` |
| 158 | `int growCohesive(int nc);` |
| 159 | `void updateCV();` |
| 160 | `void preDt(int nc);` |
| 161 | `void preCV();` |
| 162 | `void preDamage();` |
| 163 | `void preMark(int nc);` |
| 164 | `bool IsNeighbor(int a,int b);` |
| 165 | `bool IsRemovable(CConn *a);` |
| 166 | `void SetTierLevel();` |
| 167 | `void SetTierLevel(int n);` |
| 169 | `void Reset(int nc);` |
| 170 | `void SetCohesive(CIdx *c);` |
| 171 | `void zoneExtending(int nc,int ibeg,int zone,int it);` |
| 172 | `void Segmentation(int na,int nz);` |
| 173 | `void myFill(CConn *a);` |
| 174 | `void mergeZone(int nc);` |
| 175 | `void SetTrueDt(int n,int tier);` |
| 176 | `bool IsApplied(int nc,int na);` |
| 177 | `bool IsCohesive(int na);` |
| 179 | `void getNormal(int na,double norm[3],double Xp[8][3]);` |
| 180 | `void signDT(double Xp[8][3],double p[3],double norm[3],int sign[8],double dt[8]);` |
| 181 | `void crossProduct(double v1[],double v2[],double v3[]);` |
| 182 | `void normalize(double v[]);` |
| 183 | `void adjustAngle(double a,double nz[3],double nx[3]);` |
| 184 | `void getNewNormal(int na,double norm[3]);` |
| 185 | `void mergezone(int zi,int zj);` |
| 186 | `bool IsContiguous(int na,int nb);` |
| 187 | `bool IsSharedEdge(int id,int jd,int na);` |
| 188 | `bool IsMerged(int na,int mp[2],int sign[]);` |
| 189 | `bool IsEdge(int n1,int n2,int na);` |
| 193 | `void ModifyZone0();` |
| 194 | `void getSignZone0(CHex *a);` |
| 195 | `void flipNorm(double pn[],double n[]);` |
| 196 | `void updateMicDmg();` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CIdx](#routine-cidx-15) | `CIdx` | 15 |
| [~CIdx](#routine-cidx-24) | `CIdx` | 24 |
| [CNoc](#routine-cnoc-34) | `CNoc` | 34 |
| [~CNoc](#routine-cnoc-45) | `CNoc` | 45 |
| [CConn](#routine-cconn-55) | `CConn` | 55 |
| [~CConn](#routine-cconn-62) | `CConn` | 62 |
| [CHex](#routine-chex-72) | `CHex` | 72 |
| [~CHex](#routine-chex-87) | `CHex` | 87 |

<a id="routine-cidx-15"></a>
## `CIdx`

Source: `source/crack_library/include/Entity.h:15` through line 15. Scope: `CIdx`. Kind: C++ function/method.

```cpp
CIdx()
```

**Purpose (curated from implementation):** Empty-body constructor for integer element/neighborhood reference and crack bookkeeping record. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cidx-24"></a>
## `~CIdx`

Source: `source/crack_library/include/Entity.h:24` through line 24. Scope: `CIdx`. Kind: C++ function/method.

```cpp
~CIdx()
```

**Purpose (curated from implementation):** Empty-body destructor for integer element/neighborhood reference and crack bookkeeping record. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cnoc-34"></a>
## `CNoc`

Source: `source/crack_library/include/Entity.h:34` through line 34. Scope: `CNoc`. Kind: C++ function/method.

```cpp
CNoc()
```

**Purpose (curated from implementation):** Empty-body constructor for node geometry, material directions and crack/adjacency lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cnoc-45"></a>
## `~CNoc`

Source: `source/crack_library/include/Entity.h:45` through line 45. Scope: `CNoc`. Kind: C++ function/method.

```cpp
~CNoc()
```

**Purpose (curated from implementation):** Empty-body destructor for node geometry, material directions and crack/adjacency lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cconn-55"></a>
## `CConn`

Source: `source/crack_library/include/Entity.h:55` through line 55. Scope: `CConn`. Kind: C++ function/method.

```cpp
CConn()
```

**Purpose (curated from implementation):** Empty-body constructor for cohesive/crack connection containing element-reference lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cconn-62"></a>
## `~CConn`

Source: `source/crack_library/include/Entity.h:62` through line 62. Scope: `CConn`. Kind: C++ function/method.

```cpp
~CConn()
```

**Purpose (curated from implementation):** Empty-body destructor for cohesive/crack connection containing element-reference lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-chex-72"></a>
## `CHex`

Source: `source/crack_library/include/Entity.h:72` through line 72. Scope: `CHex`. Kind: C++ function/method.

```cpp
CHex()
```

**Purpose (curated from implementation):** Empty-body constructor for hexahedral element geometry/connectivity and crack state. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-chex-87"></a>
## `~CHex`

Source: `source/crack_library/include/Entity.h:87` through line 87. Scope: `CHex`. Kind: C++ function/method.

```cpp
~CHex()
```

**Purpose (curated from implementation):** Empty-body destructor for hexahedral element geometry/connectivity and crack state. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.
