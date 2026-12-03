# `source/libbsam/gnu_specific/gnu_ifport.f90`

Language: Fortran. Build classification: **conditional compiler compatibility source**.

SHA-256: `46ef391d492bd210c280d3f6c732a573ae7217fd659caf4c5036d243aed34912`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [SORTQQ](#routine-sortqq-44) | `IFPORT` | 44 |
| [quicksort](#routine-quicksort-89) | `IFPORT` | 89 |

<a id="routine-sortqq-44"></a>
## `SORTQQ`

Source: `source/libbsam/gnu_specific/gnu_ifport.f90:44` through line 79. Scope: `IFPORT`. Kind: subroutine.

```fortran
subroutine SORTQQ (address, n_items, item_size)
```

**Purpose (source comment):** This is a replacement for Intel's SORTQQ routine which sorts an integer array. We keep the same interface so that we don't have to change any of the calls.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `address` | `integer(SIZEOF_SIZE_T) :: address` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Address of the array to be sorted |
| `n_items` | `integer(SIZEOF_SIZE_T) :: n_items` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of items in the array to sort |
| `item_size` | `integer(4), optional :: item_size` | `not declared` | `scalar / see type` | optional; see declaration | Ignored (we assume SRT$INTEGER4) See: https://software.intel.com/en-us/node/693963 for info on Intel's SORTQQ. |

Direct `CALL` targets: `quicksort`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-quicksort-89"></a>
## `quicksort`

Source: `source/libbsam/gnu_specific/gnu_ifport.f90:89` through line 170. Scope: `IFPORT`. Kind: subroutine.

```fortran
subroutine quicksort(arr, n)
```

**Purpose (source comment):** This quicksort routine comes from: "NUMERICAL RECIPES by W.H. Press, B.P. Flannery, S.A. Teukolsky and W.T. Vetterling, Cambridge

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `arr` | `integer :: arr(1:n)` | `not declared` | `(1:n)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `integer(SIZEOF_SIZE_T) :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
