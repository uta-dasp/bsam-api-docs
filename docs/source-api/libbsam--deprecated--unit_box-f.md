# `source/libbsam/deprecated/Unit_box.f`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `d2619979bd1c334a187d07fde98587b6a7bc0a29cb13e66eadeb423e011b254a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [unit_box](#routine-unit_box-10) | `external` | 10 |
| [above_the_edge](#routine-above_the_edge-41) | `external` | 41 |
| [outside_the_edge](#routine-outside_the_edge-69) | `external` | 69 |

<a id="routine-unit_box-10"></a>
## `unit_box`

Source: `source/libbsam/deprecated/Unit_box.f:10` through line 32. Scope: `external`. Kind: function.

```fortran
FUNCTION unit_box(xyz,pressision)
```

**Purpose (source comment):** Verify that a point xyz is inside a unit box

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xyz` | `REAL(8),INTENT(IN) :: xyz(3)` | `IN` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `pressision` | `REAL(8) :: pressision` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `unit_box`. Declaration: `LOGICAL :: unit_box`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-above_the_edge-41"></a>
## `above_the_edge`

Source: `source/libbsam/deprecated/Unit_box.f:41` through line 61. Scope: `external`. Kind: function.

```fortran
FUNCTION above_the_edge(xyz, nside)
```

**Purpose (curated from implementation):** Test a unit-box face's positive-coordinate half-space using tolerance 1e-8: upper faces require coordinate >=1-tol; lower faces require coordinate >=-tol. Despite its name it is not a symmetric outside-box test. An unrecognized face number falls through true.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xyz` | `REAL(8),INTENT(IN) :: xyz(3)` | `IN` | `(3)` | required / not marked OPTIONAL | Local unit-box coordinate triple. (curated from implementation at the stated source location) |
| `nside` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Face selector: 1 ymin,2 xmax,3 ymax,4 xmin,5 zmin,6 zmax. (curated from implementation at the stated source location) |

Return: `above_the_edge`. Declaration: `LOGICAL :: above_the_edge`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-outside_the_edge-69"></a>
## `outside_the_edge`

Source: `source/libbsam/deprecated/Unit_box.f:69` through line 89. Scope: `external`. Kind: function.

```fortran
FUNCTION outside_the_edge(xyz, nside)
```

**Purpose (curated from implementation):** Test the outward side of a specified unit-box face with tolerance 1e-8: upper faces require coordinate >=1-tol and lower faces coordinate <=tol. An unrecognized face number falls through true.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `xyz` | `REAL(8),INTENT(IN) :: xyz(3)` | `IN` | `(3)` | required / not marked OPTIONAL | Local unit-box coordinate triple. (curated from implementation at the stated source location) |
| `nside` | `INTEGER by default implicit typing (not an explicit declaration)` | `not declared` | `not explicitly resolved` | required / not marked OPTIONAL | Face selector: 1 ymin,2 xmax,3 ymax,4 xmin,5 zmin,6 zmax. (curated from implementation at the stated source location) |

Return: `outside_the_edge`. Declaration: `LOGICAL :: outside_the_edge`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
