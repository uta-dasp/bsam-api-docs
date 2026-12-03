# `source/crack_library_reduced_spacing/include/Entity.h`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `1acf589bb7a6d13c8dfd361d78449c09828f7b50909bad070fb1d9850c28277a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

Extraction notes: Tree-sitter reports syntax recovery; inspect preprocessor/compiler-specific declarations.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 146 | `CEntity(void);` |
| 147 | `void AddNocCoor(double p[3],double nv1[3],double nv2[3]);` |
| 148 | `void AddHexElement(int noc[]);` |
| 149 | `void AddHexElement(int noc[],double nv1[],double nv2[]);` |
| 150 | `void deleteEntity();` |
| 151 | `void AddNeighbor();` |
| 152 | `void AddTetElement(int noc[], int moc[]);` |
| 153 | `void AddTetElement(int noc[], int moc[], double nv1[], double nv2[]);` |
| 154 | `bool IsNeighbor(int a, int b);` |
| 182 | `~CEntity(void);` |
| 184 | `void crossProduct(double v1[],double v2[],double v3[]);` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CIdx](#routine-cidx-17) | `CIdx` | 17 |
| [~CIdx](#routine-cidx-19) | `CIdx` | 19 |
| [CEle](#routine-cele-48) | `CEle` | 48 |
| [~CEle](#routine-cele-57) | `CEle` | 57 |
| [CNoc](#routine-cnoc-67) | `CNoc` | 67 |
| [~CNoc](#routine-cnoc-76) | `CNoc` | 76 |
| [CC3D8](#routine-cc3d8-87) | `CC3D8` | 87 |
| [~CC3D8](#routine-cc3d8-101) | `CC3D8` | 101 |
| [CC3D10](#routine-cc3d10-107) | `CC3D10` | 107 |
| [~CC3D10](#routine-cc3d10-117) | `CC3D10` | 117 |
| [CDZone](#routine-cdzone-128) | `CDZone` | 128 |
| [~CDZone](#routine-cdzone-136) | `CDZone` | 136 |

<a id="routine-cidx-17"></a>
## `CIdx`

Source: `source/crack_library_reduced_spacing/include/Entity.h:17` through line 17. Scope: `CIdx`. Kind: C++ function/method.

```cpp
CIdx()
```

**Purpose (curated from implementation):** Empty-body constructor for integer element/neighborhood reference and crack bookkeeping record. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cidx-19"></a>
## `~CIdx`

Source: `source/crack_library_reduced_spacing/include/Entity.h:19` through line 19. Scope: `CIdx`. Kind: C++ function/method.

```cpp
~CIdx()
```

**Purpose (curated from implementation):** Empty-body destructor for integer element/neighborhood reference and crack bookkeeping record. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cele-48"></a>
## `CEle`

Source: `source/crack_library_reduced_spacing/include/Entity.h:48` through line 48. Scope: `CEle`. Kind: C++ function/method.

```cpp
CEle()
```

**Purpose (curated from implementation):** Empty-body constructor for per-crack element record with crack ID, tier, normal and failure data. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cele-57"></a>
## `~CEle`

Source: `source/crack_library_reduced_spacing/include/Entity.h:57` through line 57. Scope: `CEle`. Kind: C++ function/method.

```cpp
~CEle()
```

**Purpose (curated from implementation):** Empty-body destructor for per-crack element record with crack ID, tier, normal and failure data. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cnoc-67"></a>
## `CNoc`

Source: `source/crack_library_reduced_spacing/include/Entity.h:67` through line 67. Scope: `CNoc`. Kind: C++ function/method.

```cpp
CNoc()
```

**Purpose (curated from implementation):** Empty-body constructor for node geometry, material directions and crack/adjacency lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cnoc-76"></a>
## `~CNoc`

Source: `source/crack_library_reduced_spacing/include/Entity.h:76` through line 76. Scope: `CNoc`. Kind: C++ function/method.

```cpp
~CNoc()
```

**Purpose (curated from implementation):** Empty-body destructor for node geometry, material directions and crack/adjacency lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cc3d8-87"></a>
## `CC3D8`

Source: `source/crack_library_reduced_spacing/include/Entity.h:87` through line 87. Scope: `CC3D8`. Kind: C++ function/method.

```cpp
CC3D8()
```

**Purpose (curated from implementation):** Empty-body constructor for reduced-spacing eight-node element and per-crack lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cc3d8-101"></a>
## `~CC3D8`

Source: `source/crack_library_reduced_spacing/include/Entity.h:101` through line 101. Scope: `CC3D8`. Kind: C++ function/method.

```cpp
~CC3D8()
```

**Purpose (curated from implementation):** Empty-body destructor for reduced-spacing eight-node element and per-crack lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cc3d10-107"></a>
## `CC3D10`

Source: `source/crack_library_reduced_spacing/include/Entity.h:107` through line 107. Scope: `CC3D10`. Kind: C++ function/method.

```cpp
CC3D10()
```

**Purpose (curated from implementation):** Empty-body constructor for reduced-spacing tetrahedral corner/midside connectivity and per-crack lists. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cc3d10-117"></a>
## `~CC3D10`

Source: `source/crack_library_reduced_spacing/include/Entity.h:117` through line 117. Scope: `CC3D10`. Kind: C++ function/method.

```cpp
~CC3D10()
```

**Purpose (curated from implementation):** Empty-body destructor for reduced-spacing tetrahedral corner/midside connectivity and per-crack lists. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cdzone-128"></a>
## `CDZone`

Source: `source/crack_library_reduced_spacing/include/Entity.h:128` through line 128. Scope: `CDZone`. Kind: C++ function/method.

```cpp
CDZone()
```

**Purpose (curated from implementation):** Empty-body constructor for crack identifier/failure mode and its element-record list. Scalar/array numeric members are not initialized here; member containers receive their own default construction. Initialization routines must fill required fields before use.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cdzone-136"></a>
## `~CDZone`

Source: `source/crack_library_reduced_spacing/include/Entity.h:136` through line 136. Scope: `CDZone`. Kind: C++ function/method.

```cpp
~CDZone()
```

**Purpose (curated from implementation):** Empty-body destructor for crack identifier/failure mode and its element-record list. Member containers are destroyed, but their raw-pointer target objects are not recursively deleted by this body; explicit entity/crack cleanup handles owned allocations.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.
