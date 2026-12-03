# `source/libbsam/deprecated/mdl_nod.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `4f3a21110ff4d736992a89db90f23f8d884495795762ff29b9c75df23ab9eaa4`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [MDL_NOD](#routine-mdl_nod-19) | `external` | 19 |

<a id="routine-mdl_nod-19"></a>
## `MDL_NOD`

Source: `source/libbsam/deprecated/mdl_nod.f:19` through line 38. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE MDL_NOD(model_id,     n_info,DNOD)
```

**Purpose (source comment):** Model nodes identical to approx nodes

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `model_id` | `INTEGER, INTENT(IN) :: model_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_info` | `INTEGER :: n_info(10)` | `not declared` | `(10)` | required / not marked OPTIONAL | n_info(10) N=1,NZ,N0,M20,N01,N22,M1,NM,NM1 |
| `DNOD` | `REAL(8) :: DNOD(1)` | `not declared` | `(1)` | required / not marked OPTIONAL | ======================================================================= |

Direct `USE` dependencies: `model_m`.

Direct `CALL` targets: `IAP_NOD`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
