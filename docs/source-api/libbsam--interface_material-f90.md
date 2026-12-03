# `source/libbsam/interface_material.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `b0e00d7f3c1c0210d87dad3642135bcb131160627a4daf4f13c52a7834d2e87f`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 25 | `type interface_material` |
| 72 | `procedure :: init` |
| 75 | `procedure :: penalty` |
| 77 | `procedure :: tol` |
| 79 | `procedure :: fric` |
| 81 | `procedure :: initval` |
| 83 | `procedure :: strength` |
| 85 | `procedure :: toughness` |
| 87 | `procedure :: sn_curve` |
| 88 | `procedure :: Paris_law` |
| 92 | `procedure :: write => print_interface_material` |
| 93 | `procedure :: print_interface_material` |
| 95 | `procedure :: get_knots` |
| 99 | `private :: init` |
| 100 | `private :: penalty` |
| 101 | `private :: tol` |
| 102 | `private :: strength` |
| 103 | `private :: toughness` |
| 104 | `private :: sn_curve` |
| 105 | `private :: initval` |
| 106 | `private :: fric` |
| 107 | `private :: Paris_law` |
| 108 | `private :: apply_input_data_to_attribute` |
| 109 | `private :: init_param` |
| 110 | `private :: get_param_value` |
| 111 | `private :: print_interface_material` |
| 444 | `type is (stat_table_param)` |
| 448 | `type is (table_param)` |
| 452 | `type is (stat_param)` |
| 456 | `type is (mat_param)` |
| 459 | `type is (ufunc_param)` |
| 576 | `type is (ufunc_param)` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `interface_material`

Declaration at line 25: `type interface_material`.

| Line | Member declaration | Source comment |
|---|---|---|
| 27 | `class(mat_param), allocatable :: K_` | Not documented. |
| 30 | `class(mat_param), allocatable :: tol_` | Not documented. |
| 33 | `class(mat_param), allocatable :: Yt_, Yc_, S_` | Not documented. |
| 36 | `class(mat_param), allocatable :: GIc_, GIIc_, GIIIc_` | Not documented. |
| 39 | `class(mat_param), allocatable :: S1_, S2_, eta1_` | Not documented. |
| 42 | `class(mat_param), allocatable :: M1_, M2_, C1_, C2_, eta2_` | Not documented. |
| 45 | `class(mat_param), allocatable :: fric_, initval_` | Not documented. |
| 48 | `real(8) :: cure_temp = -460` | Not documented. |
| 51 | `real(8) :: test_temp = -460` | Not documented. |
| 54 | `real(8) :: AMP = -1` | Not documented. |
| 57 | `integer :: davila = 0` | Not documented. |
| 60 | `real(8) :: tangent = 1.D0` | Not documented. |
| 63 | `real(8) :: rel_t = 0.D0` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init](#routine-init-123) | `class_interface_material` | 123 |
| [apply_input_data_to_attribute](#routine-apply_input_data_to_attribute-179) | `class_interface_material` | 179 |
| [init_param](#routine-init_param-287) | `class_interface_material` | 287 |
| [get_param_value](#routine-get_param_value-468) | `class_interface_material` | 468 |
| [penalty](#routine-penalty-496) | `class_interface_material` | 496 |
| [tol](#routine-tol-510) | `class_interface_material` | 510 |
| [fric](#routine-fric-523) | `class_interface_material` | 523 |
| [initval](#routine-initval-541) | `class_interface_material` | 541 |
| [get_knots](#routine-get_knots-565) | `class_interface_material` | 565 |
| [strength](#routine-strength-586) | `class_interface_material` | 586 |
| [toughness](#routine-toughness-602) | `class_interface_material` | 602 |
| [sn_curve](#routine-sn_curve-618) | `class_interface_material` | 618 |
| [Paris_law](#routine-paris_law-640) | `class_interface_material` | 640 |
| [print_interface_material](#routine-print_interface_material-665) | `class_interface_material` | 665 |

<a id="routine-init-123"></a>
## `init`

Source: `source/libbsam/interface_material.f90:123` through line 175. Scope: `class_interface_material`. Kind: subroutine.

```fortran
subroutine init(self, material_block)
```

**Purpose (source comment):** Setup the interface material using the material's individual interface material block from input file. If a table or stat dist is referenced, these need to be passed in, and should have been created FIRST from the input file (so unlike regular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `material_block` | `type(string_list), intent(in) :: material_block` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `apply_input_data_to_attribute`, `data_block%clean`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-apply_input_data_to_attribute-179"></a>
## `apply_input_data_to_attribute`

Source: `source/libbsam/interface_material.f90:179` through line 283. Scope: `class_interface_material`. Kind: subroutine.

```fortran
subroutine apply_input_data_to_attribute(self, key, val)
```

**Purpose (source comment):** driver for applying input data to interface material parameter

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `type(interface_material), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `key` | `type(string), intent(in) :: key` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `type(string), intent(in) :: val` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `init_param`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_param-287"></a>
## `init_param`

Source: `source/libbsam/interface_material.f90:287` through line 464. Scope: `class_interface_material`. Kind: subroutine.

```fortran
subroutine init_param(param, val)
```

**Purpose (source comment):** setup a specific materal parameter (param) given associated information (val)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `param` | `class(mat_param), allocatable, intent(inout) :: param` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `type(string), intent(in) :: val` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `sys`.

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-get_param_value-468"></a>
## `get_param_value`

Source: `source/libbsam/interface_material.f90:468` through line 492. Scope: `class_interface_material`. Kind: function.

```fortran
function get_param_value(param, table_lookup, dist_lookup) result(val)
```

**Purpose (source comment):** Retrieve the value of the specific material parameter given any necessary arguments

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `param` | `class(mat_param), allocatable, intent(in) :: param` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-penalty-496"></a>
## `penalty`

Source: `source/libbsam/interface_material.f90:496` through line 506. Scope: `class_interface_material`. Kind: function.

```fortran
function penalty(self, table_lookup, dist_lookup) result(K)
```

**Purpose (curated from implementation):** Return cohesive penalty stiffness.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `K`. Declaration: `real(8) :: K`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-tol-510"></a>
## `tol`

Source: `source/libbsam/interface_material.f90:510` through line 520. Scope: `class_interface_material`. Kind: function.

```fortran
function tol(self, table_lookup, dist_lookup)
```

**Purpose (curated from implementation):** Return interface tolerance/compression-increase parameter.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `tol`. Declaration: `real(8) :: tol`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fric-523"></a>
## `fric`

Source: `source/libbsam/interface_material.f90:523` through line 538. Scope: `class_interface_material`. Kind: function.

```fortran
function fric(self, table_lookup, dist_lookup)
```

**Purpose (curated from implementation):** Return friction coefficient, default0 if absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `fric`. Declaration: `real(8) :: fric`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-initval-541"></a>
## `initval`

Source: `source/libbsam/interface_material.f90:541` through line 556. Scope: `class_interface_material`. Kind: function.

```fortran
function initval(self, table_lookup, dist_lookup)
```

**Purpose (curated from implementation):** Return initial/max-gap parameter, default1e12 if absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `initval`. Declaration: `real(8) :: initval`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_knots-565"></a>
## `get_knots`

Source: `source/libbsam/interface_material.f90:565` through line 582. Scope: `class_interface_material`. Kind: function.

```fortran
function get_knots(self, param, xy_data, dim) result(knots)
```

**Purpose (source comment):** This is a special subroutine (2), which is specifically created for Nelson's multilink CZM If the Yt and S in 998 are defined as user functions this subroutine exctracts the knots of the user functions defining these parameters. The function value is the number of knots. knots=-1 for any other type of data including constant,

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `param` | `class(mat_param), allocatable, intent(in) :: param` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `xy_data` | `real(8), allocatable :: xy_data(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `dim` | `integer :: dim` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `knots`. Declaration: `integer :: knots`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-strength-586"></a>
## `strength`

Source: `source/libbsam/interface_material.f90:586` through line 598. Scope: `class_interface_material`. Kind: function.

```fortran
function strength(self, table_lookup, dist_lookup) result(strengths)
```

**Purpose (curated from implementation):** Return interface tensile, compressive and shear strength triple.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `strengths`. Declaration: `real(8) :: strengths(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-toughness-602"></a>
## `toughness`

Source: `source/libbsam/interface_material.f90:602` through line 614. Scope: `class_interface_material`. Kind: function.

```fortran
function toughness(self, table_lookup, dist_lookup) result(toughnesses)
```

**Purpose (curated from implementation):** Return modeI,II,III fracture-energy triple.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `toughnesses`. Declaration: `real(8) :: toughnesses(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-sn_curve-618"></a>
## `sn_curve`

Source: `source/libbsam/interface_material.f90:618` through line 636. Scope: `class_interface_material`. Kind: function.

```fortran
function sn_curve(self, table_lookup, dist_lookup) result(sn_curves)
```

**Purpose (curated from implementation):** Return S1,S2,eta1; missing eta1 defaults2.225.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `sn_curves`. Declaration: `real(8) :: sn_curves(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-paris_law-640"></a>
## `Paris_law`

Source: `source/libbsam/interface_material.f90:640` through line 660. Scope: `class_interface_material`. Kind: function.

```fortran
function Paris_law(self, table_lookup, dist_lookup) result(Paris_laws)
```

**Purpose (curated from implementation):** Return Paris data in orderM1,M2,C1,C2,eta2; missing eta2 defaults2.225.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `Paris_laws`. Declaration: `real(8) :: Paris_laws(5)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-print_interface_material-665"></a>
## `print_interface_material`

Source: `source/libbsam/interface_material.f90:665` through line 703. Scope: `class_interface_material`. Kind: subroutine.

```fortran
subroutine print_interface_material(self, unit)
```

**Purpose (source comment):** overloaded print routine print interface material

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(interface_material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `unit` | `integer, optional :: unit` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
