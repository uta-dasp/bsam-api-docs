# `source/libbsam/string.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `c84da612437eb818fbf98fe92b4b59ff13f50985e60c10f4973b463aa7184b57`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 18 | `interface char` |
| 21 | `private :: char` |
| 71 | `type string` |
| 81 | `generic :: assignment(=) => construct_from_char, construct_from_int, construct_from_real,           construct_from_double, construct_from_string` |
| 83 | `procedure :: construct_from_char` |
| 84 | `procedure :: construct_from_int` |
| 85 | `procedure :: construct_from_real` |
| 86 | `procedure :: construct_from_double` |
| 87 | `procedure :: construct_from_string` |
| 90 | `generic :: operator(+) => combine_string_and_characters, combine_string_and_int, combine_string_and_real,           combine_string_and_double, combine_strings` |
| 92 | `generic :: operator(//) => combine_string_and_characters, combine_string_and_int, combine_string_and_real,           combine_string_and_double, combine_strings` |
| 94 | `procedure :: combine_string_and_characters` |
| 95 | `procedure :: combine_string_and_int` |
| 96 | `procedure :: combine_string_and_real` |
| 97 | `procedure :: combine_string_and_double` |
| 98 | `procedure :: combine_strings` |
| 100 | `generic :: operator(.eq.) => is_equal_to_string, is_equal_to_char` |
| 101 | `procedure :: is_equal_to_string` |
| 102 | `procedure :: is_equal_to_char` |
| 107 | `generic :: append => append_characters, append_int, append_real, append_double, append_string` |
| 108 | `procedure :: append_characters` |
| 109 | `procedure :: append_int` |
| 110 | `procedure :: append_real` |
| 111 | `procedure :: append_double` |
| 112 | `procedure :: append_string` |
| 115 | `generic :: prepend => prepend_characters, prepend_int, prepend_real, prepend_double, prepend_string` |
| 116 | `procedure :: prepend_characters` |
| 117 | `procedure :: prepend_int` |
| 118 | `procedure :: prepend_real` |
| 119 | `procedure :: prepend_double` |
| 120 | `procedure :: prepend_string` |
| 123 | `generic :: insert => insert_characters, insert_int, insert_real, insert_double, insert_string` |
| 124 | `procedure :: insert_characters` |
| 125 | `procedure :: insert_int` |
| 126 | `procedure :: insert_real` |
| 127 | `procedure :: insert_double` |
| 128 | `procedure :: insert_string` |
| 141 | `procedure :: upper` |
| 142 | `procedure :: lower` |
| 143 | `procedure :: compact` |
| 144 | `procedure :: split` |
| 145 | `procedure :: replace` |
| 146 | `procedure :: clean => clean_string` |
| 147 | `procedure :: clean_string` |
| 150 | `generic :: startswith => startswith_chars, startswith_string` |
| 151 | `procedure :: startswith_chars` |
| 152 | `procedure :: startswith_string` |
| 154 | `generic :: endswith => endswith_chars, endswith_string` |
| 155 | `procedure :: endswith_chars` |
| 156 | `procedure :: endswith_string` |
| 158 | `generic :: matches => matches_chars, matches_string` |
| 159 | `procedure :: matches_chars` |
| 160 | `procedure :: matches_string` |
| 165 | `procedure :: print_string` |
| 168 | `procedure :: write => write_string` |
| 169 | `procedure :: write_string` |
| 176 | `interface string` |
| 179 | `public :: string` |
| 212 | `type string_list` |
| 222 | `generic :: assignment(=) => construct_string_list_from_char, construct_string_list_from_string, construct_string_list_from_int,                                     construct_string_list_from_real, construct_string_list_from_double, construct_from_char_array,                                     construct_from_string_array, construct_from_int_array, construct_from_real_array,                                     construct_from_double_array, construct_from_string_list` |
| 226 | `procedure :: construct_string_list_from_char` |
| 227 | `procedure :: construct_string_list_from_string` |
| 228 | `procedure :: construct_string_list_from_int` |
| 229 | `procedure :: construct_string_list_from_real` |
| 230 | `procedure :: construct_string_list_from_double` |
| 231 | `procedure :: construct_from_char_array` |
| 232 | `procedure :: construct_from_string_array` |
| 233 | `procedure :: construct_from_int_array` |
| 234 | `procedure :: construct_from_real_array` |
| 235 | `procedure :: construct_from_double_array` |
| 236 | `procedure :: construct_from_string_list` |
| 240 | `generic :: operator(+) => add_char_to_string_list, add_string_to_string_list, add_int_to_string_list, add_real_to_string_list,                                   add_double_to_string_list, add_string_list_to_string_list, add_char_array_to_string_list, add_int_array_to_string_list,                                   add_real_array_to_string_list, add_double_array_to_string_list, add_string_array_to_string_list` |
| 243 | `procedure :: add_char_to_string_list` |
| 244 | `procedure :: add_string_to_string_list` |
| 245 | `procedure :: add_int_to_string_list` |
| 246 | `procedure :: add_real_to_string_list` |
| 247 | `procedure :: add_double_to_string_list` |
| 248 | `procedure :: add_string_list_to_string_list` |
| 249 | `procedure :: add_char_array_to_string_list` |
| 250 | `procedure :: add_int_array_to_string_list` |
| 251 | `procedure :: add_real_array_to_string_list` |
| 252 | `procedure :: add_double_array_to_string_list` |
| 253 | `procedure :: add_string_array_to_string_list` |
| 257 | `generic :: append => append_char_to_string_list, append_string_to_string_list, append_int_to_string_list, append_real_to_string_list,                              append_double_to_string_list, append_string_list_to_string_list, append_char_array_to_string_list, append_int_array_to_string_list,                              append_real_array_to_string_list, append_double_array_to_string_list, append_string_array_to_string_list` |
| 260 | `procedure :: append_char_to_string_list` |
| 261 | `procedure :: append_string_to_string_list` |
| 262 | `procedure :: append_int_to_string_list` |
| 263 | `procedure :: append_real_to_string_list` |
| 264 | `procedure :: append_double_to_string_list` |
| 265 | `procedure :: append_string_list_to_string_list` |
| 266 | `procedure :: append_char_array_to_string_list` |
| 267 | `procedure :: append_int_array_to_string_list` |
| 268 | `procedure :: append_real_array_to_string_list` |
| 269 | `procedure :: append_double_array_to_string_list` |
| 270 | `procedure :: append_string_array_to_string_list` |
| 273 | `generic :: insert => insert_char_in_string_list, insert_string_in_string_list, insert_int_in_string_list, insert_real_in_string_list,                              insert_double_in_string_list, insert_string_list_in_string_list, insert_char_array_in_string_list, insert_int_array_in_string_list,                              insert_real_array_in_string_list, insert_double_array_in_string_list, insert_string_array_in_string_list` |
| 276 | `procedure :: insert_char_in_string_list` |
| 277 | `procedure :: insert_string_in_string_list` |
| 278 | `procedure :: insert_int_in_string_list` |
| 279 | `procedure :: insert_real_in_string_list` |
| 280 | `procedure :: insert_double_in_string_list` |
| 281 | `procedure :: insert_string_list_in_string_list` |
| 282 | `procedure :: insert_char_array_in_string_list` |
| 283 | `procedure :: insert_int_array_in_string_list` |
| 284 | `procedure :: insert_real_array_in_string_list` |
| 285 | `procedure :: insert_double_array_in_string_list` |
| 286 | `procedure :: insert_string_array_in_string_list` |
| 288 | `procedure :: join` |
| 289 | `procedure :: clean => clean_string_list` |
| 290 | `procedure :: clean_string_list` |
| 293 | `procedure :: write => write_string_list` |
| 294 | `procedure :: write_string_list` |
| 297 | `procedure :: read_file` |
| 301 | `procedure :: get_int_array` |
| 302 | `procedure :: get_real_array` |
| 303 | `procedure :: get_double_array` |
| 307 | `procedure :: get_2d_int_array` |
| 308 | `procedure :: get_2d_real_array` |
| 309 | `procedure :: get_2d_double_array` |
| 326 | `interface int` |
| 330 | `interface float` |
| 335 | `interface len` |
| 339 | `interface size` |
| 343 | `interface adjustl` |
| 347 | `interface trim` |
| 351 | `interface allocated` |
| 355 | `interface index` |
| 359 | `private :: allocated` |
| 360 | `private :: compact` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `string`

Declaration at line 71: `type string`.

| Line | Member declaration | Source comment |
|---|---|---|
| 73 | `character(:), allocatable :: chars` | Not documented. |

### `string_list`

Declaration at line 212: `type string_list`.

| Line | Member declaration | Source comment |
|---|---|---|
| 214 | `type(string), allocatable :: list(:)` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [convert_int_to_char](#routine-convert_int_to_char-369) | `class_string` | 369 |
| [convert_real_to_char](#routine-convert_real_to_char-378) | `class_string` | 378 |
| [convert_double_to_char](#routine-convert_double_to_char-392) | `class_string` | 392 |
| [string_constructor](#routine-string_constructor-412) | `class_string` | 412 |
| [construct_from_string](#routine-construct_from_string-421) | `class_string` | 421 |
| [construct_from_char](#routine-construct_from_char-427) | `class_string` | 427 |
| [construct_from_int](#routine-construct_from_int-433) | `class_string` | 433 |
| [construct_from_real](#routine-construct_from_real-439) | `class_string` | 439 |
| [construct_from_double](#routine-construct_from_double-445) | `class_string` | 445 |
| [combine_string_and_characters](#routine-combine_string_and_characters-456) | `class_string` | 456 |
| [combine_strings](#routine-combine_strings-467) | `class_string` | 467 |
| [combine_string_and_int](#routine-combine_string_and_int-481) | `class_string` | 481 |
| [combine_string_and_real](#routine-combine_string_and_real-492) | `class_string` | 492 |
| [combine_string_and_double](#routine-combine_string_and_double-503) | `class_string` | 503 |
| [is_equal_to_string](#routine-is_equal_to_string-516) | `class_string` | 516 |
| [is_equal_to_char](#routine-is_equal_to_char-527) | `class_string` | 527 |
| [append_characters](#routine-append_characters-542) | `class_string` | 542 |
| [append_int](#routine-append_int-548) | `class_string` | 548 |
| [append_real](#routine-append_real-554) | `class_string` | 554 |
| [append_double](#routine-append_double-560) | `class_string` | 560 |
| [append_string](#routine-append_string-566) | `class_string` | 566 |
| [prepend_characters](#routine-prepend_characters-575) | `class_string` | 575 |
| [prepend_int](#routine-prepend_int-581) | `class_string` | 581 |
| [prepend_real](#routine-prepend_real-587) | `class_string` | 587 |
| [prepend_double](#routine-prepend_double-593) | `class_string` | 593 |
| [prepend_string](#routine-prepend_string-599) | `class_string` | 599 |
| [insert_characters](#routine-insert_characters-608) | `class_string` | 608 |
| [insert_int](#routine-insert_int-624) | `class_string` | 624 |
| [insert_real](#routine-insert_real-640) | `class_string` | 640 |
| [insert_double](#routine-insert_double-656) | `class_string` | 656 |
| [insert_string](#routine-insert_string-672) | `class_string` | 672 |
| [upper](#routine-upper-690) | `class_string` | 690 |
| [lower](#routine-lower-710) | `class_string` | 710 |
| [split](#routine-split-734) | `class_string` | 734 |
| [compact](#routine-compact-826) | `class_string` | 826 |
| [replace](#routine-replace-849) | `class_string` | 849 |
| [clean_string](#routine-clean_string-879) | `class_string` | 879 |
| [startswith_chars](#routine-startswith_chars-889) | `class_string` | 889 |
| [startswith_string](#routine-startswith_string-902) | `class_string` | 902 |
| [endswith_chars](#routine-endswith_chars-916) | `class_string` | 916 |
| [endswith_string](#routine-endswith_string-929) | `class_string` | 929 |
| [matches_chars](#routine-matches_chars-944) | `class_string` | 944 |
| [matches_string](#routine-matches_string-950) | `class_string` | 950 |
| [print_string](#routine-print_string-961) | `class_string` | 961 |
| [write_string](#routine-write_string-973) | `class_string` | 973 |
| [construct_string_list_from_char](#routine-construct_string_list_from_char-1005) | `class_string` | 1005 |
| [construct_string_list_from_string](#routine-construct_string_list_from_string-1017) | `class_string` | 1017 |
| [construct_string_list_from_int](#routine-construct_string_list_from_int-1029) | `class_string` | 1029 |
| [construct_string_list_from_real](#routine-construct_string_list_from_real-1041) | `class_string` | 1041 |
| [construct_string_list_from_double](#routine-construct_string_list_from_double-1053) | `class_string` | 1053 |
| [construct_from_char_array](#routine-construct_from_char_array-1065) | `class_string` | 1065 |
| [construct_from_string_array](#routine-construct_from_string_array-1084) | `class_string` | 1084 |
| [construct_from_int_array](#routine-construct_from_int_array-1099) | `class_string` | 1099 |
| [construct_from_real_array](#routine-construct_from_real_array-1114) | `class_string` | 1114 |
| [construct_from_double_array](#routine-construct_from_double_array-1129) | `class_string` | 1129 |
| [construct_from_string_list](#routine-construct_from_string_list-1144) | `class_string` | 1144 |
| [add_char_to_string_list](#routine-add_char_to_string_list-1164) | `class_string` | 1164 |
| [add_string_to_string_list](#routine-add_string_to_string_list-1176) | `class_string` | 1176 |
| [add_int_to_string_list](#routine-add_int_to_string_list-1188) | `class_string` | 1188 |
| [add_real_to_string_list](#routine-add_real_to_string_list-1200) | `class_string` | 1200 |
| [add_double_to_string_list](#routine-add_double_to_string_list-1212) | `class_string` | 1212 |
| [add_string_list_to_string_list](#routine-add_string_list_to_string_list-1224) | `class_string` | 1224 |
| [add_char_array_to_string_list](#routine-add_char_array_to_string_list-1238) | `class_string` | 1238 |
| [add_int_array_to_string_list](#routine-add_int_array_to_string_list-1248) | `class_string` | 1248 |
| [add_real_array_to_string_list](#routine-add_real_array_to_string_list-1258) | `class_string` | 1258 |
| [add_double_array_to_string_list](#routine-add_double_array_to_string_list-1268) | `class_string` | 1268 |
| [add_string_array_to_string_list](#routine-add_string_array_to_string_list-1278) | `class_string` | 1278 |
| [append_char_to_string_list](#routine-append_char_to_string_list-1292) | `class_string` | 1292 |
| [append_string_to_string_list](#routine-append_string_to_string_list-1298) | `class_string` | 1298 |
| [append_int_to_string_list](#routine-append_int_to_string_list-1304) | `class_string` | 1304 |
| [append_real_to_string_list](#routine-append_real_to_string_list-1310) | `class_string` | 1310 |
| [append_double_to_string_list](#routine-append_double_to_string_list-1316) | `class_string` | 1316 |
| [append_string_list_to_string_list](#routine-append_string_list_to_string_list-1322) | `class_string` | 1322 |
| [append_char_array_to_string_list](#routine-append_char_array_to_string_list-1328) | `class_string` | 1328 |
| [append_int_array_to_string_list](#routine-append_int_array_to_string_list-1334) | `class_string` | 1334 |
| [append_real_array_to_string_list](#routine-append_real_array_to_string_list-1340) | `class_string` | 1340 |
| [append_double_array_to_string_list](#routine-append_double_array_to_string_list-1346) | `class_string` | 1346 |
| [append_string_array_to_string_list](#routine-append_string_array_to_string_list-1353) | `class_string` | 1353 |
| [insert_char_in_string_list](#routine-insert_char_in_string_list-1363) | `class_string` | 1363 |
| [insert_string_in_string_list](#routine-insert_string_in_string_list-1380) | `class_string` | 1380 |
| [insert_int_in_string_list](#routine-insert_int_in_string_list-1397) | `class_string` | 1397 |
| [insert_real_in_string_list](#routine-insert_real_in_string_list-1414) | `class_string` | 1414 |
| [insert_double_in_string_list](#routine-insert_double_in_string_list-1431) | `class_string` | 1431 |
| [insert_string_list_in_string_list](#routine-insert_string_list_in_string_list-1448) | `class_string` | 1448 |
| [insert_char_array_in_string_list](#routine-insert_char_array_in_string_list-1465) | `class_string` | 1465 |
| [insert_int_array_in_string_list](#routine-insert_int_array_in_string_list-1482) | `class_string` | 1482 |
| [insert_real_array_in_string_list](#routine-insert_real_array_in_string_list-1499) | `class_string` | 1499 |
| [insert_double_array_in_string_list](#routine-insert_double_array_in_string_list-1516) | `class_string` | 1516 |
| [insert_string_array_in_string_list](#routine-insert_string_array_in_string_list-1533) | `class_string` | 1533 |
| [join](#routine-join-1554) | `class_string` | 1554 |
| [clean_string_list](#routine-clean_string_list-1583) | `class_string` | 1583 |
| [write_string_list](#routine-write_string_list-1603) | `class_string` | 1603 |
| [read_file](#routine-read_file-1629) | `class_string` | 1629 |
| [get_int_array](#routine-get_int_array-1697) | `class_string` | 1697 |
| [get_real_array](#routine-get_real_array-1713) | `class_string` | 1713 |
| [get_double_array](#routine-get_double_array-1729) | `class_string` | 1729 |
| [get_2d_int_array](#routine-get_2d_int_array-1745) | `class_string` | 1745 |
| [get_2d_real_array](#routine-get_2d_real_array-1769) | `class_string` | 1769 |
| [get_2d_double_array](#routine-get_2d_double_array-1793) | `class_string` | 1793 |
| [convert_string_to_int](#routine-convert_string_to_int-1823) | `class_string` | 1823 |
| [convert_string_to_float](#routine-convert_string_to_float-1833) | `class_string` | 1833 |
| [len_string](#routine-len_string-1847) | `class_string` | 1847 |
| [len_string_list](#routine-len_string_list-1852) | `class_string` | 1852 |
| [size_string](#routine-size_string-1864) | `class_string` | 1864 |
| [size_string_list](#routine-size_string_list-1869) | `class_string` | 1869 |
| [adjustl_string](#routine-adjustl_string-1881) | `class_string` | 1881 |
| [trim_string](#routine-trim_string-1889) | `class_string` | 1889 |
| [allocated_string](#routine-allocated_string-1897) | `class_string` | 1897 |
| [allocated_string_list](#routine-allocated_string_list-1902) | `class_string` | 1902 |

<a id="routine-convert_int_to_char-369"></a>
## `convert_int_to_char`

Source: `source/libbsam/string.f90:369` through line 375. Scope: `class_string`. Kind: function.

```fortran
function convert_int_to_char(num) result(c)
```

**Purpose (curated from implementation):** Return trimmed, left-adjusted decimal text from list-directed numeric formatting; real zero uses the explicit text 0.0.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `c`. Declaration: `character(:), allocatable :: c`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-convert_real_to_char-378"></a>
## `convert_real_to_char`

Source: `source/libbsam/string.f90:378` through line 389. Scope: `class_string`. Kind: function.

```fortran
function convert_real_to_char(num) result(c)
```

**Purpose (curated from implementation):** Return trimmed, left-adjusted decimal text from list-directed numeric formatting; real zero uses the explicit text 0.0.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `c`. Declaration: `character(:), allocatable :: c`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-convert_double_to_char-392"></a>
## `convert_double_to_char`

Source: `source/libbsam/string.f90:392` through line 403. Scope: `class_string`. Kind: function.

```fortran
function convert_double_to_char(num) result(c)
```

**Purpose (curated from implementation):** Return trimmed, left-adjusted decimal text from list-directed numeric formatting; real zero uses the explicit text 0.0.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `c`. Declaration: `character(:), allocatable :: c`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-string_constructor-412"></a>
## `string_constructor`

Source: `source/libbsam/string.f90:412` through line 415. Scope: `class_string`. Kind: function.

```fortran
function string_constructor() result (this)
```

**Purpose (curated from implementation):** Construct a string with allocated empty character storage; callers invoke this constructor explicitly.

No explicit dummy arguments. Module/host state and file I/O can still be used.

Return: `this`. Declaration: `type(string) :: this`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-construct_from_string-421"></a>
## `construct_from_string`

Source: `source/libbsam/string.f90:421` through line 425. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_string(this,str)
```

**Purpose (curated from implementation):** Assign source content or formatted numeric text to the destination string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-construct_from_char-427"></a>
## `construct_from_char`

Source: `source/libbsam/string.f90:427` through line 431. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_char(this,characters)
```

**Purpose (curated from implementation):** Assign source content or formatted numeric text to the destination string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

<a id="routine-construct_from_int-433"></a>
## `construct_from_int`

Source: `source/libbsam/string.f90:433` through line 437. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_int(this,num)
```

**Purpose (curated from implementation):** Assign source content or formatted numeric text to the destination string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-construct_from_real-439"></a>
## `construct_from_real`

Source: `source/libbsam/string.f90:439` through line 443. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_real(this,num)
```

**Purpose (curated from implementation):** Assign source content or formatted numeric text to the destination string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-construct_from_double-445"></a>
## `construct_from_double`

Source: `source/libbsam/string.f90:445` through line 449. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_double(this,num)
```

**Purpose (curated from implementation):** Assign source content or formatted numeric text to the destination string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-combine_string_and_characters-456"></a>
## `combine_string_and_characters`

Source: `source/libbsam/string.f90:456` through line 465. Scope: `class_string`. Kind: function.

```fortran
function combine_string_and_characters(this,characters) result(combined_string)
```

**Purpose (curated from implementation):** Return a new concatenated string without modifying either operand; numeric operands use the overloaded decimal-text conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

Return: `combined_string`. Declaration: `type(string) :: combined_string`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-combine_strings-467"></a>
## `combine_strings`

Source: `source/libbsam/string.f90:467` through line 479. Scope: `class_string`. Kind: function.

```fortran
function combine_strings(str1,str2) result(combined_string)
```

**Purpose (curated from implementation):** Return a new concatenated string without modifying either operand; numeric operands use the overloaded decimal-text conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str1` | `class(string), intent(in) :: str1` | `in` | `scalar / see type` | required / not marked OPTIONAL | Left input string. (curated from implementation at the stated source location) |
| `str2` | `type(string), intent(in) :: str2` | `in` | `scalar / see type` | required / not marked OPTIONAL | Right input string. (curated from implementation at the stated source location) |

Return: `combined_string`. Declaration: `type(string) :: combined_string`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-combine_string_and_int-481"></a>
## `combine_string_and_int`

Source: `source/libbsam/string.f90:481` through line 490. Scope: `class_string`. Kind: function.

```fortran
function combine_string_and_int(this,num) result(combined_string)
```

**Purpose (curated from implementation):** Return a new concatenated string without modifying either operand; numeric operands use the overloaded decimal-text conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `combined_string`. Declaration: `type(string) :: combined_string`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-combine_string_and_real-492"></a>
## `combine_string_and_real`

Source: `source/libbsam/string.f90:492` through line 501. Scope: `class_string`. Kind: function.

```fortran
function combine_string_and_real(this,num) result(combined_string)
```

**Purpose (curated from implementation):** Return a new concatenated string without modifying either operand; numeric operands use the overloaded decimal-text conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `combined_string`. Declaration: `type(string) :: combined_string`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-combine_string_and_double-503"></a>
## `combine_string_and_double`

Source: `source/libbsam/string.f90:503` through line 512. Scope: `class_string`. Kind: function.

```fortran
function combine_string_and_double(this,num) result(combined_string)
```

**Purpose (curated from implementation):** Return a new concatenated string without modifying either operand; numeric operands use the overloaded decimal-text conversion.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `combined_string`. Declaration: `type(string) :: combined_string`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-is_equal_to_string-516"></a>
## `is_equal_to_string`

Source: `source/libbsam/string.f90:516` through line 525. Scope: `class_string`. Kind: function.

```fortran
function is_equal_to_string(this, str) result(yesno)
```

**Purpose (curated from implementation):** Return logical equality after left adjustment and trailing-space trimming; comparison remains case-sensitive.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-is_equal_to_char-527"></a>
## `is_equal_to_char`

Source: `source/libbsam/string.f90:527` through line 536. Scope: `class_string`. Kind: function.

```fortran
function is_equal_to_char(this, characters) result(yesno)
```

**Purpose (curated from implementation):** Return logical equality after left adjustment and trailing-space trimming; comparison remains case-sensitive.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-append_characters-542"></a>
## `append_characters`

Source: `source/libbsam/string.f90:542` through line 546. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_characters(this, characters)
```

**Purpose (curated from implementation):** Modify the destination string by concatenating input text or formatted numeric value.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

<a id="routine-append_int-548"></a>
## `append_int`

Source: `source/libbsam/string.f90:548` through line 552. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_int(this, num)
```

**Purpose (curated from implementation):** Modify the destination string by concatenating input text or formatted numeric value.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-append_real-554"></a>
## `append_real`

Source: `source/libbsam/string.f90:554` through line 558. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_real(this, num)
```

**Purpose (curated from implementation):** Modify the destination string by concatenating input text or formatted numeric value.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-append_double-560"></a>
## `append_double`

Source: `source/libbsam/string.f90:560` through line 564. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_double(this, num)
```

**Purpose (curated from implementation):** Modify the destination string by concatenating input text or formatted numeric value.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-append_string-566"></a>
## `append_string`

Source: `source/libbsam/string.f90:566` through line 570. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_string(this, str)
```

**Purpose (curated from implementation):** Modify the destination string by concatenating input text or formatted numeric value.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-prepend_characters-575"></a>
## `prepend_characters`

Source: `source/libbsam/string.f90:575` through line 579. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine prepend_characters(this, characters)
```

**Purpose (curated from implementation):** Modify the destination string by placing input text or formatted numeric value before existing content.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

<a id="routine-prepend_int-581"></a>
## `prepend_int`

Source: `source/libbsam/string.f90:581` through line 585. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine prepend_int(this, num)
```

**Purpose (curated from implementation):** Modify the destination string by placing input text or formatted numeric value before existing content.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-prepend_real-587"></a>
## `prepend_real`

Source: `source/libbsam/string.f90:587` through line 591. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine prepend_real(this, num)
```

**Purpose (curated from implementation):** Modify the destination string by placing input text or formatted numeric value before existing content.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-prepend_double-593"></a>
## `prepend_double`

Source: `source/libbsam/string.f90:593` through line 597. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine prepend_double(this, num)
```

**Purpose (curated from implementation):** Modify the destination string by placing input text or formatted numeric value before existing content.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-prepend_string-599"></a>
## `prepend_string`

Source: `source/libbsam/string.f90:599` through line 603. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine prepend_string(this, str)
```

**Purpose (curated from implementation):** Modify the destination string by placing input text or formatted numeric value before existing content.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-insert_characters-608"></a>
## `insert_characters`

Source: `source/libbsam/string.f90:608` through line 622. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_characters(this, characters, pos)
```

**Purpose (curated from implementation):** Modify the destination string by inserting text before the selected existing character. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_int-624"></a>
## `insert_int`

Source: `source/libbsam/string.f90:624` through line 638. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_int(this, num, pos)
```

**Purpose (curated from implementation):** Modify the destination string by inserting text before the selected existing character. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_real-640"></a>
## `insert_real`

Source: `source/libbsam/string.f90:640` through line 654. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_real(this, num, pos)
```

**Purpose (curated from implementation):** Modify the destination string by inserting text before the selected existing character. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_double-656"></a>
## `insert_double`

Source: `source/libbsam/string.f90:656` through line 670. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_double(this, num, pos)
```

**Purpose (curated from implementation):** Modify the destination string by inserting text before the selected existing character. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_string-672"></a>
## `insert_string`

Source: `source/libbsam/string.f90:672` through line 686. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_string(this, str, pos)
```

**Purpose (curated from implementation):** Modify the destination string by inserting text before the selected existing character. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-upper-690"></a>
## `upper`

Source: `source/libbsam/string.f90:690` through line 706. Scope: `class_string`. Kind: function.

```fortran
function upper(this) result(str)
```

**Purpose (curated from implementation):** Return a copy with ASCII lowercase letters converted to uppercase; other characters are unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-lower-710"></a>
## `lower`

Source: `source/libbsam/string.f90:710` through line 727. Scope: `class_string`. Kind: function.

```fortran
function lower(this) result(str)
```

**Purpose (curated from implementation):** Return a copy with ASCII uppercase letters converted to lowercase; other characters are unchanged.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-split-734"></a>
## `split`

Source: `source/libbsam/string.f90:734` through line 821. Scope: `class_string`. Kind: function.

```fortran
function split(this, delimiters) result(str_list)
```

**Purpose (curated from implementation):** Return an allocated array of substrings split on any selected delimiter character, collapsing repeated delimiters and excluding edge separators; blank input returns one empty string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `delimiters` | `character(*), optional :: delimiters` | `not declared` | `scalar / see type` | optional; see declaration | Optional set of delimiter characters, default space and horizontal tab. (curated from implementation at the stated source location) |

Return: `str_list`. Declaration: `type(string), allocatable :: str_list(:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-compact-826"></a>
## `compact`

Source: `source/libbsam/string.f90:826` through line 841. Scope: `class_string`. Kind: function.

```fortran
function compact(this) result(str)
```

**Purpose (curated from implementation):** Return text with runs of space, tab, LF and CR collapsed to single spaces by split-and-join.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-replace-849"></a>
## `replace`

Source: `source/libbsam/string.f90:849` through line 872. Scope: `class_string`. Kind: function.

```fortran
function replace(this, old, new) result(str)
```

**Purpose (curated from implementation):** Return a copy with each left-to-right original substring occurrence replaced, without recursively reprocessing newly inserted text.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `old` | `character(*), intent(in) :: old` | `in` | `scalar / see type` | required / not marked OPTIONAL | Nonempty substring to replace; an empty search pattern is not supported safely. (curated from implementation at the stated source location) |
| `new` | `character(*), intent(in) :: new` | `in` | `scalar / see type` | required / not marked OPTIONAL | Replacement characters. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-clean_string-879"></a>
## `clean_string`

Source: `source/libbsam/string.f90:879` through line 885. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine clean_string(this)
```

**Purpose (curated from implementation):** Modify text by lowercasing ASCII letters, replacing commas by spaces and compacting whitespace.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

<a id="routine-startswith_chars-889"></a>
## `startswith_chars`

Source: `source/libbsam/string.f90:889` through line 899. Scope: `class_string`. Kind: function.

```fortran
function startswith_chars(this, substring) result(yesno)
```

**Purpose (curated from implementation):** Return whether first case-sensitive substring occurrence is at position 1.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `substring` | `character(*), intent(in) :: substring` | `in` | `scalar / see type` | required / not marked OPTIONAL | Literal case-sensitive substring to match. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-startswith_string-902"></a>
## `startswith_string`

Source: `source/libbsam/string.f90:902` through line 912. Scope: `class_string`. Kind: function.

```fortran
function startswith_string(this, substring) result(yesno)
```

**Purpose (curated from implementation):** Return whether first case-sensitive substring occurrence is at position 1.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `substring` | `type(string), intent(in) :: substring` | `in` | `scalar / see type` | required / not marked OPTIONAL | Literal case-sensitive substring to match. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-endswith_chars-916"></a>
## `endswith_chars`

Source: `source/libbsam/string.f90:916` through line 926. Scope: `class_string`. Kind: function.

```fortran
function endswith_chars(this, substring) result(yesno)
```

**Purpose (curated from implementation):** Compare the FIRST substring occurrence index with the expected suffix position; repeated occurrences can therefore make this differ from a general suffix test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `substring` | `character(*), intent(in) :: substring` | `in` | `scalar / see type` | required / not marked OPTIONAL | Literal case-sensitive substring to match. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-endswith_string-929"></a>
## `endswith_string`

Source: `source/libbsam/string.f90:929` through line 939. Scope: `class_string`. Kind: function.

```fortran
function endswith_string(this, substring) result(yesno)
```

**Purpose (curated from implementation):** Compare the FIRST substring occurrence index with the expected suffix position; repeated occurrences can therefore make this differ from a general suffix test.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `substring` | `type(string), intent(in) :: substring` | `in` | `scalar / see type` | required / not marked OPTIONAL | Literal case-sensitive substring to match. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-matches_chars-944"></a>
## `matches_chars`

Source: `source/libbsam/string.f90:944` through line 949. Scope: `class_string`. Kind: function.

```fortran
function matches_chars(this, substring) result(idx)
```

**Purpose (curated from implementation):** Return the one-based index of first case-sensitive substring occurrence, or 0 when absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `substring` | `character(*), intent(in) :: substring` | `in` | `scalar / see type` | required / not marked OPTIONAL | Literal case-sensitive substring to match. (curated from implementation at the stated source location) |

Return: `idx`. Declaration: `integer :: idx`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-matches_string-950"></a>
## `matches_string`

Source: `source/libbsam/string.f90:950` through line 955. Scope: `class_string`. Kind: function.

```fortran
function matches_string(this, substring) result(idx)
```

**Purpose (curated from implementation):** Return the one-based index of first case-sensitive substring occurrence, or 0 when absent.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `substring` | `type(string) :: substring` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Literal case-sensitive substring to match. (curated from implementation at the stated source location) |

Return: `idx`. Declaration: `integer :: idx`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-print_string-961"></a>
## `print_string`

Source: `source/libbsam/string.f90:961` through line 971. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine print_string(this, unit, iotype, v_list, iostat, iomsg)
```

**Purpose (curated from implementation):** Defined formatted-I/O callback writing allocated characters with A format and returning I/O status/message; unallocated strings perform no write.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `unit` | `integer, intent(in) :: unit` | `in` | `scalar / see type` | required / not marked OPTIONAL | Fortran output unit for defined formatted I/O. (curated from implementation at the stated source location) |
| `iotype` | `character(*), intent(in) :: iotype` | `in` | `scalar / see type` | required / not marked OPTIONAL | Defined-I/O type argument retained by interface; body does not inspect it. (curated from implementation at the stated source location) |
| `v_list` | `integer, intent(in) :: v_list(:)` | `in` | `(:)` | required / not marked OPTIONAL | Defined-I/O edit descriptor argument list; body does not inspect it. (curated from implementation at the stated source location) |
| `iostat` | `integer, intent(out) :: iostat` | `out` | `scalar / see type` | required / not marked OPTIONAL | Returned I/O status when a write is performed. (curated from implementation at the stated source location) |
| `iomsg` | `character(*), intent(inout) :: iomsg` | `inout` | `scalar / see type` | required / not marked OPTIONAL | I/O error message filled by the underlying write. (curated from implementation at the stated source location) |

<a id="routine-write_string-973"></a>
## `write_string`

Source: `source/libbsam/string.f90:973` through line 985. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine write_string(this, iunit)
```

**Purpose (curated from implementation):** Write allocated string content list-directed to the optional output unit, default standard output 6.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |
| `iunit` | `integer, optional :: iunit` | `not declared` | `scalar / see type` | optional; see declaration | Optional output Fortran unit, default 6. (curated from implementation at the stated source location) |

<a id="routine-construct_string_list_from_char-1005"></a>
## `construct_string_list_from_char`

Source: `source/libbsam/string.f90:1005` through line 1015. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_string_list_from_char(this,characters)
```

**Purpose (curated from implementation):** Replace destination with a one-item string list containing the supplied scalar, formatting a numeric scalar as text.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

<a id="routine-construct_string_list_from_string-1017"></a>
## `construct_string_list_from_string`

Source: `source/libbsam/string.f90:1017` through line 1027. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_string_list_from_string(this,str)
```

**Purpose (curated from implementation):** Replace destination with a one-item string list containing the supplied scalar, formatting a numeric scalar as text.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-construct_string_list_from_int-1029"></a>
## `construct_string_list_from_int`

Source: `source/libbsam/string.f90:1029` through line 1039. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_string_list_from_int(this,num)
```

**Purpose (curated from implementation):** Replace destination with a one-item string list containing the supplied scalar, formatting a numeric scalar as text.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-construct_string_list_from_real-1041"></a>
## `construct_string_list_from_real`

Source: `source/libbsam/string.f90:1041` through line 1051. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_string_list_from_real(this,num)
```

**Purpose (curated from implementation):** Replace destination with a one-item string list containing the supplied scalar, formatting a numeric scalar as text.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-construct_string_list_from_double-1053"></a>
## `construct_string_list_from_double`

Source: `source/libbsam/string.f90:1053` through line 1063. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_string_list_from_double(this,num)
```

**Purpose (curated from implementation):** Replace destination with a one-item string list containing the supplied scalar, formatting a numeric scalar as text.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-construct_from_char_array-1065"></a>
## `construct_from_char_array`

Source: `source/libbsam/string.f90:1065` through line 1082. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_char_array(this,array)
```

**Purpose (curated from implementation):** Replace destination string list with ordered text conversions/copies of input array elements; character-array items are trimmed.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `array` | `character(*), intent(in) :: array(:)` | `in` | `(:)` | required / not marked OPTIONAL | Input character/string array copied into one list item per element. (curated from implementation at the stated source location) |

<a id="routine-construct_from_string_array-1084"></a>
## `construct_from_string_array`

Source: `source/libbsam/string.f90:1084` through line 1097. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_string_array(this,array)
```

**Purpose (curated from implementation):** Replace destination string list with ordered text conversions/copies of input array elements; character-array items are trimmed.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `array` | `type(string), intent(in) :: array(:)` | `in` | `(:)` | required / not marked OPTIONAL | Input character/string array copied into one list item per element. (curated from implementation at the stated source location) |

<a id="routine-construct_from_int_array-1099"></a>
## `construct_from_int_array`

Source: `source/libbsam/string.f90:1099` through line 1112. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_int_array(this,numbers)
```

**Purpose (curated from implementation):** Replace destination string list with ordered text conversions/copies of input array elements; character-array items are trimmed.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `numbers` | `integer, intent(in) :: numbers(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array, one formatted list item per value. (curated from implementation at the stated source location) |

<a id="routine-construct_from_real_array-1114"></a>
## `construct_from_real_array`

Source: `source/libbsam/string.f90:1114` through line 1127. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_real_array(this,numbers)
```

**Purpose (curated from implementation):** Replace destination string list with ordered text conversions/copies of input array elements; character-array items are trimmed.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `numbers` | `real, intent(in) :: numbers(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array, one formatted list item per value. (curated from implementation at the stated source location) |

<a id="routine-construct_from_double_array-1129"></a>
## `construct_from_double_array`

Source: `source/libbsam/string.f90:1129` through line 1142. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_double_array(this,numbers)
```

**Purpose (curated from implementation):** Replace destination string list with ordered text conversions/copies of input array elements; character-array items are trimmed.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `numbers` | `real(8), intent(in) :: numbers(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array, one formatted list item per value. (curated from implementation at the stated source location) |

<a id="routine-construct_from_string_list-1144"></a>
## `construct_from_string_list`

Source: `source/libbsam/string.f90:1144` through line 1156. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine construct_from_string_list(this, other)
```

**Purpose (curated from implementation):** Replace destination with a copy of source list; an unallocated source leaves destination unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `other` | `type(string_list), intent(in) :: other` | `in` | `scalar / see type` | required / not marked OPTIONAL | Source string list to copy. (curated from implementation at the stated source location) |

<a id="routine-add_char_to_string_list-1164"></a>
## `add_char_to_string_list`

Source: `source/libbsam/string.f90:1164` through line 1174. Scope: `class_string`. Kind: function.

```fortran
function add_char_to_string_list(this,characters) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_string_to_string_list-1176"></a>
## `add_string_to_string_list`

Source: `source/libbsam/string.f90:1176` through line 1186. Scope: `class_string`. Kind: function.

```fortran
function add_string_to_string_list(this,str) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_int_to_string_list-1188"></a>
## `add_int_to_string_list`

Source: `source/libbsam/string.f90:1188` through line 1198. Scope: `class_string`. Kind: function.

```fortran
function add_int_to_string_list(this,num) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_real_to_string_list-1200"></a>
## `add_real_to_string_list`

Source: `source/libbsam/string.f90:1200` through line 1210. Scope: `class_string`. Kind: function.

```fortran
function add_real_to_string_list(this,num) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_double_to_string_list-1212"></a>
## `add_double_to_string_list`

Source: `source/libbsam/string.f90:1212` through line 1222. Scope: `class_string`. Kind: function.

```fortran
function add_double_to_string_list(this,num) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_string_list_to_string_list-1224"></a>
## `add_string_list_to_string_list`

Source: `source/libbsam/string.f90:1224` through line 1236. Scope: `class_string`. Kind: function.

```fortran
function add_string_list_to_string_list(this,strlist) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `strlist` | `type(string_list), intent(in) :: strlist` | `in` | `scalar / see type` | required / not marked OPTIONAL | String list whose ordered items are appended. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_char_array_to_string_list-1238"></a>
## `add_char_array_to_string_list`

Source: `source/libbsam/string.f90:1238` through line 1246. Scope: `class_string`. Kind: function.

```fortran
function add_char_array_to_string_list(this, characters) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters(:)` | `in` | `(:)` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_int_array_to_string_list-1248"></a>
## `add_int_array_to_string_list`

Source: `source/libbsam/string.f90:1248` through line 1256. Scope: `class_string`. Kind: function.

```fortran
function add_int_array_to_string_list(this, numbers) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `numbers` | `integer, intent(in) :: numbers(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array, one formatted list item per value. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_real_array_to_string_list-1258"></a>
## `add_real_array_to_string_list`

Source: `source/libbsam/string.f90:1258` through line 1266. Scope: `class_string`. Kind: function.

```fortran
function add_real_array_to_string_list(this, numbers) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `numbers` | `real, intent(in) :: numbers(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array, one formatted list item per value. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_double_array_to_string_list-1268"></a>
## `add_double_array_to_string_list`

Source: `source/libbsam/string.f90:1268` through line 1276. Scope: `class_string`. Kind: function.

```fortran
function add_double_array_to_string_list(this, numbers) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `numbers` | `real(8), intent(in) :: numbers(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array, one formatted list item per value. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-add_string_array_to_string_list-1278"></a>
## `add_string_array_to_string_list`

Source: `source/libbsam/string.f90:1278` through line 1286. Scope: `class_string`. Kind: function.

```fortran
function add_string_array_to_string_list(this, str) result(new_string_list)
```

**Purpose (curated from implementation):** Return a new list containing the original items followed by converted/copied input items; the original list is not modified.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str(:)` | `in` | `(:)` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

Return: `new_string_list`. Declaration: `type(string_list) :: new_string_list`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-append_char_to_string_list-1292"></a>
## `append_char_to_string_list`

Source: `source/libbsam/string.f90:1292` through line 1296. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_char_to_string_list(this, characters)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

<a id="routine-append_string_to_string_list-1298"></a>
## `append_string_to_string_list`

Source: `source/libbsam/string.f90:1298` through line 1302. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_string_to_string_list(this, str)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-append_int_to_string_list-1304"></a>
## `append_int_to_string_list`

Source: `source/libbsam/string.f90:1304` through line 1308. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_int_to_string_list(this, num)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-append_real_to_string_list-1310"></a>
## `append_real_to_string_list`

Source: `source/libbsam/string.f90:1310` through line 1314. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_real_to_string_list(this, num)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-append_double_to_string_list-1316"></a>
## `append_double_to_string_list`

Source: `source/libbsam/string.f90:1316` through line 1320. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_double_to_string_list(this, num)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |

<a id="routine-append_string_list_to_string_list-1322"></a>
## `append_string_list_to_string_list`

Source: `source/libbsam/string.f90:1322` through line 1326. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_string_list_to_string_list(this, str)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string_list), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-append_char_array_to_string_list-1328"></a>
## `append_char_array_to_string_list`

Source: `source/libbsam/string.f90:1328` through line 1332. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_char_array_to_string_list(this, characters)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters(:)` | `in` | `(:)` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |

<a id="routine-append_int_array_to_string_list-1334"></a>
## `append_int_array_to_string_list`

Source: `source/libbsam/string.f90:1334` through line 1338. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_int_array_to_string_list(this, nums)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `nums` | `integer, intent(in) :: nums(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array to insert/append as list items. (curated from implementation at the stated source location) |

<a id="routine-append_real_array_to_string_list-1340"></a>
## `append_real_array_to_string_list`

Source: `source/libbsam/string.f90:1340` through line 1344. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_real_array_to_string_list(this, nums)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `nums` | `real, intent(in) :: nums(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array to insert/append as list items. (curated from implementation at the stated source location) |

<a id="routine-append_double_array_to_string_list-1346"></a>
## `append_double_array_to_string_list`

Source: `source/libbsam/string.f90:1346` through line 1351. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_double_array_to_string_list(this, nums)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `nums` | `real(8), intent(in) :: nums(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array to insert/append as list items. (curated from implementation at the stated source location) |

<a id="routine-append_string_array_to_string_list-1353"></a>
## `append_string_array_to_string_list`

Source: `source/libbsam/string.f90:1353` through line 1357. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine append_string_array_to_string_list(this, str)
```

**Purpose (curated from implementation):** Modify the destination string list by appending converted/copied items in order.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str(:)` | `in` | `(:)` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

<a id="routine-insert_char_in_string_list-1363"></a>
## `insert_char_in_string_list`

Source: `source/libbsam/string.f90:1363` through line 1378. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_char_in_string_list(this, characters, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters` | `in` | `scalar / see type` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_string_in_string_list-1380"></a>
## `insert_string_in_string_list`

Source: `source/libbsam/string.f90:1380` through line 1395. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_string_in_string_list(this, str, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_int_in_string_list-1397"></a>
## `insert_int_in_string_list`

Source: `source/libbsam/string.f90:1397` through line 1412. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_int_in_string_list(this, num, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `integer, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_real_in_string_list-1414"></a>
## `insert_real_in_string_list`

Source: `source/libbsam/string.f90:1414` through line 1429. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_real_in_string_list(this, num, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real, intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_double_in_string_list-1431"></a>
## `insert_double_in_string_list`

Source: `source/libbsam/string.f90:1431` through line 1446. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_double_in_string_list(this, num, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `num` | `real(8), intent(in) :: num` | `in` | `scalar / see type` | required / not marked OPTIONAL | Numeric input converted through list-directed decimal string formatting. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_string_list_in_string_list-1448"></a>
## `insert_string_list_in_string_list`

Source: `source/libbsam/string.f90:1448` through line 1463. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_string_list_in_string_list(this, str_list, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str_list` | `type(string_list), intent(in) :: str_list` | `in` | `scalar / see type` | required / not marked OPTIONAL | String list to insert, retaining order. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_char_array_in_string_list-1465"></a>
## `insert_char_array_in_string_list`

Source: `source/libbsam/string.f90:1465` through line 1480. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_char_array_in_string_list(this, characters, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `characters` | `character(*), intent(in) :: characters(:)` | `in` | `(:)` | required / not marked OPTIONAL | Character input; array variants use one list item per array element. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_int_array_in_string_list-1482"></a>
## `insert_int_array_in_string_list`

Source: `source/libbsam/string.f90:1482` through line 1497. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_int_array_in_string_list(this, nums, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `nums` | `integer, intent(in) :: nums(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array to insert/append as list items. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_real_array_in_string_list-1499"></a>
## `insert_real_array_in_string_list`

Source: `source/libbsam/string.f90:1499` through line 1514. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_real_array_in_string_list(this, nums, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `nums` | `real, intent(in) :: nums(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array to insert/append as list items. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_double_array_in_string_list-1516"></a>
## `insert_double_array_in_string_list`

Source: `source/libbsam/string.f90:1516` through line 1531. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_double_array_in_string_list(this, nums, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `nums` | `real(8), intent(in) :: nums(:)` | `in` | `(:)` | required / not marked OPTIONAL | Numeric input array to insert/append as list items. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-insert_string_array_in_string_list-1533"></a>
## `insert_string_array_in_string_list`

Source: `source/libbsam/string.f90:1533` through line 1548. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine insert_string_array_in_string_list(this, str, pos)
```

**Purpose (curated from implementation):** Modify the destination list by inserting converted/copied items before the selected existing item. Invalid positions warn and leave content unchanged; position length+1 is not accepted.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `str` | `type(string), intent(in) :: str(:)` | `in` | `(:)` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |
| `pos` | `integer, intent(in) :: pos` | `in` | `scalar / see type` | required / not marked OPTIONAL | One-based insertion position; only 1 through existing length/size are accepted, so append is a separate operation. (curated from implementation at the stated source location) |

<a id="routine-join-1554"></a>
## `join`

Source: `source/libbsam/string.f90:1554` through line 1577. Scope: `class_string`. Kind: function.

```fortran
function join(this, delimiter) result(str)
```

**Purpose (curated from implementation):** Return list items concatenated with a single chosen separator; body accesses the last item and therefore requires a nonempty list.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `delimiter` | `character, optional :: delimiter` | `not declared` | `scalar / see type` | optional; see declaration | Optional single-character join separator, default space. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-clean_string_list-1583"></a>
## `clean_string_list`

Source: `source/libbsam/string.f90:1583` through line 1599. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine clean_string_list(this)
```

**Purpose (curated from implementation):** Clean every list item by lowercasing, replacing commas and compacting, then replace the list with nonempty cleaned items only.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Direct `CALL` targets: `tmp%clean`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-write_string_list-1603"></a>
## `write_string_list`

Source: `source/libbsam/string.f90:1603` through line 1617. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine write_string_list(this, iunit)
```

**Purpose (curated from implementation):** Write each allocated list item with a one-based numeric item label to optional unit, default 6.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `iunit` | `integer, optional :: iunit` | `not declared` | `scalar / see type` | optional; see declaration | Optional output Fortran unit, default 6. (curated from implementation at the stated source location) |

<a id="routine-read_file-1629"></a>
## `read_file`

Source: `source/libbsam/string.f90:1629` through line 1691. Scope: `class_string`. Kind: subroutine.

```fortran
subroutine read_file(this, file_name, file_unit, file_status)
```

**Purpose (curated from implementation):** Replace list from nonblank file records using a 1024-character buffer and two rewind/read passes. The loop tests buffer content after each read without first guarding EOF status; callers should verify record count at EOF.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(inout) :: this` | `inout` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |
| `file_name` | `character(*), optional :: file_name` | `not declared` | `scalar / see type` | optional; see declaration | Optional file path; routine opens/closes it if no file_unit is supplied. (curated from implementation at the stated source location) |
| `file_unit` | `integer, optional :: file_unit` | `not declared` | `scalar / see type` | optional; see declaration | Optional already-open Fortran unit; takes precedence over file_name and is rewound. (curated from implementation at the stated source location) |
| `file_status` | `character(*), optional :: file_status` | `not declared` | `scalar / see type` | optional; see declaration | Optional OPEN status, default old. (curated from implementation at the stated source location) |

<a id="routine-get_int_array-1697"></a>
## `get_int_array`

Source: `source/libbsam/string.f90:1697` through line 1710. Scope: `class_string`. Kind: function.

```fortran
function get_int_array(this) result(nums)
```

**Purpose (curated from implementation):** Return an allocated numeric vector by list-directed reading the first numeric value in each string item; warn and leave result unallocated if source list is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `nums`. Declaration: `integer, allocatable :: nums(:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_real_array-1713"></a>
## `get_real_array`

Source: `source/libbsam/string.f90:1713` through line 1726. Scope: `class_string`. Kind: function.

```fortran
function get_real_array(this) result(nums)
```

**Purpose (curated from implementation):** Return an allocated numeric vector by list-directed reading the first numeric value in each string item; warn and leave result unallocated if source list is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `nums`. Declaration: `real, allocatable :: nums(:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_double_array-1729"></a>
## `get_double_array`

Source: `source/libbsam/string.f90:1729` through line 1742. Scope: `class_string`. Kind: function.

```fortran
function get_double_array(this) result(nums)
```

**Purpose (curated from implementation):** Return an allocated numeric vector by list-directed reading the first numeric value in each string item; warn and leave result unallocated if source list is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `nums`. Declaration: `real(8), allocatable :: nums(:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_2d_int_array-1745"></a>
## `get_2d_int_array`

Source: `source/libbsam/string.f90:1745` through line 1766. Scope: `class_string`. Kind: function.

```fortran
function get_2d_int_array(this) result(nums)
```

**Purpose (curated from implementation):** Convert whitespace-split list rows into a numeric matrix sized from the first row; callers must supply rectangular rows because direct row assignment does not implement the comment-promised padding.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `nums`. Declaration: `integer, allocatable :: nums(:,:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_2d_real_array-1769"></a>
## `get_2d_real_array`

Source: `source/libbsam/string.f90:1769` through line 1790. Scope: `class_string`. Kind: function.

```fortran
function get_2d_real_array(this) result(nums)
```

**Purpose (curated from implementation):** Convert whitespace-split list rows into a numeric matrix sized from the first row; callers must supply rectangular rows because direct row assignment does not implement the comment-promised padding.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `nums`. Declaration: `real, allocatable :: nums(:,:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-get_2d_double_array-1793"></a>
## `get_2d_double_array`

Source: `source/libbsam/string.f90:1793` through line 1814. Scope: `class_string`. Kind: function.

```fortran
function get_2d_double_array(this) result(nums)
```

**Purpose (curated from implementation):** Convert whitespace-split list rows into a numeric matrix sized from the first row; callers must supply rectangular rows because direct row assignment does not implement the comment-promised padding.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `nums`. Declaration: `real(8), allocatable :: nums(:,:)`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-convert_string_to_int-1823"></a>
## `convert_string_to_int`

Source: `source/libbsam/string.f90:1823` through line 1831. Scope: `class_string`. Kind: function.

```fortran
function convert_string_to_int(str) result(ival)
```

**Purpose (curated from implementation):** Read the first list-directed integer from allocated string content; warn without assigning a fallback when storage is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

Return: `ival`. Declaration: `integer :: ival`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-convert_string_to_float-1833"></a>
## `convert_string_to_float`

Source: `source/libbsam/string.f90:1833` through line 1841. Scope: `class_string`. Kind: function.

```fortran
function convert_string_to_float(str) result(float)
```

**Purpose (curated from implementation):** Read the first list-directed real(8) from allocated string content; warn without assigning a fallback when storage is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `type(string), intent(in) :: str` | `in` | `scalar / see type` | required / not marked OPTIONAL | String input; array variants use one list item per string. (curated from implementation at the stated source location) |

Return: `float`. Declaration: `real(8) :: float`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-len_string-1847"></a>
## `len_string`

Source: `source/libbsam/string.f90:1847` through line 1851. Scope: `class_string`. Kind: function.

```fortran
function len_string(this) result(length)
```

**Purpose (curated from implementation):** Return the length of the allocated character component; the body does not separately guard an unallocated string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `length`. Declaration: `integer :: length`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-len_string_list-1852"></a>
## `len_string_list`

Source: `source/libbsam/string.f90:1852` through line 1860. Scope: `class_string`. Kind: function.

```fortran
function len_string_list(this) result(length)
```

**Purpose (curated from implementation):** Return number of allocated list items, or 0 if the list is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `length`. Declaration: `integer :: length`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-size_string-1864"></a>
## `size_string`

Source: `source/libbsam/string.f90:1864` through line 1868. Scope: `class_string`. Kind: function.

```fortran
function size_string(this) result(str_size)
```

**Purpose (curated from implementation):** Return the length of the allocated character component; the body does not separately guard an unallocated string.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `str_size`. Declaration: `integer :: str_size`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-size_string_list-1869"></a>
## `size_string_list`

Source: `source/libbsam/string.f90:1869` through line 1877. Scope: `class_string`. Kind: function.

```fortran
function size_string_list(this) result(str_size)
```

**Purpose (curated from implementation):** Return number of allocated list items, or 0 if the list is unallocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `str_size`. Declaration: `integer :: str_size`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-adjustl_string-1881"></a>
## `adjustl_string`

Source: `source/libbsam/string.f90:1881` through line 1885. Scope: `class_string`. Kind: function.

```fortran
function adjustl_string(this) result(str)
```

**Purpose (curated from implementation):** Return a copy with leading blanks shifted left using intrinsic ADJUSTL.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-trim_string-1889"></a>
## `trim_string`

Source: `source/libbsam/string.f90:1889` through line 1893. Scope: `class_string`. Kind: function.

```fortran
function trim_string(this) result(str)
```

**Purpose (curated from implementation):** Return a copy with trailing blanks removed using intrinsic TRIM.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `str`. Declaration: `type(string) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-allocated_string-1897"></a>
## `allocated_string`

Source: `source/libbsam/string.f90:1897` through line 1901. Scope: `class_string`. Kind: function.

```fortran
function allocated_string(this) result(yesno)
```

**Purpose (curated from implementation):** Return whether the string character component or string-list array is allocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String object storing allocatable character data. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-allocated_string_list-1902"></a>
## `allocated_string_list`

Source: `source/libbsam/string.f90:1902` through line 1906. Scope: `class_string`. Kind: function.

```fortran
function allocated_string_list(this) result(yesno)
```

**Purpose (curated from implementation):** Return whether the string character component or string-list array is allocated.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `this` | `class(string_list), intent(in) :: this` | `in` | `scalar / see type` | required / not marked OPTIONAL | String-list object, ordered array of string values. (curated from implementation at the stated source location) |

Return: `yesno`. Declaration: `logical :: yesno`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.
