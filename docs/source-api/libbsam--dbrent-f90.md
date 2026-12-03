# `source/libbsam/dbrent.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7fecff53c1202b9a7e4d21af4eeea3a05d3f94b39339f9ce316a95f6c607283a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [dbrent](#routine-dbrent-15) | `external` | 15 |
| [mov3](#routine-mov3-150) | `external` | 150 |

<a id="routine-dbrent-15"></a>
## `dbrent`

Source: `source/libbsam/dbrent.f90:15` through line 158. Scope: `external`. Kind: function.

```fortran
FUNCTION dbrent(ax,bx,cx,func,dfunc,tol,xmin,id_func,xloc)
```

**Purpose (source comment):** But called by @ref con_trn2

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ax` | `REAL(DP), INTENT(IN) :: ax` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bx` | `REAL(DP), INTENT(IN) :: bx` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cx` | `REAL(DP), INTENT(IN) :: cx` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `func` | `REAL(DP),EXTERNAL :: func` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dfunc` | `REAL(DP),EXTERNAL :: dfunc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `tol` | `REAL(DP), INTENT(IN) :: tol` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xmin` | `REAL(DP), INTENT(OUT) :: xmin` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `id_func` | `INTEGER, INTENT(IN) :: id_func(4)` | `IN` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xloc` | `REAL(DP),INTENT(IN) :: xloc(3)` | `IN` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `dbrent`. Declaration: `REAL(DP) :: dbrent`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_fortran_env`, `sys`.

Direct `CALL` targets: `error`, `mov3`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mov3-150"></a>
## `mov3`

Source: `source/libbsam/dbrent.f90:150` through line 156. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE mov3(a,b,c,d,e,f)
```

**Purpose (curated from implementation):** Copy three double-precision scalars simultaneously for the derivative-Brent search bookkeeping.

Contained in `dbrent`; host-associated state may be used.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(DP), INTENT(OUT) :: a` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | First output assignedd. (curated from implementation at the stated source location) |
| `b` | `REAL(DP), INTENT(OUT) :: b` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Second output assignede. (curated from implementation at the stated source location) |
| `c` | `REAL(DP), INTENT(OUT) :: c` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Third output assignedf. (curated from implementation at the stated source location) |
| `d` | `REAL(DP), INTENT(IN) :: d` | `IN` | `scalar / see type` | required / not marked OPTIONAL | First source scalar. (curated from implementation at the stated source location) |
| `e` | `REAL(DP), INTENT(IN) :: e` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Second source scalar. (curated from implementation at the stated source location) |
| `f` | `REAL(DP), INTENT(IN) :: f` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Third source scalar. (curated from implementation at the stated source location) |
