# `source/crack_library_reduced_spacing/source/CStepConvert.cpp`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `9c34ccfa38440e13c25d82f7f9432c49f05489286889897a55f7b1f9dd215e8b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CStepConvert::CStepConvert](#routine-cstepconvert-cstepconvert-6) | `crack_library_reduced_spacing` | 6 |
| [CStepConvert::~CStepConvert](#routine-cstepconvert-cstepconvert-11) | `crack_library_reduced_spacing` | 11 |
| [CStepConvert::myStepFunc](#routine-cstepconvert-mystepfunc-15) | `crack_library_reduced_spacing` | 15 |
| [CStepConvert::myStepFunc](#routine-cstepconvert-mystepfunc-88) | `crack_library_reduced_spacing` | 88 |
| [CStepConvert::myStepFuncT](#routine-cstepconvert-mystepfunct-133) | `crack_library_reduced_spacing` | 133 |
| [CStepConvert::getDtSet](#routine-cstepconvert-getdtset-178) | `crack_library_reduced_spacing` | 178 |
| [CStepConvert::getStepFunc](#routine-cstepconvert-getstepfunc-192) | `crack_library_reduced_spacing` | 192 |
| [CStepConvert::getStepFuncT](#routine-cstepconvert-getstepfunct-222) | `crack_library_reduced_spacing` | 222 |
| [CStepConvert::JacobHex](#routine-cstepconvert-jacobhex-266) | `crack_library_reduced_spacing` | 266 |
| [CStepConvert::detJacob](#routine-cstepconvert-detjacob-299) | `crack_library_reduced_spacing` | 299 |
| [CStepConvert::myShape](#routine-cstepconvert-myshape-310) | `crack_library_reduced_spacing` | 310 |
| [CStepConvert::getStepFuncDiscrete](#routine-cstepconvert-getstepfuncdiscrete-333) | `crack_library_reduced_spacing` | 333 |
| [CStepConvert::getStepFuncDiscreteT](#routine-cstepconvert-getstepfuncdiscretet-365) | `crack_library_reduced_spacing` | 365 |
| [CStepConvert::TetGauss4](#routine-cstepconvert-tetgauss4-408) | `crack_library_reduced_spacing` | 408 |
| [CStepConvert::TetDeriv](#routine-cstepconvert-tetderiv-441) | `crack_library_reduced_spacing` | 441 |

<a id="routine-cstepconvert-cstepconvert-6"></a>
## `CStepConvert::CStepConvert`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:6` through line 8. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
CStepConvert::CStepConvert()
```

**Purpose (curated from implementation):** Empty constructor; myEntity and conversion options must be assigned by the crack driver before conversion methods are called.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cstepconvert-cstepconvert-11"></a>
## `CStepConvert::~CStepConvert`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:11` through line 13. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
CStepConvert::~CStepConvert()
```

**Purpose (curated from implementation):** Empty destructor; no entity or crack records are deleted.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return type: `constructor/destructor or deduced return`.

<a id="routine-cstepconvert-mystepfunc-15"></a>
## `CStepConvert::myStepFunc`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:15` through line 86. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::myStepFunc(int opt)
```

**Purpose (curated from implementation):** Convert crack-distance records into nodal enrichment step values. The integer overload resets accumulators over the entity, dispatches every element, and updates same-side history; the C3D8 pointer overload accumulates one element for every attached crack using the stored step_opt.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `opt` | `int opt` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Whole-entity overload:0 selects continuous signed-distance-ratio conversion,1 selects discrete sign conversion. Other codes do not run an element conversion branch. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-mystepfunc-88"></a>
## `CStepConvert::myStepFunc`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:88` through line 131. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::myStepFunc(CC3D8 *a)
```

**Purpose (curated from implementation):** Convert crack-distance records into nodal enrichment step values. The integer overload resets accumulators over the entity, dispatches every element, and updates same-side history; the C3D8 pointer overload accumulates one element for every attached crack using the stored step_opt.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D8 *a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Element overload: pointer to one C3D8 element and its per-crack cv_list; uses myEntity node records and step_opt. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-mystepfunct-133"></a>
## `CStepConvert::myStepFuncT`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:133` through line 175. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::myStepFuncT(CC3D10* a)
```

**Purpose (curated from implementation):** Accumulate conversion contributions for each crack attached to a C3D10 element using its four-corner geometry and nodal distance records; step_opt 0 is continuous and 1 discrete.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CC3D10* a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input C3D10 element record with corner connectivity and per-crack normal list; nodal lstep/tstep accumulators are modified. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-getdtset-178"></a>
## `CStepConvert::getDtSet`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:178` through line 190. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
int CStepConvert::getDtSet(CNoc* a, int ic)
```

**Purpose (curated from implementation):** Return the zero-based local dt_list position for a node/crack ID pair, or -1 when that node has no matching crack-distance record.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `CNoc* a` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input node record whose dt_list is searched. (curated from implementation at the stated source location) |
| `ic` | `int ic` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Zero-based crack ID stored on CNode/CEle records and indexed in myEntity-&gt;dzone_list; distinct from a local dt_list/cv_list position. (curated from implementation at the stated source location) |

Return type: `int`.

<a id="routine-cstepconvert-getstepfunc-192"></a>
## `CStepConvert::getStepFunc`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:192` through line 220. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::getStepFunc(int noc[], int idx[], int sign[], double dt[], double Xp[][3])
```

**Purpose (curated from implementation):** Accumulate continuous C3D8 step contributions at eight 2?2?2 Gauss points. Interpolates signed and unsigned distances, accumulates their ratio weighted by absolute Jacobian determinant, and adds weights to nodal tstep. Requires nonzero interpolated unsigned distance; this routine has no zero-denominator guard.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input zero-based entity node indices in local element order (8 for C3D8,4 tetrahedral corners). (curated from implementation at the stated source location) |
| `idx` | `int idx[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input local per-node dt_list positions for the current crack; negative positions are skipped for accumulation. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input per-node side-sign codes. (curated from implementation at the stated source location) |
| `dt` | `double dt[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input unsigned nodal crack-distance magnitudes. (curated from implementation at the stated source location) |
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates shaped [8][3] or [4][3] in model length units. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-getstepfunct-222"></a>
## `CStepConvert::getStepFuncT`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:222` through line 263. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::getStepFuncT(int noc[], int idx[], int sign[], double dt[], double Xp[][3])
```

**Purpose (curated from implementation):** Accumulate continuous tetrahedral step contributions with four-point quadrature, linear four-corner shape functions and absolute Jacobian weights. Although the parent entity is C3D10, this enrichment conversion uses corner geometry rather than quadratic midside interpolation.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input zero-based entity node indices in local element order (8 for C3D8,4 tetrahedral corners). (curated from implementation at the stated source location) |
| `idx` | `int idx[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input local per-node dt_list positions for the current crack; negative positions are skipped for accumulation. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input per-node side-sign codes. (curated from implementation at the stated source location) |
| `dt` | `double dt[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input unsigned nodal crack-distance magnitudes. (curated from implementation at the stated source location) |
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates shaped [8][3] or [4][3] in model length units. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-jacobhex-266"></a>
## `CStepConvert::JacobHex`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:266` through line 297. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
double  CStepConvert::JacobHex(double Xp[][3], double p[3])
```

**Purpose (curated from implementation):** Build the trilinear C3D8 coordinate Jacobian at a natural point and return the absolute value of its determinant. This discards orientation sign and is not an inverted-element test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input eight physical nodal coordinates, [8][3]. (curated from implementation at the stated source location) |
| `p` | `double p[3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input three natural coordinates in the reference hexahedron, normally each within [-1,1]. (curated from implementation at the stated source location) |

Return type: `double`.

<a id="routine-cstepconvert-detjacob-299"></a>
## `CStepConvert::detJacob`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:299` through line 308. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
double CStepConvert::detJacob(double J[3][3])
```

**Purpose (curated from implementation):** Return the absolute value of a 3?3 matrix determinant using the explicit cofactor formula.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `J` | `double J[3][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input 3?3 Jacobian/matrix; overwritten nowhere. (curated from implementation at the stated source location) |

Return type: `double`.

<a id="routine-cstepconvert-myshape-310"></a>
## `CStepConvert::myShape`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:310` through line 331. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::myShape(double u, double v, double w, double SH[])
```

**Purpose (curated from implementation):** Evaluate shape values for the entity's enrichment geometry: eight trilinear hexahedral values for type 0, or four barycentric tetrahedral corner values (u,v,w,1-u-v-w) for type 1. These are not the complete ten quadratic C3D10 shape functions.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `u` | `double u` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input first natural coordinate (hexahedron) or first barycentric coordinate (tetrahedron). (curated from implementation at the stated source location) |
| `v` | `double v` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input second natural/barycentric coordinate. (curated from implementation at the stated source location) |
| `w` | `double w` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input third natural/barycentric coordinate. (curated from implementation at the stated source location) |
| `SH` | `double SH[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output array of 8 values for hexahedron or 4 for tetrahedral corner geometry. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-getstepfuncdiscrete-333"></a>
## `CStepConvert::getStepFuncDiscrete`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:333` through line 363. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::getStepFuncDiscrete(int noc[], int idx[], int sign[], double dt[], double Xp[][3])
```

**Purpose (curated from implementation):** Accumulate C3D8 step contributions using the sign of the interpolated signed-distance field at eight Gauss points, weighted by absolute Jacobian determinant. A zero interpolated distance contributes zero sign.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input zero-based entity node indices in local element order (8 for C3D8,4 tetrahedral corners). (curated from implementation at the stated source location) |
| `idx` | `int idx[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input local per-node dt_list positions for the current crack; negative positions are skipped for accumulation. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input per-node side-sign codes. (curated from implementation at the stated source location) |
| `dt` | `double dt[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input unsigned nodal crack-distance magnitudes. (curated from implementation at the stated source location) |
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates shaped [8][3] or [4][3] in model length units. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-getstepfuncdiscretet-365"></a>
## `CStepConvert::getStepFuncDiscreteT`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:365` through line 406. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::getStepFuncDiscreteT(int noc[], int idx[], int sign[], double dt[], double Xp[][3])
```

**Purpose (curated from implementation):** Accumulate four-corner tetrahedral step contributions using the sign of the interpolated signed-distance field and four-point quadrature. Modifies matching nodal lstep/tstep accumulators.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `noc` | `int noc[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input zero-based entity node indices in local element order (8 for C3D8,4 tetrahedral corners). (curated from implementation at the stated source location) |
| `idx` | `int idx[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input local per-node dt_list positions for the current crack; negative positions are skipped for accumulation. (curated from implementation at the stated source location) |
| `sign` | `int sign[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input per-node side-sign codes. (curated from implementation at the stated source location) |
| `dt` | `double dt[]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input unsigned nodal crack-distance magnitudes. (curated from implementation at the stated source location) |
| `Xp` | `double Xp[][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Input nodal coordinates shaped [8][3] or [4][3] in model length units. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-tetgauss4-408"></a>
## `CStepConvert::TetGauss4`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:408` through line 439. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::TetGauss4(double g[4][4], double w[4])
```

**Purpose (curated from implementation):** Fill the symmetric four-point tetrahedral quadrature coordinates and equal weights 0.25/6, with barycentric values a=0.58541020 and b=0.13819660.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `g` | `double g[4][4]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output 4?4 barycentric-coordinate array, one quadrature point per row. (curated from implementation at the stated source location) |
| `w` | `double w[4]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output four integration weights, each 1/24; their sum is reference tetrahedron volume 1/6. (curated from implementation at the stated source location) |

Return type: `void`.

<a id="routine-cstepconvert-tetderiv-441"></a>
## `CStepConvert::TetDeriv`

Source: `source/crack_library_reduced_spacing/source/CStepConvert.cpp:441` through line 457. Scope: `crack_library_reduced_spacing`. Kind: C++ function/method.

```cpp
void CStepConvert::TetDeriv(double der[4][3])
```

**Purpose (curated from implementation):** Fill constant natural-coordinate derivatives for the four linear tetrahedral corner shape functions: the first three form the identity and the fourth is (-1,-1,-1).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `der` | `double der[4][3]` | `C++ value/reference/pointer semantics; see declaration` | `see declaration` | required / not marked OPTIONAL | Output 4?3 derivative matrix, rows corresponding to four corner shape functions. (curated from implementation at the stated source location) |

Return type: `void`.
