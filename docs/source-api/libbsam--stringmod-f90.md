# `source/libbsam/stringmod.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `b2975a172ebd7dd6ee8a3443ebaf44543981b4dc6d42c691993fb6d119661c84`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 26 | `private :: str2num_dr,str2num_sr,str2num_di,str2num_si` |
| 27 | `private :: num2str_dr,num2str_sr,num2str_di,num2str_si` |
| 28 | `private :: writeq_dr,writeq_sr,writeq_di,writeq_si` |
| 36 | `interface str2num` |
| 54 | `interface num2str` |
| 61 | `interface get_num2str` |
| 75 | `interface writeq` |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [parse_delim](#routine-parse_delim-97) | `strings` | 97 |
| [compact](#routine-compact-132) | `strings` | 132 |
| [removesp](#routine-removesp-180) | `strings` | 180 |
| [str2num_dr](#routine-str2num_dr-217) | `strings` | 217 |
| [str2num_sr](#routine-str2num_sr-249) | `strings` | 249 |
| [str2num_di](#routine-str2num_di-283) | `strings` | 283 |
| [str2num_si](#routine-str2num_si-315) | `strings` | 315 |
| [str2dr](#routine-str2dr-343) | `strings` | 343 |
| [str2real](#routine-str2real-355) | `strings` | 355 |
| [str2di](#routine-str2di-367) | `strings` | 367 |
| [str2int](#routine-str2int-378) | `strings` | 378 |
| [shiftstr](#routine-shiftstr-394) | `strings` | 394 |
| [insertstr](#routine-insertstr-421) | `strings` | 421 |
| [delsubstr](#routine-delsubstr-449) | `strings` | 449 |
| [delall](#routine-delall-473) | `strings` | 473 |
| [uppercase](#routine-uppercase-499) | `strings` | 499 |
| [lowercase](#routine-lowercase-539) | `strings` | 539 |
| [readline](#routine-readline-582) | `strings` | 582 |
| [match_delim](#routine-match_delim-611) | `strings` | 611 |
| [num2str_dr](#routine-num2str_dr-680) | `strings` | 680 |
| [num2str_sr](#routine-num2str_sr-708) | `strings` | 708 |
| [num2str_di](#routine-num2str_di-735) | `strings` | 735 |
| [num2str_si](#routine-num2str_si-762) | `strings` | 762 |
| [num2str_dr_func](#routine-num2str_dr_func-789) | `strings` | 789 |
| [num2str_sr_func](#routine-num2str_sr_func-805) | `strings` | 805 |
| [num2str_di_func](#routine-num2str_di_func-821) | `strings` | 821 |
| [num2str_si_func](#routine-num2str_si_func-837) | `strings` | 837 |
| [trimzero](#routine-trimzero-851) | `strings` | 851 |
| [writeq_dr](#routine-writeq_dr-892) | `strings` | 892 |
| [writeq_sr](#routine-writeq_sr-923) | `strings` | 923 |
| [writeq_di](#routine-writeq_di-952) | `strings` | 952 |
| [writeq_si](#routine-writeq_si-981) | `strings` | 981 |
| [is_letter](#routine-is_letter-1005) | `strings` | 1005 |
| [is_digit](#routine-is_digit-1025) | `strings` | 1025 |
| [split](#routine-split-1056) | `strings` | 1056 |
| [removebksl](#routine-removebksl-1122) | `strings` | 1122 |
| [get_basename](#routine-get_basename-1161) | `strings` | 1161 |
| [strip_extension](#routine-strip_extension-1186) | `strings` | 1186 |
| [FIND_VALUE](#routine-find_value-1215) | `strings` | 1215 |
| [FIND_VALUES](#routine-find_values-1251) | `strings` | 1251 |
| [readfileclean](#routine-readfileclean-1304) | `strings` | 1304 |
| [readfileline](#routine-readfileline-1350) | `strings` | 1350 |

<a id="routine-parse_delim-97"></a>
## `parse_delim`

Source: `source/libbsam/stringmod.f90:97` through line 124. Scope: `strings`. Kind: subroutine.

```fortran
subroutine parse_delim(str,delims,args,nargs)
```

**Purpose (source comment):** Parses a string by splitting on each given delimeter

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `delims` | `character(len=*) :: delims` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `args` | `character(len=*), dimension(:) :: args` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `nargs` | `integer :: nargs` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `compact`, `removebksl`, `split`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-compact-132"></a>
## `compact`

Source: `source/libbsam/stringmod.f90:132` through line 173. Scope: `strings`. Kind: subroutine.

```fortran
subroutine compact(str)
```

**Purpose (source comment):** Merges string spaces and deletes control characters

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-removesp-180"></a>
## `removesp`

Source: `source/libbsam/stringmod.f90:180` through line 207. Scope: `strings`. Kind: subroutine.

```fortran
subroutine removesp(str)
```

**Purpose (source comment):** Remove whitespace and control characters from a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-str2num_dr-217"></a>
## `str2num_dr`

Source: `source/libbsam/stringmod.f90:217` through line 239. Scope: `strings`. Kind: subroutine.

```fortran
subroutine str2num_dr(str,rnum,ios)
```

**Purpose (source comment):** Converts number string to a double precision real number

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rnum` | `real(real64) :: rnum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ios` | `integer,intent(out), optional :: ios` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-str2num_sr-249"></a>
## `str2num_sr`

Source: `source/libbsam/stringmod.f90:249` through line 271. Scope: `strings`. Kind: subroutine.

```fortran
subroutine str2num_sr(str,rnum,ios)
```

**Purpose (source comment):** Converts number string to a single precision real number

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rnum` | `real(real32) :: rnum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ios` | `integer,intent(out), optional :: ios` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-str2num_di-283"></a>
## `str2num_di`

Source: `source/libbsam/stringmod.f90:283` through line 303. Scope: `strings`. Kind: subroutine.

```fortran
subroutine str2num_di(str,inum,ios)
```

**Purpose (source comment):** Converts number string to a double precision integer

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `inum` | `integer(int64) :: inum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ios` | `integer,intent(out),optional :: ios` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-str2num_si-315"></a>
## `str2num_si`

Source: `source/libbsam/stringmod.f90:315` through line 337. Scope: `strings`. Kind: subroutine.

```fortran
subroutine str2num_si(str,inum,ios)
```

**Purpose (source comment):** Converts number string to a single precision integer

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `inum` | `integer(int32) :: inum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ios` | `integer,intent(out),optional :: ios` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `str2num_dr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-str2dr-343"></a>
## `str2dr`

Source: `source/libbsam/stringmod.f90:343` through line 349. Scope: `strings`. Kind: function.

```fortran
function str2dr(str) result(rnum)
```

**Purpose (source comment):** Function version of str2num_dr for quick assign

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `rnum`. Declaration: `real(real64) :: rnum`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `str2num_dr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-str2real-355"></a>
## `str2real`

Source: `source/libbsam/stringmod.f90:355` through line 361. Scope: `strings`. Kind: function.

```fortran
function str2real(str) result(rnum)
```

**Purpose (source comment):** Function version of str2num_sr for quick assign

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `rnum`. Declaration: `real(real32) :: rnum`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `str2num_sr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-str2di-367"></a>
## `str2di`

Source: `source/libbsam/stringmod.f90:367` through line 373. Scope: `strings`. Kind: function.

```fortran
function str2di(str) result(inum)
```

**Purpose (source comment):** Function version of str2num_di for quick assign

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `inum`. Declaration: `integer(real64) :: inum`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `str2num_di`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-str2int-378"></a>
## `str2int`

Source: `source/libbsam/stringmod.f90:378` through line 384. Scope: `strings`. Kind: function.

```fortran
function str2int(str) result(inum)
```

**Purpose (source comment):** Function version of str2num_si for quick assign

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `inum`. Declaration: `integer(real32) :: inum`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `str2num_si`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-shiftstr-394"></a>
## `shiftstr`

Source: `source/libbsam/stringmod.f90:394` through line 411. Scope: `strings`. Kind: subroutine.

```fortran
subroutine shiftstr(str,n)
```

**Purpose (source comment):** Shift string by n positions

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `integer :: n` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-insertstr-421"></a>
## `insertstr`

Source: `source/libbsam/stringmod.f90:421` through line 440. Scope: `strings`. Kind: subroutine.

```fortran
subroutine insertstr(str,strins,loc)
```

**Purpose (source comment):** Insert one string into another

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `strins` | `character(len=*) :: strins` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `loc` | `integer :: loc` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-delsubstr-449"></a>
## `delsubstr`

Source: `source/libbsam/stringmod.f90:449` through line 465. Scope: `strings`. Kind: subroutine.

```fortran
subroutine delsubstr(str,substr)
```

**Purpose (source comment):** Delete first occurrent of a substring from a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `substr` | `character(len=*) :: substr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-delall-473"></a>
## `delall`

Source: `source/libbsam/stringmod.f90:473` through line 491. Scope: `strings`. Kind: subroutine.

```fortran
subroutine delall(str,substr)
```

**Purpose (source comment):** Delete all occurrences of a substring from a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `substr` | `character(len=*) :: substr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-uppercase-499"></a>
## `uppercase`

Source: `source/libbsam/stringmod.f90:499` through line 531. Scope: `strings`. Kind: function.

```fortran
function uppercase(str) result(ucstr)
```

**Purpose (source comment):** Convert string to upper case

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character (len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `ucstr`. Declaration: `character (len=len_trim(str)) :: ucstr`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-lowercase-539"></a>
## `lowercase`

Source: `source/libbsam/stringmod.f90:539` through line 572. Scope: `strings`. Kind: function.

```fortran
function lowercase(str) result(lcstr)
```

**Purpose (source comment):** Convert string to lower case

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character (len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `lcstr`. Declaration: `character (len=len_trim(str)) :: lcstr`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-readline-582"></a>
## `readline`

Source: `source/libbsam/stringmod.f90:582` through line 602. Scope: `strings`. Kind: subroutine.

```fortran
subroutine readline(nunit,line,ios)
```

**Purpose (source comment):** Read next non-blank, non-comment line from unit

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nunit` | `integer :: nunit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `line` | `character (len=*) :: line` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ios` | `integer, intent(out), optional :: ios` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-match_delim-611"></a>
## `match_delim`

Source: `source/libbsam/stringmod.f90:611` through line 668. Scope: `strings`. Kind: subroutine.

```fortran
subroutine match_delim(str,ipos,imatch)
```

**Purpose (source comment):** Get the position of a matching delimiter in a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ipos` | `integer :: ipos` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `imatch` | `integer :: imatch` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-num2str_dr-680"></a>
## `num2str_dr`

Source: `source/libbsam/stringmod.f90:680` through line 696. Scope: `strings`. Kind: subroutine.

```fortran
subroutine num2str_dr(rnum,str,fmt)
```

**Purpose (source comment):** Write a double precision real number to a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `rnum` | `real(real64) :: rnum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*),intent(in),optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-num2str_sr-708"></a>
## `num2str_sr`

Source: `source/libbsam/stringmod.f90:708` through line 724. Scope: `strings`. Kind: subroutine.

```fortran
subroutine num2str_sr(rnum,str,fmt)
```

**Purpose (source comment):** Write a single precision real number to a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `rnum` | `real(real32) :: rnum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*),intent(in),optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-num2str_di-735"></a>
## `num2str_di`

Source: `source/libbsam/stringmod.f90:735` through line 751. Scope: `strings`. Kind: subroutine.

```fortran
subroutine num2str_di(inum,str,fmt)
```

**Purpose (source comment):** Write a double precision integer to a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `inum` | `integer(int64) :: inum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*),intent(in),optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-num2str_si-762"></a>
## `num2str_si`

Source: `source/libbsam/stringmod.f90:762` through line 778. Scope: `strings`. Kind: subroutine.

```fortran
subroutine num2str_si(inum,str,fmt)
```

**Purpose (source comment):** Write a single precision integer to a string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `inum` | `integer(int32) :: inum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*),intent(in),optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-num2str_dr_func-789"></a>
## `num2str_dr_func`

Source: `source/libbsam/stringmod.f90:789` through line 795. Scope: `strings`. Kind: function.

```fortran
function num2str_dr_func(rnum) result(str)
```

**Purpose (source comment):** Function version of num2str_dr for quick write

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `rnum` | `real(real64) :: rnum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `str`. Declaration: `character(len=50) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `num2str_dr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-num2str_sr_func-805"></a>
## `num2str_sr_func`

Source: `source/libbsam/stringmod.f90:805` through line 811. Scope: `strings`. Kind: function.

```fortran
function num2str_sr_func(rnum) result(str)
```

**Purpose (source comment):** Function version of num2str_sr for quick write

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `rnum` | `real(real32) :: rnum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `str`. Declaration: `character(len=50) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `num2str_sr`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-num2str_di_func-821"></a>
## `num2str_di_func`

Source: `source/libbsam/stringmod.f90:821` through line 827. Scope: `strings`. Kind: function.

```fortran
function num2str_di_func(inum) result(str)
```

**Purpose (source comment):** Function version of num2str_di for quick write

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `inum` | `integer(real64) :: inum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `str`. Declaration: `character(len=50) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `num2str_di`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-num2str_si_func-837"></a>
## `num2str_si_func`

Source: `source/libbsam/stringmod.f90:837` through line 843. Scope: `strings`. Kind: function.

```fortran
function num2str_si_func(inum) result(str)
```

**Purpose (source comment):** Function version of num2str_si for quick write

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `inum` | `integer(real32) :: inum` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `str`. Declaration: `character(len=50) :: str`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `CALL` targets: `num2str_si`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-trimzero-851"></a>
## `trimzero`

Source: `source/libbsam/stringmod.f90:851` through line 878. Scope: `strings`. Kind: subroutine.

```fortran
subroutine trimzero(str)
```

**Purpose (source comment):** Delete nonsignificant trailing zeros from a number string

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-writeq_dr-892"></a>
## `writeq_dr`

Source: `source/libbsam/stringmod.f90:892` through line 909. Scope: `strings`. Kind: subroutine.

```fortran
subroutine writeq_dr(unit,namestr,rvalue,fmt)
```

**Purpose (source comment):** Writes "<name> = <value>" to a file unit

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `unit` | `integer :: unit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `namestr` | `character(len=*) :: namestr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rvalue` | `real(real64) :: rvalue` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*), intent(in), optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `num2str`, `trimzero`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-writeq_sr-923"></a>
## `writeq_sr`

Source: `source/libbsam/stringmod.f90:923` through line 940. Scope: `strings`. Kind: subroutine.

```fortran
subroutine writeq_sr(unit,namestr,rvalue,fmt)
```

**Purpose (source comment):** Writes "<name> = <value>" to a file unit

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `unit` | `integer :: unit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `namestr` | `character(len=*) :: namestr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `rvalue` | `real(real32) :: rvalue` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*), intent(in), optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `num2str`, `trimzero`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-writeq_di-952"></a>
## `writeq_di`

Source: `source/libbsam/stringmod.f90:952` through line 969. Scope: `strings`. Kind: subroutine.

```fortran
subroutine writeq_di(unit,namestr,ivalue,fmt)
```

**Purpose (source comment):** Writes "<name> = <value>" to a file unit

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `unit` | `integer :: unit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `namestr` | `character(len=*) :: namestr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ivalue` | `integer(int64) :: ivalue` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*), intent(in), optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `num2str`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-writeq_si-981"></a>
## `writeq_si`

Source: `source/libbsam/stringmod.f90:981` through line 998. Scope: `strings`. Kind: subroutine.

```fortran
subroutine writeq_si(unit,namestr,ivalue,fmt)
```

**Purpose (source comment):** Writes "<name> = <value>" to a file unit

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `unit` | `integer :: unit` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `namestr` | `character(len=*) :: namestr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `ivalue` | `integer(int32) :: ivalue` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `fmt` | `character(len=*), intent(in), optional :: fmt` | `in` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `num2str`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-is_letter-1005"></a>
## `is_letter`

Source: `source/libbsam/stringmod.f90:1005` through line 1018. Scope: `strings`. Kind: function.

```fortran
function is_letter(ch) result(res)
```

**Purpose (source comment):** Check if a character is a letter

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ch` | `character :: ch` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `res`. Declaration: `logical :: res`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-is_digit-1025"></a>
## `is_digit`

Source: `source/libbsam/stringmod.f90:1025` through line 1038. Scope: `strings`. Kind: function.

```fortran
function is_digit(ch) result(res)
```

**Purpose (source comment):** Check if a character is a digit

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ch` | `character :: ch` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `res`. Declaration: `logical :: res`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-split-1056"></a>
## `split`

Source: `source/libbsam/stringmod.f90:1056` through line 1114. Scope: `strings`. Kind: subroutine.

```fortran
subroutine split(str,delims,before,sep)
```

**Purpose (source comment):** Split a string on the first instance of a delimeter

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `delims` | `character(len=*) :: delims` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `before` | `character(len=*) :: before` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `sep` | `character,intent(out),optional :: sep` | `out` | `scalar / see type` | optional; see declaration | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `compact`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-removebksl-1122"></a>
## `removebksl`

Source: `source/libbsam/stringmod.f90:1122` through line 1154. Scope: `strings`. Kind: subroutine.

```fortran
subroutine removebksl(str)
```

**Purpose (source comment):** Remove single backslashes from a string (condense multiple)

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-get_basename-1161"></a>
## `get_basename`

Source: `source/libbsam/stringmod.f90:1161` through line 1179. Scope: `strings`. Kind: function.

```fortran
function get_basename(str) result(base)
```

**Purpose (source comment):** Get the base name of a file name

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `base`. Declaration: `character(len_trim(str)) :: base`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

Direct `USE` dependencies: `sys`.

<a id="routine-strip_extension-1186"></a>
## `strip_extension`

Source: `source/libbsam/stringmod.f90:1186` through line 1196. Scope: `strings`. Kind: function.

```fortran
function strip_extension(str) result(base)
```

**Purpose (source comment):** Get file name without extension

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Return: `base`. Declaration: `character(len_trim(str)) :: base`. A type prefix on the function signature can supply the return type when there is no separate declaration. No physical unit is inferred from its type.

<a id="routine-find_value-1215"></a>
## `FIND_VALUE`

Source: `source/libbsam/stringmod.f90:1215` through line 1246. Scope: `strings`. Kind: subroutine.

```fortran
subroutine FIND_VALUE(str, find_str, delims, r8number, status,n)
```

**Purpose (source comment):** Finds a numeric value in a string after a specified find_str

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `find_str` | `character(len=*) :: find_str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `delims` | `character(len=*) :: delims` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `r8number` | `real(8) :: r8number` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `status` | `logical :: status` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n` | `integer, optional :: n` | `not declared` | `scalar / see type` | optional; see declaration | read n numerical values following the keyword |

Direct `CALL` targets: `compact`, `parse_delim`, `str2num`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-find_values-1251"></a>
## `FIND_VALUES`

Source: `source/libbsam/stringmod.f90:1251` through line 1289. Scope: `strings`. Kind: subroutine.

```fortran
subroutine FIND_VALUES(str, find_str, delims, array, n_count, status)
```

**Purpose (source comment):** same as above but finds n values after the "find_str" input:  str, find_str, delims output: array, n_count, status

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `str` | `character(len=*) :: str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `find_str` | `character(len=*) :: find_str` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `delims` | `character(len=*) :: delims` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `array` | `real(8) :: array(:)` | `not declared` | `(:)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `n_count` | `integer :: n_count` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | count the values read |
| `status` | `logical :: status` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `compact`, `parse_delim`, `str2num`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-readfileclean-1304"></a>
## `readfileclean`

Source: `source/libbsam/stringmod.f90:1304` through line 1336. Scope: `strings`. Kind: subroutine.

```fortran
subroutine readfileclean(nfnmin,tmp_string)
```

**Purpose (source comment):** Read input file lines.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nfnmin` | `INTEGER :: nfnmin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |
| `tmp_string` | `type(string_list) :: tmp_string` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

Direct `USE` dependencies: `class_string`, `sys`.

Direct `CALL` targets: `pause`, `temp_string%clean`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-readfileline-1350"></a>
## `readfileline`

Source: `source/libbsam/stringmod.f90:1350` through line 1380. Scope: `strings`. Kind: subroutine.

```fortran
subroutine readfileline(nfnmin,rightline)
```

**Purpose (source comment):** Read input file lines.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `nfnmin` | `INTEGER :: nfnmin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |
| `rightline` | `Character(240) :: rightline` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | ZG |

Direct `USE` dependencies: `class_string`, `sys`.

Direct `CALL` targets: `pause`, `temp_string%clean`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.
