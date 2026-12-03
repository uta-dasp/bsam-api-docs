# `source/libbsam/cdm_var_update.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `322e439c28770784f1030ab3a59bc235da32008c6cc2a6d9cd251429c06c4ff8`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [cdm_var_update](#routine-cdm_var_update-8) | `external` | 8 |

<a id="routine-cdm_var_update-8"></a>
## `cdm_var_update`

Source: `source/libbsam/cdm_var_update.f90:8` through line 30. Scope: `external`. Kind: subroutine.

```fortran
subroutine cdm_var_update(boundary_id)
```

**Purpose (curated from implementation):** Commit element-level CDM state updates at the end of the current step, looping over clusters associated with a boundary.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary collection ID identifying the participating cluster list. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `fe_module`, `material_m`.

Direct `CALL` targets: `fe_update_elements`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
