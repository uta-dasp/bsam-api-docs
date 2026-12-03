# `source/libbsam/deprecated/geo_inv.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `70bcdf5134c9cf0b8e71981c155615710460aca8fd385d27de04560446a40677`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [GEO_INV](#routine-geo_inv-25) | `external` | 25 |
| [GEO_INV3](#routine-geo_inv3-77) | `external` | 77 |

<a id="routine-geo_inv-25"></a>
## `GEO_INV`

Source: `source/libbsam/deprecated/geo_inv.f:25` through line 54. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_INV()
```

**Purpose (source comment):** Get inverse of Jacobian matrix

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `geometry_m`.

<a id="routine-geo_inv3-77"></a>
## `GEO_INV3`

Source: `source/libbsam/deprecated/geo_inv.f:77` through line 109. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE GEO_INV3()
```

**Purpose (source comment):** Get inverse of full 3 by 3 Jacobian matrix

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `USE` dependencies: `geometry_m`.
