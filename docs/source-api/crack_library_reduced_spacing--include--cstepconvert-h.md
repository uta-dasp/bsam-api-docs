# `source/crack_library_reduced_spacing/include/CStepConvert.h`

Language: C++. Build classification: **active solver/library source**.

SHA-256: `31dc0cab4b4b5cc89c50f03b9d8dd5c0abb9d2e13d750abb4f5d66db703ff72d`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 11 | `CStepConvert();` |
| 12 | `~CStepConvert();` |
| 14 | `void myStepFunc(int opt);` |
| 19 | `void myStepFunc(CC3D8 *a);` |
| 20 | `void myStepFuncT(CC3D10* a);` |
| 21 | `int getDtSet(CNoc *a, int ic);` |
| 22 | `void getStepFunc(int noc[], int idx[],int sign[], double dt[], double Xp[][3]);` |
| 23 | `void getStepFuncDiscrete(int noc[], int idx[], int sign[], double dt[], double Xp[][3]);` |
| 24 | `void getStepFuncT(int noc[], int idx[], int sign[], double dt[], double Xp[][3]);` |
| 25 | `void getStepFuncDiscreteT(int noc[], int idx[], int sign[], double dt[], double Xp[][3]);` |
| 26 | `double  JacobHex(double Xp[][3], double p[3]);` |
| 27 | `double detJacob(double J[3][3]);` |
| 28 | `void myShape(double u, double v, double w, double SH[]);` |
| 29 | `void TetGauss4(double g[4][4], double w[4]);` |
| 30 | `void TetDeriv(double der[4][3]);` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
