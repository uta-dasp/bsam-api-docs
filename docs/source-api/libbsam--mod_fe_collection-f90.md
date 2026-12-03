# `source/libbsam/mod_fe_collection.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `d5d40c6082162c1994e04abd6cbdca49481fa273e76c1cab5c41c0ac807c43d3`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 18 | `type fe_list` |
| 27 | `type fe_box` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `fe_list`

Declaration at line 18: `type fe_list`.

| Line | Member declaration | Source comment |
|---|---|---|
| 19 | `integer                     :: count = 0` | Not documented. |
| 20 | `integer                     :: size = 0` | Not documented. |
| 21 | `integer                     :: sorted = 0` | =  1      sorted, ascending order |
| 24 | `integer,allocatable            :: list(:)` | =&gt; NULL() |

### `fe_box`

Declaration at line 27: `type fe_box`.

| Line | Member declaration | Source comment |
|---|---|---|
| 28 | `integer                                 ::  id = 0` | Not documented. |
| 29 | `integer                                 ::  val = 0` | Not documented. |
| 30 | `integer                                 ::  count = 0` | number of contents in this box |
| 31 | `type(fe_box), pointer                   ::  contents => NULL()` | Not documented. |
| 32 | `type(fe_box), pointer                   ::  next => NULL()` | Not documented. |
| 33 | `type(fe_box), pointer                   ::  parent => NULL()` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [AddToList](#routine-addtolist-46) | `mod_collection` | 46 |
| [SortList](#routine-sortlist-146) | `mod_collection` | 146 |
| [SearchBox](#routine-searchbox-193) | `mod_collection` | 193 |

<a id="routine-addtolist-46"></a>
## `AddToList`

Source: `source/libbsam/mod_fe_collection.f90:46` through line 138. Scope: `mod_collection`. Kind: subroutine.

```fortran
subroutine AddToList(ivalue, olist, nnsize)
```

**Purpose (source comment):** Add a new element to a list

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ivalue` | `integer, intent(in) :: ivalue` | `in` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `olist` | `type(fe_list), intent(inout) :: oList` | `inout` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nnsize` | `integer, optional, intent(in) :: nnsize` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `move_alloc`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-sortlist-146"></a>
## `SortList`

Source: `source/libbsam/mod_fe_collection.f90:146` through line 181. Scope: `mod_collection`. Kind: subroutine.

```fortran
subroutine SortList(oList)
```

**Purpose (source comment):** Sort an (unsorted) list in ascending order

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `oList` | `type(fe_list) :: oList` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | a list "object" |

<a id="routine-searchbox-193"></a>
## `SearchBox`

Source: `source/libbsam/mod_fe_collection.f90:193` through line 251. Scope: `mod_collection`. Kind: subroutine.

```fortran
subroutine SearchBox(boxin,id,item,new,create_if_not_found)
```

**Purpose (source comment):** Search for a box with given id

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boxin` | `type(fe_box) :: boxin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `id` | `integer :: id` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `item` | `type(fe_box), pointer :: item` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `new` | `logical :: new` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `create_if_not_found` | `logical, optional :: create_if_not_found` | `not declared` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |
