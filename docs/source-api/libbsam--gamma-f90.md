# `source/libbsam/Gamma.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `879565349d913cca37be42f2059e9e17649c9332c7d68150915e67c6e623874f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [LGAMA](#routine-lgama-16) | `external` | 16 |

<a id="routine-lgama-16"></a>
## `LGAMA`

Source: `source/libbsam/Gamma.f90:16` through line 49. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE LGAMA(KF,X,GL)
```

**Purpose (source comment):** Compute gamma function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `KF` | `INTEGER :: KF` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Function code. KF=1 for \f$ \hat{a}(x) \f$; KF=0 for \f$ \ln[\hat{a}(x)] \f$ |
| `X` | `REAL(8) :: X` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Argument of \f$ \hat{a}(x) \f$ ( x &gt; 0 ) |
| `GL` | `REAL(8) :: GL` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | \f$ \hat{a}(x) \f$ or \f$ \ln[\hat{a}(x)] \f$ ======================================================================= |
