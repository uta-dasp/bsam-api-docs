# `source/libbsam/mod_fe_utilities.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `11ab75b0f944a43150ebd82774548c49cba8b1f159f925492a03d2c05ca33149`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 28 | `type fe_vector3` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `fe_vector3`

Declaration at line 28: `type fe_vector3`.

| Line | Member declaration | Source comment |
|---|---|---|
| 29 | `real(8)                                 :: coord(3)` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [fe_cross3](#routine-fe_cross3-41) | `fe_utilities` | 41 |
| [fe_mag3](#routine-fe_mag3-67) | `fe_utilities` | 67 |
| [fe_dot3](#routine-fe_dot3-79) | `fe_utilities` | 79 |
| [fe_norm3](#routine-fe_norm3-91) | `fe_utilities` | 91 |
| [cubic_roots](#routine-cubic_roots-112) | `fe_utilities` | 112 |
| [sym_eigen](#routine-sym_eigen-153) | `fe_utilities` | 153 |
| [sort2](#routine-sort2-291) | `fe_utilities` | 291 |
| [sort4](#routine-sort4-314) | `fe_utilities` | 314 |
| [decompose_deformation_gradient](#routine-decompose_deformation_gradient-335) | `fe_utilities` | 335 |
| [deform_mcs_using_F](#routine-deform_mcs_using_f-401) | `fe_utilities` | 401 |
| [write_temporary_mesh](#routine-write_temporary_mesh-482) | `fe_utilities` | 482 |
| [fe_constit_l2g](#routine-fe_constit_l2g-533) | `fe_utilities` | 533 |
| [fe_constit_g2l](#routine-fe_constit_g2l-1389) | `fe_utilities` | 1389 |
| [fe_stress_vector_l2g](#routine-fe_stress_vector_l2g-1414) | `fe_utilities` | 1414 |
| [fe_stress_vector_g2l](#routine-fe_stress_vector_g2l-1468) | `fe_utilities` | 1468 |
| [fe_strain_vector_l2g](#routine-fe_strain_vector_l2g-1493) | `fe_utilities` | 1493 |
| [fe_strain_vector_g2l](#routine-fe_strain_vector_g2l-1547) | `fe_utilities` | 1547 |
| [VoigtMapping](#routine-voigtmapping-1572) | `fe_utilities` | 1572 |
| [jsm_matinv](#routine-jsm_matinv-1589) | `fe_utilities` | 1589 |
| [jsm_det3b3](#routine-jsm_det3b3-1671) | `fe_utilities` | 1671 |
| [c3d8_almansi_strain_calc](#routine-c3d8_almansi_strain_calc-1686) | `fe_utilities` | 1686 |

<a id="routine-fe_cross3-41"></a>
## `fe_cross3`

Source: `source/libbsam/mod_fe_utilities.f90:41` through line 58. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_cross3(a,b,scale)
```

**Purpose (source comment):** Vector cross product

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `type(fe_vector3) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `type(fe_vector3) :: b` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `scale` | `real(8), optional :: scale` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Return: `fe_cross3`. Declaration: `type(fe_vector3) :: fe_cross3`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_mag3-67"></a>
## `fe_mag3`

Source: `source/libbsam/mod_fe_utilities.f90:67` through line 71. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_mag3(a)
```

**Purpose (source comment):** Return the magnitude of a vector

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `type(fe_vector3) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `fe_mag3`. Declaration: `real(8) :: fe_mag3`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_dot3-79"></a>
## `fe_dot3`

Source: `source/libbsam/mod_fe_utilities.f90:79` through line 83. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_dot3(a, b)
```

**Purpose (source comment):** Vector dot product

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `type(fe_vector3) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `type(fe_vector3) :: b` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `fe_dot3`. Declaration: `real(8) :: fe_dot3`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_norm3-91"></a>
## `fe_norm3`

Source: `source/libbsam/mod_fe_utilities.f90:91` through line 104. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine fe_norm3(a)
```

**Purpose (source comment):** Normalize a vector by its magnitude

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `type(fe_vector3) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-cubic_roots-112"></a>
## `cubic_roots`

Source: `source/libbsam/mod_fe_utilities.f90:112` through line 145. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine cubic_roots(a, b, c, d, x1, x2, x3, nr)
```

**Purpose (source comment):** Determine the real roots of a cubic equation

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `real(8) :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the coefficients of ax^3 + bx^2 + cx + d = 0 |
| `b` | `real(8) :: b` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the coefficients of ax^3 + bx^2 + cx + d = 0 |
| `c` | `real(8) :: c` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the coefficients of ax^3 + bx^2 + cx + d = 0 |
| `d` | `real(8) :: d` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the coefficients of ax^3 + bx^2 + cx + d = 0 |
| `x1` | `real(8) :: x1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the three roots |
| `x2` | `real(8) :: x2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the three roots |
| `x3` | `real(8) :: x3` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the three roots |
| `nr` | `integer :: nr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the number of real roots |

Direct `CALL` targets: `pause`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sym_eigen-153"></a>
## `sym_eigen`

Source: `source/libbsam/mod_fe_utilities.f90:153` through line 283. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine sym_eigen(a11, a12, a13, a22, a23, a33, lambda, evect)
```

**Purpose (source comment):** Find eigenvectors and eigenvalues of a 3x3 symmetric matrix

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a11` | `real(8) :: a11` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | components of the symmetric matrix |
| `a12` | `real(8) :: a12` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | components of the symmetric matrix |
| `a13` | `real(8) :: a13` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | components of the symmetric matrix |
| `a22` | `real(8) :: a22` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | components of the symmetric matrix |
| `a23` | `real(8) :: a23` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | components of the symmetric matrix |
| `a33` | `real(8) :: a33` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | components of the symmetric matrix |
| `lambda` | `real(8), dimension(3) :: lambda` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `evect` | `type(fe_vector3), dimension(3) :: evect` | `not declared` | `(3)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `cubic_roots`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sort2-291"></a>
## `sort2`

Source: `source/libbsam/mod_fe_utilities.f90:291` through line 306. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine sort2(a,b)
```

**Purpose (source comment):** Sort two numbers in ascending order

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `integer :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `integer :: b` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-sort4-314"></a>
## `sort4`

Source: `source/libbsam/mod_fe_utilities.f90:314` through line 327. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine sort4(a,b,c,d)
```

**Purpose (source comment):** Sort four numbers in descending order

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `integer :: a` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `b` | `integer :: b` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `c` | `integer :: c` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `d` | `integer :: d` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `sort2`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-decompose_deformation_gradient-335"></a>
## `decompose_deformation_gradient`

Source: `source/libbsam/mod_fe_utilities.f90:335` through line 393. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine decompose_deformation_gradient(F, U, R)
```

**Purpose (source comment):** Decompose the deformation gradient, F, into rotation, R, and right-stretch, U, tensors

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `F` | `real(8) :: F(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | deformation gradient |
| `U` | `real(8) :: U(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | right-stretch tensor |
| `R` | `real(8) :: R(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | rotation tensor |

Direct `CALL` targets: `dspevd`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-deform_mcs_using_f-401"></a>
## `deform_mcs_using_F`

Source: `source/libbsam/mod_fe_utilities.f90:401` through line 474. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine deform_mcs_using_F(qp,elem,U,R,def_grad_center)
```

**Purpose (source comment):** Transform the dynamic MCS using the rotation and right-stretch tensors (decomposed deformation gradient)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `qp` | `integer :: qp` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the quadpoint index |
| `elem` | `type(fe_element), pointer :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | the element |
| `U` | `real(8) :: U(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | right stretch tensor (F=RU) |
| `R` | `real(8) :: R(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | rotation tensor (F=RU) |
| `def_grad_center` | `real(8), optional :: def_grad_center(:,:)` | `not declared` | `(:,:)` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_types`.

<a id="routine-write_temporary_mesh-482"></a>
## `write_temporary_mesh`

Source: `source/libbsam/mod_fe_utilities.f90:482` through line 525. Scope: `fe_utilities`. Kind: subroutine.

```fortran
subroutine write_temporary_mesh(group)
```

**Purpose (source comment):** Transform the dynamic MCS using the rotation and right-stretch tensors (decomposed deformation gradient)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group), target :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `USE` dependencies: `fe_types`.

<a id="routine-fe_constit_l2g-533"></a>
## `fe_constit_l2g`

Source: `source/libbsam/mod_fe_utilities.f90:533` through line 1381. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_constit_l2g(cl, a) result(cg)
```

**Purpose (source comment):** Rotate material properties tensor from loval to global

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `cl` | `real(8) :: cl(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Constitutive tensor in local (material) coordinates |
| `a` | `real(8) :: a(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | material c.s. basis vectors |

Return: `cg`. Declaration: `real(8) :: cg(size(cl,1),size(cl,2))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_constit_g2l-1389"></a>
## `fe_constit_g2l`

Source: `source/libbsam/mod_fe_utilities.f90:1389` through line 1406. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_constit_g2l(Cg, MCS) result(Cl)
```

**Purpose (source comment):** Rotate material properties tensor from global to local

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Cg` | `real(8) :: Cg(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Constitutive tensor in global coordinates |
| `MCS` | `real(8) :: MCS(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Material coordinate system |

Return: `Cl`. Declaration: `real(8) :: Cl(size(Cg,1),size(Cg,2))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_stress_vector_l2g-1414"></a>
## `fe_stress_vector_l2g`

Source: `source/libbsam/mod_fe_utilities.f90:1414` through line 1460. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_stress_vector_l2g(Sl, MCS) result(Sg)
```

**Purpose (source comment):** Rotate stress tensor from local to global

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Sl` | `real(8) :: Sl(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Local compact stress |
| `MCS` | `real(8) :: MCS(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Material coordinate system |

Return: `Sg`. Declaration: `real(8) :: Sg(size(Sl,1))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_stress_vector_g2l-1468"></a>
## `fe_stress_vector_g2l`

Source: `source/libbsam/mod_fe_utilities.f90:1468` through line 1485. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_stress_vector_g2l(Sg, MCS) result(Sl)
```

**Purpose (source comment):** Rotate stress tensor from global to local

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Sg` | `real(8) :: Sg(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Local compact stress |
| `MCS` | `real(8) :: MCS(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Material coordinate system |

Return: `Sl`. Declaration: `real(8) :: Sl(size(Sg,1))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_strain_vector_l2g-1493"></a>
## `fe_strain_vector_l2g`

Source: `source/libbsam/mod_fe_utilities.f90:1493` through line 1539. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_strain_vector_l2g(El, MCS) result(Eg)
```

**Purpose (source comment):** Rotate strain tensor from local to global

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `El` | `real(8) :: El(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Local compact strain |
| `MCS` | `real(8) :: MCS(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Material coordinate system |

Return: `Eg`. Declaration: `real(8) :: Eg(size(El,1))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-fe_strain_vector_g2l-1547"></a>
## `fe_strain_vector_g2l`

Source: `source/libbsam/mod_fe_utilities.f90:1547` through line 1564. Scope: `fe_utilities`. Kind: function.

```fortran
function fe_strain_vector_g2l(Eg, MCS) result(El)
```

**Purpose (source comment):** Rotate strain tensor from global to local

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `Eg` | `real(8) :: Eg(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Local compact stress |
| `MCS` | `real(8) :: MCS(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Material coordinate system |

Return: `El`. Declaration: `real(8) :: El(size(Eg,1))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-voigtmapping-1572"></a>
## `VoigtMapping`

Source: `source/libbsam/mod_fe_utilities.f90:1572` through line 1581. Scope: `fe_utilities`. Kind: function.

```fortran
function VoigtMapping(idx) result(indices)
```

**Purpose (source comment):** Return expanded indices from compacted indices

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `idx` | `integer :: idx` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `indices`. Declaration: `integer :: indices(2)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-jsm_matinv-1589"></a>
## `jsm_matinv`

Source: `source/libbsam/mod_fe_utilities.f90:1589` through line 1663. Scope: `fe_utilities`. Kind: function.

```fortran
function jsm_matinv(a) result(ainv)
```

**Purpose (source comment):** Get inverse of matrix (return result)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `real(DP) :: a(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `ainv`. Declaration: `real(DP) :: ainv(size(a,1),size(a,1))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `iso_fortran_env`, `nrutil`, `sys`.

Direct `CALL` targets: `error`, `swap`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-jsm_det3b3-1671"></a>
## `jsm_det3b3`

Source: `source/libbsam/mod_fe_utilities.f90:1671` through line 1678. Scope: `fe_utilities`. Kind: function.

```fortran
function jsm_det3b3(a) result(det)
```

**Purpose (source comment):** Get determinant of 3by3 matrix (return result)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `a` | `real(8) :: a(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `det`. Declaration: `real(8) :: det`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-c3d8_almansi_strain_calc-1686"></a>
## `c3d8_almansi_strain_calc`

Source: `source/libbsam/mod_fe_utilities.f90:1686` through line 1730. Scope: `fe_utilities`. Kind: function.

```fortran
function c3d8_almansi_strain_calc(gle, a) result(ee)
```

**Purpose (source comment):** Calculate almansi (or eulerian) strain tensor from green lagrange strain

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `gle` | `real(8) :: gle(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | compact strain (green-lagrange-strain) |
| `a` | `real(8) :: a(:,:)` | `not declared` | `(:,:)` | required / not marked OPTIONAL | this should be the inverse deformation gradient |

Return: `ee`. Declaration: `real(8) :: ee(size(gle,1))`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
