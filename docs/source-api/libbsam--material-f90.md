# `source/libbsam/material.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `4581f712ad719d5f5e2b487d4573cc7c1b3373171cec0a1a1358e20957f17c31`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 26 | `type material` |
| 89 | `procedure :: init` |
| 93 | `procedure :: ymod` |
| 94 | `procedure :: smod` |
| 95 | `procedure :: inv_nls_comp` |
| 96 | `procedure :: poisson` |
| 98 | `procedure :: xstrength` |
| 99 | `procedure :: ystrength` |
| 100 | `procedure :: sstrength` |
| 102 | `procedure :: Gx` |
| 103 | `procedure :: Fx` |
| 104 | `procedure :: Fg` |
| 106 | `procedure :: density` |
| 108 | `procedure :: alpha` |
| 109 | `procedure :: beta` |
| 110 | `procedure :: load_vector` |
| 112 | `procedure :: sn_curve` |
| 115 | `procedure :: iymod` |
| 116 | `procedure :: ipoisson` |
| 117 | `procedure :: pstress` |
| 118 | `procedure :: hdmod` |
| 122 | `procedure :: write => print_material` |
| 123 | `procedure :: print_material` |
| 127 | `private :: init` |
| 128 | `private :: apply_input_data_to_attribute` |
| 129 | `private :: init_param` |
| 130 | `private :: get_param_value` |
| 131 | `private :: ymod` |
| 132 | `private :: smod` |
| 133 | `private :: poisson` |
| 134 | `private :: xstrength` |
| 135 | `private :: ystrength` |
| 136 | `private :: sstrength` |
| 137 | `private :: Gx` |
| 138 | `private :: Fx` |
| 139 | `private :: Fg` |
| 140 | `private :: density` |
| 141 | `private :: alpha` |
| 142 | `private :: beta` |
| 143 | `private :: load_vector` |
| 144 | `private :: sn_curve` |
| 145 | `private :: print_material` |
| 146 | `private :: iymod` |
| 147 | `private :: ipoisson` |
| 148 | `private :: pstress` |
| 149 | `private :: hdmod` |
| 606 | `type is (stat_table_param)` |
| 610 | `type is (ufunc_param)` |
| 613 | `type is (table_param)` |
| 617 | `type is (stat_param)` |
| 621 | `type is (poly_param)` |
| 627 | `type is (mat_param)` |
| 815 | `type is (ufunc_param)` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `material`

Declaration at line 26: `type material`.

| Line | Member declaration | Source comment |
|---|---|---|
| 28 | `class(mat_param), allocatable :: E11_, E22_, E33_` | longitudinal, transverse, and through-thickness moduli |
| 29 | `class(mat_param), allocatable :: G13_, G23_, G12_` | Shear stiffness |
| 30 | `class(mat_param), allocatable :: nu13_, nu23_, nu12_` | Poisson's ratio |
| 33 | `class(mat_param), allocatable :: Xt_, Xc_` | Longitudinal tensile and compressive strength |
| 34 | `class(mat_param), allocatable :: Yt_, Yc_` | Transverse tensile and compressive strength |
| 35 | `class(mat_param), allocatable :: S_, S13_` | In-plane and transverse shear strength (S_ is really S12_) |
| 36 | `class(mat_param), allocatable :: S12_, S23_` | full shear strength definition (these two are used to replace the legacy "S_") |
| 39 | `class(mat_param), allocatable :: Gxt_, Gxc_` | Fiber failure CZM traction-separation total area |
| 40 | `class(mat_param), allocatable :: Fxt_, Fxc_` | Fiber failure CZM traction-separation curve Fx ratio |
| 41 | `class(mat_param), allocatable :: Fgt_, Fgc_` | Fiber failure CZM traction-separation curve Gx ratio |
| 44 | `class(mat_param), allocatable :: e_` | Yong's Mudulus for isotropic materials |
| 45 | `class(mat_param), allocatable :: nu_` | Possion's ratio for isotropic materials |
| 46 | `class(mat_param), allocatable :: y0_, yinf_` | Initial yield stress and the ultimate yield stress |
| 47 | `class(mat_param), allocatable :: pbeta_` | Parameter |
| 48 | `class(mat_param), allocatable :: hiso_, hkin_` | Isotropic and kinematic hardening modulus |
| 53 | `real(8) :: fiber_cutoff = -1.d0` | Not documented. |
| 56 | `real(8) :: MCA = 45.d0` | Not documented. |
| 59 | `real(8) :: cure_temp = -460` | Not documented. |
| 62 | `real(8) :: test_temp  = -460` | Not documented. |
| 65 | `real(8) :: AMP = -1` | Not documented. |
| 68 | `character(8) :: cdm = "LaRC04"` | Not documented. |
| 71 | `class(mat_param), allocatable :: rho_` | Not documented. |
| 74 | `class(mat_param), allocatable :: a11_, a22_, a33_` | thermal |
| 75 | `class(mat_param), allocatable :: b11_, b22_, b33_` | swelling |
| 76 | `class(mat_param), allocatable :: lv1_, lv2_, lv3_, lv4_, lv5_, lv6_` | load vector |
| 79 | `class(mat_param), allocatable :: S1_, S2_, eta1_` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [init](#routine-init-162) | `class_material` | 162 |
| [apply_input_data_to_attribute](#routine-apply_input_data_to_attribute-220) | `class_material` | 220 |
| [init_param](#routine-init_param-409) | `class_material` | 409 |
| [get_param_value](#routine-get_param_value-636) | `class_material` | 636 |
| [print_material](#routine-print_material-672) | `class_material` | 672 |
| [ymod](#routine-ymod-759) | `class_material` | 759 |
| [smod](#routine-smod-776) | `class_material` | 776 |
| [inv_nls_comp](#routine-inv_nls_comp-803) | `class_material` | 803 |
| [poisson](#routine-poisson-827) | `class_material` | 827 |
| [xstrength](#routine-xstrength-843) | `class_material` | 843 |
| [ystrength](#routine-ystrength-858) | `class_material` | 858 |
| [sstrength](#routine-sstrength-873) | `class_material` | 873 |
| [Gx](#routine-gx-897) | `class_material` | 897 |
| [Fx](#routine-fx-912) | `class_material` | 912 |
| [Fg](#routine-fg-927) | `class_material` | 927 |
| [density](#routine-density-942) | `class_material` | 942 |
| [alpha](#routine-alpha-956) | `class_material` | 956 |
| [beta](#routine-beta-972) | `class_material` | 972 |
| [load_vector](#routine-load_vector-988) | `class_material` | 988 |
| [sn_curve](#routine-sn_curve-1007) | `class_material` | 1007 |
| [iymod](#routine-iymod-1028) | `class_material` | 1028 |
| [ipoisson](#routine-ipoisson-1042) | `class_material` | 1042 |
| [pstress](#routine-pstress-1055) | `class_material` | 1055 |
| [hdmod](#routine-hdmod-1069) | `class_material` | 1069 |

<a id="routine-init-162"></a>
## `init`

Source: `source/libbsam/material.f90:162` through line 216. Scope: `class_material`. Kind: subroutine.

```fortran
subroutine init(self, material_block)
```

**Purpose (source comment):** Setup the material using the material's individual material block from input file. If a table or stat dist is referenced, these need to be passed in, and should have been created FIRST from the input file (so unlike regular

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `material_block` | `type(string_list), intent(in) :: material_block` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `apply_input_data_to_attribute`, `data_block%clean`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-apply_input_data_to_attribute-220"></a>
## `apply_input_data_to_attribute`

Source: `source/libbsam/material.f90:220` through line 405. Scope: `class_material`. Kind: subroutine.

```fortran
subroutine apply_input_data_to_attribute(self, key, val)
```

**Purpose (source comment):** driver for applying input data to material parameter - this is the meat of the input/initialization routine

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `type(material), intent(inout) :: self` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `key` | `type(string), intent(in) :: key` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `val` | `type(string), intent(in) :: val` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `init_param`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-init_param-409"></a>
## `init_param`

Source: `source/libbsam/material.f90:409` through line 632. Scope: `class_material`. Kind: subroutine.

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

<a id="routine-get_param_value-636"></a>
## `get_param_value`

Source: `source/libbsam/material.f90:636` through line 666. Scope: `class_material`. Kind: function.

```fortran
function get_param_value(param, table_lookup, dist_lookup, strain, strength, derivative) result(val)
```

**Purpose (source comment):** Retrieve the value of the specific material parameter given any necessary arguments

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `param` | `class(mat_param), allocatable, intent(in) :: param` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strain` | `real(8), intent(in), optional :: strain` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `strength` | `real(8), intent(in), optional :: strength` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
| `derivative` | `real(8), intent(out), optional :: derivative` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Return: `val`. Declaration: `real(8) :: val`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-print_material-672"></a>
## `print_material`

Source: `source/libbsam/material.f90:672` through line 753. Scope: `class_material`. Kind: subroutine.

```fortran
subroutine print_material(self, print_unit,mat_type)
```

**Purpose (source comment):** overloaded print routine print material

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `print_unit` | `integer, optional :: print_unit` | `not declared` | `scalar / see type` | optional; see declaration | ZG add the print out for isotropic materials |
| `mat_type` | `integer, optional :: mat_type` | `not declared` | `scalar / see type` | optional; see declaration | ZG add the print out for isotropic materials |

<a id="routine-ymod-759"></a>
## `ymod`

Source: `source/libbsam/material.f90:759` through line 772. Scope: `class_material`. Kind: function.

```fortran
function ymod(self, table_lookup, dist_lookup, strain) result(ymods)
```

**Purpose (curated from implementation):** Return three Young moduli ordered11,22,33.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |
| `strain` | `real(8), intent(in), optional :: strain(3)` | `in` | `(3)` | optional; see declaration | Optional material strain vector; required by consumers using strain-dependent parameter representations. (curated from implementation at the stated source location) |

Return: `ymods`. Declaration: `real(8) :: ymods(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-smod-776"></a>
## `smod`

Source: `source/libbsam/material.f90:776` through line 793. Scope: `class_material`. Kind: function.

```fortran
function smod(self, table_lookup, dist_lookup, strain, deriv) result(smods)
```

**Purpose (curated from implementation):** Return three secant shear moduli ordered13,23,12 and optional tangents.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |
| `strain` | `real(8), intent(in), optional :: strain(3)` | `in` | `(3)` | optional; see declaration | Optional material strain vector; required by consumers using strain-dependent parameter representations. (curated from implementation at the stated source location) |
| `deriv` | `real(8), intent(out), optional :: deriv(3)` | `out` | `(3)` | optional; see declaration | Returned shear tangent moduli for the three directions. (curated from implementation at the stated source location) |

Return: `smods`. Declaration: `real(8) :: smods(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-inv_nls_comp-803"></a>
## `inv_nls_comp`

Source: `source/libbsam/material.f90:803` through line 822. Scope: `class_material`. Kind: function.

```fortran
function inv_nls_comp(self, ph0, s1122, S12) result(vals)
```

**Purpose (source comment):** This is a special subroutine, which is specifically created for finding the shear defomation angle in NLS version of LarC04. this is a material level function which is specifically created for a ufunction type masterial parameter such as %s12_ etc. It bypasses the class chain and identifies the specific user function

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ph0` | `real(8) :: ph0` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working parameters |
| `s1122` | `real(8) :: s1122` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working parameters |
| `S12` | `real(8) :: S12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | working parameters |

Return: `vals`. Declaration: `real(8) :: vals(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-poisson-827"></a>
## `poisson`

Source: `source/libbsam/material.f90:827` through line 839. Scope: `class_material`. Kind: function.

```fortran
function poisson(self, table_lookup, dist_lookup) result(poissons)
```

**Purpose (curated from implementation):** Return three Poisson ratios ordered13,23,12.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `poissons`. Declaration: `real(8) :: poissons(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-xstrength-843"></a>
## `xstrength`

Source: `source/libbsam/material.f90:843` through line 854. Scope: `class_material`. Kind: function.

```fortran
function xstrength(self, table_lookup, dist_lookup) result(xstrengths)
```

**Purpose (curated from implementation):** Return longitudinal tensile/compressive strength pair.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `xstrengths`. Declaration: `real(8) :: xstrengths(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-ystrength-858"></a>
## `ystrength`

Source: `source/libbsam/material.f90:858` through line 869. Scope: `class_material`. Kind: function.

```fortran
function ystrength(self, table_lookup, dist_lookup) result(ystrengths)
```

**Purpose (curated from implementation):** Return transverse tensile/compressive strength pair.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `ystrengths`. Declaration: `real(8) :: ystrengths(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-sstrength-873"></a>
## `sstrength`

Source: `source/libbsam/material.f90:873` through line 893. Scope: `class_material`. Kind: function.

```fortran
function sstrength(self, table_lookup, dist_lookup) result(sstrengths)
```

**Purpose (curated from implementation):** Return shear strengths ordered13,23,12; historical s overrides s12.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `sstrengths`. Declaration: `real(8) :: sstrengths(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-gx-897"></a>
## `Gx`

Source: `source/libbsam/material.f90:897` through line 908. Scope: `class_material`. Kind: function.

```fortran
function Gx(self, table_lookup, dist_lookup) result(Gxs)
```

**Purpose (curated from implementation):** Return tensile/compressive fiber fracture-energy pair.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `Gxs`. Declaration: `real(8) :: Gxs(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fx-912"></a>
## `Fx`

Source: `source/libbsam/material.f90:912` through line 923. Scope: `class_material`. Kind: function.

```fortran
function Fx(self, table_lookup, dist_lookup) result(Fxs)
```

**Purpose (curated from implementation):** Return tensile/compressive fiber stress-shape ratio pair.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `Fxs`. Declaration: `real(8) :: Fxs(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fg-927"></a>
## `Fg`

Source: `source/libbsam/material.f90:927` through line 938. Scope: `class_material`. Kind: function.

```fortran
function Fg(self, table_lookup, dist_lookup) result(Fgs)
```

**Purpose (curated from implementation):** Return tensile/compressive fiber energy-shape ratio pair.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `Fgs`. Declaration: `real(8) :: Fgs(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-density-942"></a>
## `density`

Source: `source/libbsam/material.f90:942` through line 952. Scope: `class_material`. Kind: function.

```fortran
function density(self, table_lookup, dist_lookup) result(rho)
```

**Purpose (curated from implementation):** Return historical density field, interpreted as ply/element thickness in current CDM consumers.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `rho`. Declaration: `real(8) :: rho`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-alpha-956"></a>
## `alpha`

Source: `source/libbsam/material.f90:956` through line 968. Scope: `class_material`. Kind: function.

```fortran
function alpha(self, table_lookup, dist_lookup) result(alphas)
```

**Purpose (curated from implementation):** Return three thermal expansion coefficients.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `alphas`. Declaration: `real(8) :: alphas(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-beta-972"></a>
## `beta`

Source: `source/libbsam/material.f90:972` through line 984. Scope: `class_material`. Kind: function.

```fortran
function beta(self, table_lookup, dist_lookup) result(betas)
```

**Purpose (curated from implementation):** Return three moisture swelling coefficients.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `betas`. Declaration: `real(8) :: betas(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-load_vector-988"></a>
## `load_vector`

Source: `source/libbsam/material.f90:988` through line 1003. Scope: `class_material`. Kind: function.

```fortran
function load_vector(self, table_lookup, dist_lookup) result(load_vectors)
```

**Purpose (curated from implementation):** Return six prescribed nonmechanical/load-vector components.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `load_vectors`. Declaration: `real(8) :: load_vectors(6)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-sn_curve-1007"></a>
## `sn_curve`

Source: `source/libbsam/material.f90:1007` through line 1025. Scope: `class_material`. Kind: function.

```fortran
function sn_curve(self, table_lookup, dist_lookup) result(sn_curves)
```

**Purpose (curated from implementation):** Return S1,S2,eta1; missing eta1 defaults2.225.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `sn_curves`. Declaration: `real(8) :: sn_curves(3)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-iymod-1028"></a>
## `iymod`

Source: `source/libbsam/material.f90:1028` through line 1039. Scope: `class_material`. Kind: function.

```fortran
function iymod(self, table_lookup, dist_lookup, strain) result(iymods)
```

**Purpose (curated from implementation):** Return isotropic Young modulus array for plasticity.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |
| `strain` | `real(8), intent(in), optional :: strain(3)` | `in` | `(3)` | optional; see declaration | Optional material strain vector; required by consumers using strain-dependent parameter representations. (curated from implementation at the stated source location) |

Return: `iymods`. Declaration: `real(8) :: iymods(1)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-ipoisson-1042"></a>
## `ipoisson`

Source: `source/libbsam/material.f90:1042` through line 1052. Scope: `class_material`. Kind: function.

```fortran
function ipoisson(self, table_lookup, dist_lookup) result(ipoissons)
```

**Purpose (curated from implementation):** Return isotropic Poisson ratio array for plasticity.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `ipoissons`. Declaration: `real(8) :: ipoissons(1)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-pstress-1055"></a>
## `pstress`

Source: `source/libbsam/material.f90:1055` through line 1066. Scope: `class_material`. Kind: function.

```fortran
function pstress(self, table_lookup, dist_lookup) result(pstresses)
```

**Purpose (curated from implementation):** Return plastic yield/saturation parameters.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |

Return: `pstresses`. Declaration: `real(8) :: pstresses(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-hdmod-1069"></a>
## `hdmod`

Source: `source/libbsam/material.f90:1069` through line 1082. Scope: `class_material`. Kind: function.

```fortran
function hdmod(self, table_lookup, dist_lookup,strain) result(hdmods)
```

**Purpose (curated from implementation):** Return isotropic and kinematic hardening moduli.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `self` | `class(material), intent(in) :: self` | `in` | `scalar / see type` | required / not marked OPTIONAL | Initialized material/interface instance. (curated from implementation at the stated source location) |
| `table_lookup` | `real(8), intent(in), optional :: table_lookup(:)` | `in` | `(:)` | optional; see declaration | Optional real state vector, conventionally(temperature, moisture, time, fiber volume fraction). (curated from implementation at the stated source location) |
| `dist_lookup` | `integer, intent(in), optional :: dist_lookup` | `in` | `scalar / see type` | optional; see declaration | Optional integration-point index selecting a statistical multiplier. (curated from implementation at the stated source location) |
| `strain` | `real(8), intent(in), optional :: strain(3)` | `in` | `(3)` | optional; see declaration | Optional material strain vector; required by consumers using strain-dependent parameter representations. (curated from implementation at the stated source location) |

Return: `hdmods`. Declaration: `real(8) :: hdmods(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
