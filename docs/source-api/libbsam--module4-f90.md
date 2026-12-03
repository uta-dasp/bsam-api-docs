# `source/libbsam/module4.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `559cd7ad3759242863add5cb08b0138833d6a9b7279515e1b97aa5b71165344b`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 20 | `TYPE input_con_t` |
| 93 | `TYPE input_MAT_STAT_t` |
| 132 | `TYPE mises_para_t` |
| 138 | `TYPE input_mat_t` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `input_con_t`

Declaration at line 20: `TYPE input_con_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 21 | `INTEGER :: type,  xyzload, mic, fatigue, mic_array(3)` | Not documented. |
| 22 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 23 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 24 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 25 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 26 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 28 | `INTEGER :: ninterval` | /0/ |
| 29 | `REAL(8), DIMENSION(:), POINTER :: intervals` | Not documented. |

### `input_MAT_STAT_t`

Declaration at line 93: `TYPE input_MAT_STAT_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 94 | `INTEGER :: type` | Not documented. |
| 96 | `Logical :: status` | Not documented. |
| 97 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 98 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 99 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 100 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 102 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 104 | `REAL(8), DIMENSION(:), POINTER :: distribution` | Not documented. |
| 106 | `REAL(8), DIMENSION(:,:), POINTER :: Stat_strengTH` | Not documented. |
| 107 | `CHARACTER(LEN=max_path) :: file_name` | Not documented. |
| 110 | `REAL(8) :: xyz(3)` | Not documented. |
| 111 | `INTEGER :: approximation, maxseed, maxelem, element` | Not documented. |
| 112 | `CHARACTER(20) :: filename` | Not documented. |

### `mises_para_t`

Declaration at line 132: `TYPE mises_para_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 133 | `REAL(8)::e,nu,y0,yinf,beta,h_iso,h_kin,g` | Not documented. |

### `input_mat_t`

Declaration at line 138: `TYPE input_mat_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 139 | `INTEGER :: type` | Not documented. |
| 140 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 141 | `INTEGER, DIMENSION(:), POINTER :: UCcluster` | Not documented. |
| 142 | `CHARACTER(LEN=80), DIMENSION(:), POINTER :: UCphase` | Not documented. |
| 143 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 144 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 145 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 146 | `REAL(8), DIMENSION(:,:,:), POINTER :: compro` | /bmv/ |
| 147 | `REAL(8), DIMENSION(:,:), POINTER :: strength` | Not documented. |
| 148 | `REAL(8), DIMENSION(:,:), POINTER :: UCstrain` | Not documented. |
| 149 | `REAL(8), DIMENSION(:,:), POINTER :: UCcoordinate` | Not documented. |
| 150 | `REAL(8), DIMENSION(:), POINTER :: volfrac` | Not documented. |
| 151 | `REAL(8), DIMENSION(:), POINTER :: density` | Not documented. |
| 152 | `REAL(8):: microT` | Not documented. |
| 153 | `CHARACTER(LEN=80) :: name, mat_note` | ZG add mat_note |
| 154 | `CHARACTER(LEN=max_path) :: UC_file` | Not documented. |
| 156 | `INTEGER :: stat_num` | Not documented. |
| 157 | `TYPE(input_mat_stat_t) :: stat(10)` | Not documented. |
| 158 | `TYPE(mises_para_t)       :: mises` | ZG |
| 161 | `LOGICAL :: cfv_initial , shear, tension, bimodular` | Not documented. |
| 162 | `REAL(8) :: bimod_strain_threshold, bimod_compression_modulus` | Not documented. |
| 166 | `integer :: material_idx = 0` | Not documented. |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
