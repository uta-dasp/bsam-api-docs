# `source/crack_library_reduced_spacing/include/Crack.h`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `b331cac946557ef3b627a8329c3a60fea3e605f87cc5ca9b7f30244cfe3a1d67`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 11 | `CCrack(void);` |
| 12 | `~CCrack(void);` |
| 24 | `bool InsertCrack(int na, double u[]);` |
| 25 | `int GrowCrack(int failure_mode);` |
| 26 | `int getDtSet(CNoc *a, int ic);` |
| 27 | `int getCVSet(CC3D8 *a, int ic);` |
| 28 | `int getCVSetT(CC3D10* a, int ic);` |
| 29 | `void normalize(double v[]);` |
| 30 | `void updateDamage(int failure_mode);` |
| 31 | `void updateDamage(CDZone *v);` |
| 34 | `bool InitCohesive(int na, double u[], CDZone* v, int iC);` |
| 35 | `bool InitCohesiveH(int na,double u[],CDZone *v, int iC);` |
| 36 | `bool InitCohesiveT(int na, double u[], CDZone* v, int iC);` |
| 37 | `bool AddCohesive(CDZone *v);` |
| 38 | `bool AddDamageElement(CDZone *v,int tier);` |
| 39 | `void crossProduct(double v1[],double v2[],double v3[]);` |
| 40 | `void signDT(double Xp[][3],double p[],double norm[],int sign[],double dt[]);` |
| 41 | `void getNormal(int na, double norm[]);` |
| 42 | `void adjustAngle(double a,double nz[],double nx[]);` |
| 43 | `bool IsExisted(CDZone *v,int n);` |
| 44 | `void AddCohesiveElement(CDZone *v, int opt);` |
| 45 | `void AddCohesiveElementT(CDZone* v, int opt);` |
| 46 | `bool IsCohesive(int ic, int na,int nb);` |
| 47 | `bool IsCohesiveT(int ic, int na, int nb);` |
| 48 | `void SetCohesive(CEle *c, int failure_mode);` |
| 49 | `void SetCohesiveT(CEle* c, int failure_mode);` |
| 50 | `void flipNorm(double pn[], double n[]);` |
| 51 | `bool IsNewDt(int na, int ic);` |
| 52 | `void mySetCV(CDZone *v);` |
| 53 | `int getId(CDZone *v, int ie);` |
| 54 | `void SetTrueDt(CDZone *v);` |
| 55 | `void SetTrueDt(CC3D8 *a, int ic, int failure_mode);` |
| 56 | `void SetTrueDtT(CC3D10* a, int ic, int failure_mode);` |
| 57 | `int growCohesive(CDZone *v);` |
| 58 | `void coreCohesive(CDZone *v);` |
| 59 | `void ExtendSegment(CDZone *v);` |
| 60 | `bool IsExtend(CC3D8 *a, int ic);` |
| 61 | `bool IsExtendT(CC3D10* a, int ic);` |
| 62 | `bool IsMerged(int na,int ic);` |
| 63 | `int getZone(int na,int ic);` |
| 64 | `bool checkNeighbor(int na, int ic);` |
| 65 | `bool checkGap(int na, int ic);` |
| 66 | `void overrideTip();` |
| 67 | `void overrideTip(CDZone *v,int ie,int ic);` |
| 68 | `bool IsShared(CC3D8 *a,int na,int nb);` |
| 69 | `bool IsSharedT(CC3D10* a, int na, int nb);` |
| 70 | `void myDistributeNormtoNode(CDZone* v);` |
| 71 | `void removeShortCrack(CDZone* v);` |
| 72 | `bool byFailure_mode(int fail_a, int ic);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
