# `source/libbsam/connection_search_setup.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `b1c447646345ec50ae53b81bd126799e78a7cdf14229aa7ba1f7816e63fced66`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [connection_search_setup](#routine-connection_search_setup-10) | `external` | 10 |

<a id="routine-connection_search_setup-10"></a>
## `connection_search_setup`

Source: `source/libbsam/connection_search_setup.f90:10` through line 105. Scope: `external`. Kind: subroutine.

```fortran
subroutine connection_search_setup(boundary_id,connection_state)
```

**Purpose (curated from implementation):** Pack participating cluster counts, coordinates and element connectivities into C-interoperable arrays, optionally adding current displacements, and create a SHEFF connection-state handle.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer :: boundary_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Boundary problem whose selected clusters and defcoord flag determine the packed search mesh. (curated from implementation at the stated source location) |
| `connection_state` | `type(C_PTR) :: connection_state` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output C_PTR opaque SHEFF connection-state handle; manage it with the matching SHEFF lifecycle API, not a Fortran derived-type cast. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `approx_m`, `boundary_m`, `fe_element_library`, `iso_c_binding`, `sheff_connection_mod`.

Direct `CALL` targets: `GetElementSize`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
