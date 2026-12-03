# `source/libbsam/crk_ini.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `e56e9ee75d579bb96bc5bad62a3e8f3d28615aea8e0b31da169a2c0abf47d5d3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [CRK_INI](#routine-crk_ini-11) | `external` | 11 |
| [CRACK_NORMAL](#routine-crack_normal-1213) | `external` | 1213 |

<a id="routine-crk_ini-11"></a>
## `CRK_INI`

Source: `source/libbsam/crk_ini.f90:11` through line 1202. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CRK_INI(input_id, run_option)
```

**Purpose (curated from implementation):** Read global CRACK controls and insert initial mesh-independent cracks into a previously initialized cluster; active selectors are 101,201,301.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `input_id` | `INTEGER, INTENT(IN) :: input_id` | `IN` | `scalar / see type` | required / not marked OPTIONAL | Input/I/O configuration index. (curated from implementation at the stated source location) |
| `run_option` | `integer :: run_option` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Fresh run versus restart control; nonpositive values take the initial crack insertion path. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `allocmem_m`, `approx_m`, `boundary_m`, `crack_m`, `fe_elem_c3d10`, `fe_elem_c3d4`, `fe_element_library`, `fe_module`, `file_io_m`, `ibn_ini_tools_m`, `input_m`, `process_m`, `strings`, `sys`.

Direct `CALL` targets: `AllocMem1D`, `AllocMem2D`, `CRACK_NORMAL`, `DeallocMem1D`, `fe_reverse_locate`, `Find_Clusters`, `FIND_VALUE`, `FIND_VALUES`, `GETELEVALUE`, `GETELEVALUE_S`, `GETELEVALUE_T`, `getelezt_s`, `GETNODALVALUE`, `GETNODALVALUE_S`, `GETNODALVALUE_T`, `getnodalzt_s`, `INIT`, `INIT_ELE`, `INIT_ELE_s`, `INIT_ELE_T`, `INIT_ELE_TS`, `INIT_S`, `INIT_T`, `INIT_TS`, `INP_BLOCK`, `INSERTCRACK`, `INSERTCRACK_S`, `INSERTCRACK_T`, `parse_delim`, `pause`, `PAUSE`, `PUTELEVALUE_S`, `SETOPTION`, `SETOPTION_T`, `str2num`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-crack_normal-1213"></a>
## `CRACK_NORMAL`

Source: `source/libbsam/crk_ini.f90:1213` through line 1236. Scope: `external`. Kind: subroutine.

```fortran
SUBROUTINE CRACK_NORMAL(norm, Tr, Ar)
```

**Purpose (source comment):** Compute normal to crack surface

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `norm` | `REAL(8) :: norm(3)` | `not declared` | `(3)` | required / not marked OPTIONAL | normal to crack |
| `Tr` | `REAL(8) :: Tr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | fiber orientation angle |
| `Ar` | `REAL(8) :: Ar` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | inclination angle ======================================================================= |

Direct `USE` dependencies: `constants_m`.
