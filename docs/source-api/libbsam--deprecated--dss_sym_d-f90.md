# `source/libbsam/deprecated/dss_sym_D.f90`

Language: Fortran. Build classification: **legacy: excluded by top-level libbsam CMake glob**.

SHA-256: `5825ff924c4a7e92ffe7470ea2c26b491fb1f7d567b3fb6ac98a6be0270475b3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [DSSolver](#routine-dssolver-33) | `external` | 33 |

<a id="routine-dssolver-33"></a>
## `DSSolver`

Source: `source/libbsam/deprecated/dss_sym_D.f90:33` through line 118. Scope: `external`. Kind: subroutine.

```fortran
subroutine DSSolver (ncols,nnonzeros,rowindex,columns,rhs,values,solution)
```

**Purpose (curated from implementation):** Historical Intel MKL DSS symmetric sparse-system driver: create structure, reorder, factor, solve one RHS, report determinant, write DSS.DIS, and delete solver state. It overwrites rowindex(ncols+1)=rowindex(ncols)+1 and is excluded from the current top-level libbsam source glob.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ncols` | `INTEGER :: nCols` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of equations/rows/columns. (curated from implementation at the stated source location) |
| `nnonzeros` | `INTEGER :: nNonZeros` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of stored matrix entries. (curated from implementation at the stated source location) |
| `rowindex` | `INTEGER :: rowIndex( ncols+1 )` | `not declared` | `( ncols+1 )` | required / not marked OPTIONAL | CSR row pointer of ncols+1 entries; final pointer is modified by the routine. (curated from implementation at the stated source location) |
| `columns` | `INTEGER :: columns( nnonzeros )` | `not declared` | `( nnonzeros )` | required / not marked OPTIONAL | Stored column indices. (curated from implementation at the stated source location) |
| `rhs` | `REAL(KIND=DP) :: rhs( ncols )` | `not declared` | `( ncols )` | required / not marked OPTIONAL | Right-hand-side vector of ncols values. (curated from implementation at the stated source location) |
| `values` | `REAL(KIND=DP) :: values( nnonzeros )` | `not declared` | `( nnonzeros )` | required / not marked OPTIONAL | Stored symmetric matrix coefficients. (curated from implementation at the stated source location) |
| `solution` | `REAL(KIND=DP) :: solution( ncols )` | `not declared` | `( ncols )` | required / not marked OPTIONAL | Solution vector written by MKL DSS. (curated from implementation at the stated source location) |

Direct `USE` dependencies: `file_io_m`, `mkl_dss`.

Direct `CALL` targets: `mkl_cvt_to_null_terminated_str`, `timing`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
