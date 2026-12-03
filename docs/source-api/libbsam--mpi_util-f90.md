# `source/libbsam/mpi_util.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `fc18de50bf18b603e8585e686528df6bcf7b8675e895cefbea206979ee8dd812`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 25 | `interface mpi_broadcast` |
| 207 | `interface mpi_broadcast` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [mpi_util_start](#routine-mpi_util_start-35) | `mpi_util` | 35 |
| [mpi_util_stop](#routine-mpi_util_stop-71) | `mpi_util` | 71 |
| [root_rank_complete](#routine-root_rank_complete-82) | `mpi_util` | 82 |
| [mpi_bcast_int](#routine-mpi_bcast_int-98) | `mpi_util` | 98 |
| [mpi_bcast_real](#routine-mpi_bcast_real-117) | `mpi_util` | 117 |
| [mpi_bcast_double](#routine-mpi_bcast_double-137) | `mpi_util` | 137 |
| [mpi_bcast_char](#routine-mpi_bcast_char-156) | `mpi_util` | 156 |
| [mpi_bcast_bool](#routine-mpi_bcast_bool-170) | `mpi_util` | 170 |
| [mpi_sync](#routine-mpi_sync-187) | `mpi_util` | 187 |
| [mpi_util_start](#routine-mpi_util_start-214) | `mpi_util` | 214 |
| [mpi_util_stop](#routine-mpi_util_stop-218) | `mpi_util` | 218 |
| [root_rank_complete](#routine-root_rank_complete-221) | `mpi_util` | 221 |
| [mpi_bcast_int](#routine-mpi_bcast_int-224) | `mpi_util` | 224 |
| [mpi_bcast_real](#routine-mpi_bcast_real-229) | `mpi_util` | 229 |
| [mpi_bcast_double](#routine-mpi_bcast_double-234) | `mpi_util` | 234 |
| [mpi_bcast_char](#routine-mpi_bcast_char-239) | `mpi_util` | 239 |
| [mpi_bcast_bool](#routine-mpi_bcast_bool-243) | `mpi_util` | 243 |
| [mpi_sync](#routine-mpi_sync-248) | `mpi_util` | 248 |

<a id="routine-mpi_util_start-35"></a>
## `mpi_util_start`

Source: `source/libbsam/mpi_util.f90:35` through line 66. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_util_start (debug)
```

**Purpose (curated from implementation):** In USE_MPI builds initialize MPI with THREAD_FUNNELED and set the current rank; without MPI this is a no-op and rank is the module constant 0.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `debug` | `logical, intent(in), optional :: debug` | `in` | `scalar / see type` | optional; see declaration | Optional logical whose PRESENCE triggers rank diagnostics in MPI builds, regardless of its true/false value. (curated from implementation at the stated source location) |

Direct `CALL` targets: `MPI_Comm_rank`, `MPI_Comm_size`, `mpi_init_thread`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_util_stop-71"></a>
## `mpi_util_stop`

Source: `source/libbsam/mpi_util.f90:71` through line 78. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_util_stop ()
```

**Purpose (curated from implementation):** Finalize MPI in USE_MPI builds; no-op in the serial fallback.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `mpi_finalize`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-root_rank_complete-82"></a>
## `root_rank_complete`

Source: `source/libbsam/mpi_util.f90:82` through line 91. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine root_rank_complete()
```

**Purpose (curated from implementation):** MPI barrier followed by broadcasting a zero completion status from rank 0; collective participation must match other ranks despite the root-only wording of its comment. Serial fallback is a no-op.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `mpi_barrier`, `mpi_bcast`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_bcast_int-98"></a>
## `mpi_bcast_int`

Source: `source/libbsam/mpi_util.f90:98` through line 111. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_int (in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast integer storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `integer, intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

Direct `CALL` targets: `MPI_BCAST`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_bcast_real-117"></a>
## `mpi_bcast_real`

Source: `source/libbsam/mpi_util.f90:117` through line 130. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_real (in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast default-real storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `real, intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

Direct `CALL` targets: `MPI_BCAST`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_bcast_double-137"></a>
## `mpi_bcast_double`

Source: `source/libbsam/mpi_util.f90:137` through line 150. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_double (in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast real(8) storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `real(8), intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

Direct `CALL` targets: `MPI_BCAST`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_bcast_char-156"></a>
## `mpi_bcast_char`

Source: `source/libbsam/mpi_util.f90:156` through line 164. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_char (in_value)
```

**Purpose (curated from implementation):** Broadcast all characters of a fixed-length character value from rank 0; serial fallback leaves it unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `character(*), intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Character source/receive storage; MPI count is len(in_value), so ranks must agree on the buffer contract. (curated from implementation at the stated source location) |

Direct `CALL` targets: `MPI_BCAST`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_bcast_bool-170"></a>
## `mpi_bcast_bool`

Source: `source/libbsam/mpi_util.f90:170` through line 183. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_bool (in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast logical storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `logical, intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

Direct `CALL` targets: `MPI_BCAST`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_sync-187"></a>
## `mpi_sync`

Source: `source/libbsam/mpi_util.f90:187` through line 193. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_sync ()
```

**Purpose (curated from implementation):** Enter an MPI_COMM_WORLD barrier, requiring matching participation across ranks; no-op without MPI.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Direct `CALL` targets: `MPI_BARRIER`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-mpi_util_start-214"></a>
## `mpi_util_start`

Source: `source/libbsam/mpi_util.f90:214` through line 216. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_util_start(debug)
```

**Purpose (curated from implementation):** In USE_MPI builds initialize MPI with THREAD_FUNNELED and set the current rank; without MPI this is a no-op and rank is the module constant 0.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `debug` | `logical, intent(in), optional :: debug` | `in` | `scalar / see type` | optional; see declaration | Optional logical whose PRESENCE triggers rank diagnostics in MPI builds, regardless of its true/false value. (curated from implementation at the stated source location) |

<a id="routine-mpi_util_stop-218"></a>
## `mpi_util_stop`

Source: `source/libbsam/mpi_util.f90:218` through line 219. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_util_stop()
```

**Purpose (curated from implementation):** Finalize MPI in USE_MPI builds; no-op in the serial fallback.

No explicit dummy arguments. Module/host state and file I/O can still be used.

<a id="routine-root_rank_complete-221"></a>
## `root_rank_complete`

Source: `source/libbsam/mpi_util.f90:221` through line 222. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine root_rank_complete()
```

**Purpose (curated from implementation):** MPI barrier followed by broadcasting a zero completion status from rank 0; collective participation must match other ranks despite the root-only wording of its comment. Serial fallback is a no-op.

No explicit dummy arguments. Module/host state and file I/O can still be used.

<a id="routine-mpi_bcast_int-224"></a>
## `mpi_bcast_int`

Source: `source/libbsam/mpi_util.f90:224` through line 227. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_int(in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast integer storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `integer :: in_value` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

<a id="routine-mpi_bcast_real-229"></a>
## `mpi_bcast_real`

Source: `source/libbsam/mpi_util.f90:229` through line 232. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_real(in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast default-real storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `real :: in_value` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

<a id="routine-mpi_bcast_double-234"></a>
## `mpi_bcast_double`

Source: `source/libbsam/mpi_util.f90:234` through line 237. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_double (in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast real(8) storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `real(8), intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

<a id="routine-mpi_bcast_char-239"></a>
## `mpi_bcast_char`

Source: `source/libbsam/mpi_util.f90:239` through line 241. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_char (in_value)
```

**Purpose (curated from implementation):** Broadcast all characters of a fixed-length character value from rank 0; serial fallback leaves it unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `character(*), intent(inout) :: in_value` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Character source/receive storage; MPI count is len(in_value), so ranks must agree on the buffer contract. (curated from implementation at the stated source location) |

<a id="routine-mpi_bcast_bool-243"></a>
## `mpi_bcast_bool`

Source: `source/libbsam/mpi_util.f90:243` through line 246. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_bcast_bool(in_value, n_items)
```

**Purpose (curated from implementation):** Broadcast logical storage from rank 0 over MPI_COMM_WORLD; all ranks call it. Serial fallback leaves storage unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `in_value` | `logical :: in_value` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Root source scalar or first element of contiguous storage; non-root storage receives values. (curated from implementation at the stated source location) |
| `n_items` | `integer, intent(in), optional :: n_items` | `in` | `scalar / see type` | optional; see declaration | Optional number of contiguous elements, default 1. Actual storage must contain that many elements despite scalar dummy declaration. (curated from implementation at the stated source location) |

<a id="routine-mpi_sync-248"></a>
## `mpi_sync`

Source: `source/libbsam/mpi_util.f90:248` through line 249. Scope: `mpi_util`. Kind: subroutine.

```fortran
subroutine mpi_sync()
```

**Purpose (curated from implementation):** Enter an MPI_COMM_WORLD barrier, requiring matching participation across ranks; no-op without MPI.

No explicit dummy arguments. Module/host state and file I/O can still be used.
