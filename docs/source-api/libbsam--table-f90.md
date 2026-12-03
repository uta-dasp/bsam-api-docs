# `source/libbsam/table.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `483f57183de84d57f4a5284ae2af25eb36659c6d5dc80a97a7da13359988a6c6`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 14 | `type table` |
| 37 | `generic :: assignment(=) => setup_table_from_block, init_from_table` |
| 38 | `procedure :: setup_table_from_block` |
| 39 | `procedure :: init_from_table` |
| 42 | `procedure :: get` |
| 46 | `procedure :: write => print_table` |
| 47 | `procedure :: print_table` |
| 55 | `type table_ptr` |
| 61 | `private :: setup_table_from_block` |
| 62 | `private :: init_from_table` |
| 63 | `private :: get` |
| 64 | `private :: print_table` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `table`

Declaration at line 14: `type table`.

| Line | Member declaration | Source comment |
|---|---|---|
| 16 | `type(string) :: name` | Not documented. |
| 19 | `type(string) :: row` | Not documented. |
| 22 | `type(string) :: col` | Not documented. |
| 25 | `real(8), allocatable :: hori(:)` | Not documented. |
| 28 | `real(8), allocatable :: vert(:)` | Not documented. |
| 31 | `real(8), allocatable :: tdata(:,:)` | Not documented. |

### `table_ptr`

Declaration at line 55: `type table_ptr`.

| Line | Member declaration | Source comment |
|---|---|---|
| 56 | `type(table), pointer :: tab => null()` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [setup_table_from_block](#routine-setup_table_from_block-81) | `class_table` | 81 |
| [init_from_table](#routine-init_from_table-167) | `class_table` | 167 |
| [get](#routine-get-208) | `class_table` | 208 |
| [print_table](#routine-print_table-346) | `class_table` | 346 |

<a id="routine-setup_table_from_block-81"></a>
## `setup_table_from_block`

Source: `source/libbsam/table.f90:81` through line 161. Scope: `class_table`. Kind: subroutine.

```fortran
subroutine setup_table_from_block(self, table_block)
```

**Purpose (curated from implementation):** Parse a named table name, axis labels, strictly increasing lookup coordinates and rectangular numeric data.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(table), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Table object receiving allocated axes and values. (curated from implementation at the stated source location) |
| `table_block` | `type(string_list), intent(in) :: table_block` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list body containing name, axis header, data rows and*end. (curated from implementation at the stated source location) |

Direct `CALL` targets: `data_block%clean`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_from_table-167"></a>
## `init_from_table`

Source: `source/libbsam/table.f90:167` through line 179. Scope: `class_table`. Kind: subroutine.

```fortran
subroutine init_from_table(self, tab)
```

**Purpose (curated from implementation):** Deep-copy a table to avoid compiler-specific derived-type assignment problems.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(table), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Destination table. (curated from implementation at the stated source location) |
| `tab` | `type(table), intent(in) :: tab` | `in` | `scalar / see type` | required / not marked OPTIONAL | Source table. (curated from implementation at the stated source location) |

<a id="routine-get-208"></a>
## `get`

Source: `source/libbsam/table.f90:208` through line 341. Scope: `class_table`. Kind: function.

```fortran
function get(self, lookup_in) result(val)
```

**Purpose (source comment):** Data access routine. Given vertical/row and horizontal/column lookup values, return the bilinear interpolant from the table values closest to the lookup values. The lookup values are given as a double array lookup(:), with

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(table), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `lookup_in` | `real(8), intent(in), optional :: lookup_in(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-print_table-346"></a>
## `print_table`

Source: `source/libbsam/table.f90:346` through line 370. Scope: `class_table`. Kind: subroutine.

```fortran
subroutine print_table(self, unit)
```

**Purpose (source comment):** overloaded print routine print table

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(table), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `unit` | `integer, optional :: unit` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
