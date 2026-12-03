# `source/libbsam/deprecated/mnbrak.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `11af8fb492d04c45ee26977d2b536497309b922bd94f7fde5eb83969008c8bd6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MNBRAK](#routine-mnbrak-11) | `external` | 11 |
| [shft](#routine-shft-93) | `external` | 93 |

<a id="routine-mnbrak-11"></a>
## `MNBRAK`

Source: `source/libbsam/deprecated/mnbrak.f:11` through line 102. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MNBRAK(ax,bx,cx,fa,fb,fc,func,id_func,xloc)
```

**Purpose (source comment):** Not sure

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ax` | `REAL(DP), INTENT(INOUT) :: ax` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `bx` | `REAL(DP), INTENT(INOUT) :: bx` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cx` | `REAL(DP), INTENT(OUT) :: cx` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fa` | `REAL(DP), INTENT(OUT) :: fa` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fb` | `REAL(DP), INTENT(OUT) :: fb` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fc` | `REAL(DP), INTENT(OUT) :: fc` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `func` | `REAL(DP),EXTERNAL :: func` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `id_func` | `INTEGER, INTENT(IN) :: id_func(4)` | `IN` | `(4)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xloc` | `REAL(DP), INTENT(IN) :: xloc(3)` | `IN` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `nrtype`, `nrutil`.

Direct `CALL` targets: `shft`, `swap`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-shft-93"></a>
## `shft`

Source: `source/libbsam/deprecated/mnbrak.f:93` through line 100. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE shft(a,b,c,d)
```

**Purpose (source comment):** BL

Contained in `MNBRAK`; host-associated state may be used.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `REAL(DP), INTENT(OUT) :: a` | `OUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `REAL(DP), INTENT(INOUT) :: b` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `c` | `REAL(DP), INTENT(INOUT) :: c` | `INOUT` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `d` | `REAL(DP), INTENT(IN) :: d` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
