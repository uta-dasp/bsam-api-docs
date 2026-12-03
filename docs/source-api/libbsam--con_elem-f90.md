# `source/libbsam/con_elem.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `6a3507fab3644ed94b86b84b415bbe7c47da3a4d8ad3bd24693383f6c74e5fef`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 56 | `type is (fe_element)` |
| 192 | `type is (fe_etwin)` |
| 313 | `type is (fe_element)` |
| 437 | `type is (fe_etwin)` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [con_initial](#routine-con_initial-25) | `con_elem_m` | 25 |
| [con_damage](#routine-con_damage-277) | `con_elem_m` | 277 |

<a id="routine-con_initial-25"></a>
## `con_initial`

Source: `source/libbsam/con_elem.f90:25` through line 271. Scope: `con_elem_m`. Kind: subroutine.

```fortran
subroutine con_initial(cid, elem_in, qp, deltaT, cmat_tang)
```

**Purpose (source comment):** Get the pre-damage ply/global pk2 stress at specified integration point (qp) and store the undamaged cmat (elem%cmat)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cid` | `integer :: cid` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element constitutive id |
| `elem_in` | `class(*) :: elem_in` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | polymorphic dummy argument to receive either element (fe_element) or twin (fe_twin) |
| `qp` | `integer :: qp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | quad point |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature delta |
| `cmat_tang` | `real(8) :: cmat_tang(6,6)` | `not declared` | `(6,6)` | required / not marked OPTIONAL | see description in mat_stf_ |

Direct `CALL` targets: `mat_stf_init`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-con_damage-277"></a>
## `con_damage`

Source: `source/libbsam/con_elem.f90:277` through line 509. Scope: `con_elem_m`. Kind: subroutine.

```fortran
subroutine con_damage(cid, elem_in, qp, deltaT, update_dmg, cmat_tang)
```

**Purpose (source comment):** Get the global cmat (elem%cmat) at this integration point (qp) and store the fiber failure damage variable

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cid` | `integer :: cid` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | element constitutive id |
| `elem_in` | `class(*) :: elem_in` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | polymorphic dummy argument to receive either element (fe_element) or twin (fe_twin) |
| `qp` | `integer :: qp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | quad point |
| `deltaT` | `real(8) :: deltaT` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | temperature delta |
| `update_dmg` | `logical :: update_dmg` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cmat_tang` | `real(8) :: cmat_tang(6,6)` | `not declared` | `(6,6)` | required / not marked OPTIONAL | see description in mat_stf_ |

Direct `CALL` targets: `mat_stf_dam`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
