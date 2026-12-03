# `source/libbsam/material_param.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `7e700f4c504c736c4980e03870192ec3e7616b827c45a7c24ab74f0f979adc6e`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 27 | `type mat_param` |
| 30 | `procedure :: get => get_constant` |
| 35 | `type, extends(mat_param) :: table_param` |
| 38 | `procedure :: get => get_table` |
| 43 | `type, extends(mat_param) :: ufunc_param` |
| 46 | `procedure :: get => get_ufunc_secant_der` |
| 51 | `type, extends(mat_param) :: stat_param` |
| 55 | `procedure :: get => get_dist` |
| 60 | `type, extends(mat_param) :: stat_table_param` |
| 64 | `procedure :: get => get_stat_table` |
| 69 | `type, extends(mat_param) :: poly_param` |
| 72 | `procedure :: get => get_polynomial` |
| 301 | `type material_param` |
| 323 | `generic :: assignment(=) => setup_material_param` |
| 324 | `procedure :: setup_material_param` |
| 327 | `procedure :: get` |
| 333 | `private :: setup_material_param` |
| 334 | `private :: get` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `mat_param`

Declaration at line 27: `type mat_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 28 | `real(8) :: val` | Not documented. |

### `table_param`

Declaration at line 35: `type, extends(mat_param) :: table_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 36 | `type(table), pointer :: tab => null()` | Not documented. |

### `ufunc_param`

Declaration at line 43: `type, extends(mat_param) :: ufunc_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 44 | `type(ufunction), pointer :: ufunc => null()` | Not documented. |

### `stat_param`

Declaration at line 51: `type, extends(mat_param) :: stat_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 52 | `type(statistical_dist), pointer :: stat => null()` | Not documented. |
| 53 | `real(8)                         :: init_val` | Not documented. |

### `stat_table_param`

Declaration at line 60: `type, extends(mat_param) :: stat_table_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 61 | `type(table), pointer :: tab => null()` | Not documented. |
| 62 | `type(statistical_dist), pointer :: stat => null()` | Not documented. |

### `poly_param`

Declaration at line 69: `type, extends(mat_param) :: poly_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 70 | `type(table_ptr), allocatable :: poly_ptr(:)` | Not documented. |

### `material_param`

Declaration at line 301: `type material_param`.

| Line | Member declaration | Source comment |
|---|---|---|
| 304 | `real(8) :: r_val` | Not documented. |
| 307 | `type(statistical_dist), pointer :: stat` | Not documented. |
| 308 | `real(8)                         :: init_val` | Not documented. |
| 312 | `type(table), pointer :: tab` | Not documented. |
| 315 | `type(table_ptr), allocatable :: poly_ptr(:)` | Not documented. |
| 316 | `real(8) :: poly_cutoff_eps_crit = 999.d0` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [get_constant](#routine-get_constant-83) | `class_mat_param` | 83 |
| [get_table](#routine-get_table-100) | `class_mat_param` | 100 |
| [get_ufunc_secant_der](#routine-get_ufunc_secant_der-120) | `class_mat_param` | 120 |
| [get_dist](#routine-get_dist-155) | `class_mat_param` | 155 |
| [get_stat_table](#routine-get_stat_table-173) | `class_mat_param` | 173 |
| [get_polynomial](#routine-get_polynomial-191) | `class_mat_param` | 191 |
| [setup_material_param](#routine-setup_material_param-342) | `class_material_param` | 342 |
| [get](#routine-get-484) | `class_material_param` | 484 |

<a id="routine-get_constant-83"></a>
## `get_constant`

Source: `source/libbsam/material_param.f90:83` through line 97. Scope: `class_mat_param`. Kind: function.

```fortran
function get_constant(self, table_l, dist_l, strain_in, strength_in,derivative) result(val)
```

**Purpose (source comment):** NOTE: The get procedures must have same number of arguments, so we always have: (table_lookup, dist_lookup, strain, strength). Since these are all optional, you must either give all values in correct order (could be dummy), or specify the name

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(mat_param), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | ignored for constant |
| `dist_l` | `integer, intent(in), optional :: dist_l` | `in` | `scalar / see type` | optional; see declaration | ignored for constant |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | ignored for constant |
| `strength_in` | `real(8), intent(in), optional :: strength_in` | `in` | `scalar / see type` | optional; see declaration | ignored for constant |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_table-100"></a>
## `get_table`

Source: `source/libbsam/material_param.f90:100` through line 115. Scope: `class_mat_param`. Kind: function.

```fortran
function get_table(self, table_l, dist_l, strain_in, strength_in,derivative) result(val)
```

**Purpose (source comment):** get table_param value

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(table_param), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `dist_l` | `integer, intent(in), optional :: dist_l` | `in` | `scalar / see type` | optional; see declaration | ignored for table |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | ignored for table |
| `strength_in` | `real(8), intent(in), optional :: strength_in` | `in` | `scalar / see type` | optional; see declaration | ignored for table |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_ufunc_secant_der-120"></a>
## `get_ufunc_secant_der`

Source: `source/libbsam/material_param.f90:120` through line 151. Scope: `class_mat_param`. Kind: function.

```fortran
function get_ufunc_secant_der(self, table_l, dist_l, strain_in, strength_in, derivative) result(val)
```

**Purpose (source comment):** get ufunc secant derivative value - for shear modulus calculation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(ufunc_param), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | ignored for ufunc |
| `dist_l` | `integer, intent(in), optional :: dist_l` | `in` | `scalar / see type` | optional; see declaration | ignored for ufunc |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strength_in` | `real(8), intent(in), optional :: strength_in` | `in` | `scalar / see type` | optional; see declaration | ignored for ufunc |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_dist-155"></a>
## `get_dist`

Source: `source/libbsam/material_param.f90:155` through line 170. Scope: `class_mat_param`. Kind: function.

```fortran
function get_dist(self, table_l, dist_l, strain_in, strength_in,derivative) result(val)
```

**Purpose (source comment):** get stat_param value -

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(stat_param), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | ignored for dist |
| `dist_l` | `integer, intent(in), optional :: dist_l` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | ignored for dist |
| `strength_in` | `real(8), intent(in), optional :: strength_in` | `in` | `scalar / see type` | optional; see declaration | ignored for dist |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_stat_table-173"></a>
## `get_stat_table`

Source: `source/libbsam/material_param.f90:173` through line 188. Scope: `class_mat_param`. Kind: function.

```fortran
function get_stat_table(self, table_l, dist_l, strain_in, strength_in,derivative) result(val)
```

**Purpose (source comment):** get stat_table_param value

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(stat_table_param), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `dist_l` | `integer, intent(in), optional :: dist_l` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | ignored for stat_table |
| `strength_in` | `real(8), intent(in), optional :: strength_in` | `in` | `scalar / see type` | optional; see declaration | ignored for stat_table |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_polynomial-191"></a>
## `get_polynomial`

Source: `source/libbsam/material_param.f90:191` through line 266. Scope: `class_mat_param`. Kind: function.

```fortran
function get_polynomial(self, table_l, dist_l, strain_in, strength_in,derivative) result(val)
```

**Purpose (source comment):** get poly_param value

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(poly_param), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `dist_l` | `integer, intent(in), optional :: dist_l` | `in` | `scalar / see type` | optional; see declaration | ignored for poly |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strength_in` | `real(8), intent(in), optional :: strength_in` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-setup_material_param-342"></a>
## `setup_material_param`

Source: `source/libbsam/material_param.f90:342` through line 480. Scope: `class_material_param`. Kind: subroutine.

```fortran
subroutine setup_material_param(self, val)
```

**Purpose (source comment):** Setup a material parameter from the variable functions it references in the given value string, e.g., E11 = stat_<stat_name>_<init_val>, or E11 = table_<table_name>, or it can have reference to multiple such functions.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material_param), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `type(string), intent(in) :: val` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-get-484"></a>
## `get`

Source: `source/libbsam/material_param.f90:484` through line 570. Scope: `class_material_param`. Kind: function.

```fortran
function get(self, table_l, stat_dist_l, strain_in, strength, derivative) result(val)
```

**Purpose (source comment):** Return the value of the material param using the given lookups.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material_param) :: self` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_l` | `real(8), intent(in), optional :: table_l(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `stat_dist_l` | `integer, intent(in), optional :: stat_dist_l` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strain_in` | `real(8), intent(in), optional :: strain_in` | `in` | `scalar / see type` | optional; see declaration | strain gets used in poly |
| `strength` | `real(8), intent(in), optional :: strength` | `in` | `scalar / see type` | optional; see declaration | strength gets used in poly |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | for ufunc provides the derivative for tangent stiffness |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
