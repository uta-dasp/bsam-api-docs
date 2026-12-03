# `source/libbsam/statistical_dist.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `488c7d09bcd4662ebe34bfd738ad63ef713979f297d13a07583e734f59b962fd`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 31 | `type statistical_dist` |
| 66 | `generic :: assignment(=) => setup_dist_from_block, init_from_stat_dist` |
| 67 | `procedure :: setup_dist_from_block` |
| 68 | `procedure :: init_from_stat_dist` |
| 71 | `procedure :: calc_dist_coef` |
| 74 | `procedure :: get` |
| 78 | `procedure :: write => print_dist` |
| 79 | `procedure :: print_dist` |
| 85 | `private :: setup_dist_from_block` |
| 86 | `private :: init_from_stat_dist` |
| 87 | `private :: calc_dist_coef` |
| 88 | `private :: get` |
| 89 | `private :: print_dist` |
| 90 | `private :: process_input_line` |
| 91 | `private :: apply_input_data_to_attribute` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `statistical_dist`

Declaration at line 31: `type statistical_dist`.

| Line | Member declaration | Source comment |
|---|---|---|
| 33 | `type(string) :: name` | Not documented. |
| 36 | `integer :: dtype` | Not documented. |
| 39 | `integer :: approx` | Not documented. |
| 42 | `type(string) :: seed_type` | Not documented. |
| 45 | `integer :: seed_window_section` | Not documented. |
| 48 | `real(8), allocatable :: seed_params(:)` | Not documented. |
| 51 | `real(8) :: alpha` | Not documented. |
| 54 | `real(8) :: v0` | Not documented. |
| 57 | `integer :: gen` | Not documented. |
| 60 | `real(8), allocatable :: dist(:)` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [setup_dist_from_block](#routine-setup_dist_from_block-97) | `class_statistical_dist` | 97 |
| [init_from_stat_dist](#routine-init_from_stat_dist-138) | `class_statistical_dist` | 138 |
| [process_input_line](#routine-process_input_line-157) | `class_statistical_dist` | 157 |
| [apply_input_data_to_attribute](#routine-apply_input_data_to_attribute-208) | `class_statistical_dist` | 208 |
| [calc_dist_coef](#routine-calc_dist_coef-262) | `class_statistical_dist` | 262 |
| [print_dist](#routine-print_dist-517) | `class_statistical_dist` | 517 |
| [get](#routine-get-551) | `class_statistical_dist` | 551 |

<a id="routine-setup_dist_from_block-97"></a>
## `setup_dist_from_block`

Source: `source/libbsam/statistical_dist.f90:97` through line 132. Scope: `class_statistical_dist`. Kind: subroutine.

```fortran
subroutine setup_dist_from_block(self, dist_block)
```

**Purpose (curated from implementation):** Read named distribution controls and construct its integration-point multiplier field using mesh state.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(statistical_dist), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Distribution object being initialized. (curated from implementation at the stated source location) |
| `dist_block` | `type(string_list), intent(in) :: dist_block` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list body with name, key/value controls and*end. (curated from implementation at the stated source location) |

Direct `CALL` targets: `data_block%clean`, `process_input_line`, `self%calc_dist_coef`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_from_stat_dist-138"></a>
## `init_from_stat_dist`

Source: `source/libbsam/statistical_dist.f90:138` through line 153. Scope: `class_statistical_dist`. Kind: subroutine.

```fortran
subroutine init_from_stat_dist(self, dist)
```

**Purpose (curated from implementation):** Copy stored distribution controls and coefficient array; the explicit routine does not copy seed_window_section in this snapshot.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(statistical_dist), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Destination distribution. (curated from implementation at the stated source location) |
| `dist` | `type(statistical_dist), intent(in) :: dist` | `in` | `scalar / see type` | required / not marked OPTIONAL | Source distribution. (curated from implementation at the stated source location) |

<a id="routine-process_input_line-157"></a>
## `process_input_line`

Source: `source/libbsam/statistical_dist.f90:157` through line 205. Scope: `class_statistical_dist`. Kind: subroutine.

```fortran
subroutine process_input_line(self, line)
```

**Purpose (source comment):** driver for processing line

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `type(statistical_dist), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `line` | `type(string), intent(in) :: line` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `apply_input_data_to_attribute`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-apply_input_data_to_attribute-208"></a>
## `apply_input_data_to_attribute`

Source: `source/libbsam/statistical_dist.f90:208` through line 259. Scope: `class_statistical_dist`. Kind: subroutine.

```fortran
subroutine apply_input_data_to_attribute(self, key, val)
```

**Purpose (source comment):** driver for applying input data to distribution parameter - this is the meat of the input/initialization routine

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `type(statistical_dist), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `key` | `type(string), intent(in) :: key` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `type(string), intent(in) :: val` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-calc_dist_coef-262"></a>
## `calc_dist_coef`

Source: `source/libbsam/statistical_dist.f90:262` through line 514. Scope: `class_statistical_dist`. Kind: subroutine.

```fortran
subroutine calc_dist_coef(self)
```

**Purpose (curated from implementation):** Generate the Weibull-type integration-point multiplier field from mesh seed regions using Intel MKL VSL; generation0 is a dummy100-zero test path.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(statistical_dist), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Initialized distribution controls and output field storage. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `approx_m`, `fe_types`, `file_io_m`, `sys`.

Direct `CALL` targets: `lgama`, `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-print_dist-517"></a>
## `print_dist`

Source: `source/libbsam/statistical_dist.f90:517` through line 544. Scope: `class_statistical_dist`. Kind: subroutine.

```fortran
subroutine print_dist(self, unit)
```

**Purpose (source comment):** print table

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(statistical_dist), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `unit` | `integer, optional :: unit` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-get-551"></a>
## `get`

Source: `source/libbsam/statistical_dist.f90:551` through line 566. Scope: `class_statistical_dist`. Kind: function.

```fortran
function get(self, lookup) result(val)
```

**Purpose (source comment):** Get the distribution given a lookup value. If no lookup value is given, return one. Since this value is used to modify a given parameter via multiplication, then no lookup

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(statistical_dist), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `lookup` | `integer, intent(in), optional :: lookup` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
