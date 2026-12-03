# `source/libbsam/mod_fe_topology.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7440a69271aa7245ce18e2f77a27282cf2f0aaad06d462ea3dded2f713ac2e41`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 21 | `private                         ::  make_surface` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_createtopology](#routine-fe_createtopology-32) | `fe_topology` | 32 |
| [make_surface](#routine-make_surface-344) | `fe_topology` | 344 |
| [fe_flatten](#routine-fe_flatten-389) | `fe_topology` | 389 |

<a id="routine-fe_createtopology-32"></a>
## `fe_createtopology`

Source: `source/libbsam/mod_fe_topology.f90:32` through line 335. Scope: `fe_topology`. Kind: subroutine.

```fortran
subroutine fe_createtopology(group)
```

**Purpose (curated from implementation):** Build node-to-element adjacency, unique segments/facets, their incidence lists, and connected surface records from an already resolved mesh. The implementation uses fixed hexahedral-sized work arrays and four-node facet assumptions; do not infer generic support for every tetrahedral/high-order element.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Resolved FE group whose topology arrays/lists are allocated and populated; element inodes must already be valid. (curated from implementation at the stated source location) |

Direct `CALL` targets: `fe_all_facets`, `fe_all_segments`, `make_surface`, `pause`, `searchbox`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-make_surface-344"></a>
## `make_surface`

Source: `source/libbsam/mod_fe_topology.f90:344` through line 380. Scope: `fe_topology`. Kind: subroutine.

```fortran
recursive subroutine make_surface(group,facet,surf_id)
```

**Purpose (curated from implementation):** Recursively traverse neighboring facets through shared segments, assigning an existing surface ID to previously unassigned facets on other elements. Private helper of fe_topology.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Group supplying facet/segment incidence data. (curated from implementation at the stated source location) |
| `facet` | `type(fe_facet) :: facet` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Current facet from which neighboring facets are visited. (curated from implementation at the stated source location) |
| `surf_id` | `integer :: surf_id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Surface identifier assigned to reached eligible facets. (curated from implementation at the stated source location) |

Direct `CALL` targets: `make_surface`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-fe_flatten-389"></a>
## `fe_flatten`

Source: `source/libbsam/mod_fe_topology.f90:389` through line 575. Scope: `fe_topology`. Kind: subroutine.

```fortran
subroutine fe_flatten(group,isurf1,isurf2,thick,zerosurf)
```

**Purpose (curated from implementation):** Set z coordinates on two preidentified opposing mesh surfaces to 0 and thick, returning the surface chosen as z=0. Uses eight-node element/four-node facet conventions; independent of the parsed but unwired *TRANSFORM,FLATTEN input parameter.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Mesh group with populated topology/surfaces; its nodes' third coordinates are changed. (curated from implementation at the stated source location) |
| `isurf1` | `integer :: isurf1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Index of first opposing surface in group%surfaces. (curated from implementation at the stated source location) |
| `isurf2` | `integer :: isurf2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Index of second opposing surface in group%surfaces. (curated from implementation at the stated source location) |
| `thick` | `real(8) :: thick` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Target separation in model length units, assigned as the nonzero surface's z coordinate. (curated from implementation at the stated source location) |
| `zerosurf` | `integer :: zerosurf` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Output surface index selected as the lower/zero surface using the first facet's element geometry. (curated from implementation at the stated source location) |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
