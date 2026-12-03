# `source/libbsam/con_ide.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `f166e479a6fde9e079528b7abf525e8786e6ec22f9806ea563fbb349dd7ea23b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CON_IDE](#routine-con_ide-25) | `external` | 25 |

<a id="routine-con_ide-25"></a>
## `CON_IDE`

Source: `source/libbsam/con_ide.f90:25` through line 68. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CON_IDE(constit_id,const_id,material_id,failure_id)
```

**Purpose (curated from implementation):** Resolve the active constitutive law for a time/load-dependent type21 entry. The source only assigns material/failure outputs inside the type21 branch.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `constit_id` | `INTEGER, INTENT(IN) :: constit_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input constitutive collection ID. (curated from implementation at the stated source location) |
| `const_id` | `INTEGER :: const_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Resolved constitutive ID; equals input for ordinary types. (curated from implementation at the stated source location) |
| `material_id` | `INTEGER :: material_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Material ID assigned from selected type21 child; otherwise not set by this routine. (curated from implementation at the stated source location) |
| `failure_id` | `INTEGER :: failure_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Failure criterion ID assigned from selected type21 child; otherwise not set by this routine. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `constit_m`, `material_m`, `process_m`.
