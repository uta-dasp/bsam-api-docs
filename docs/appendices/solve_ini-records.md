# Parser records: `source/libbsam/solve_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 107 | — | `READ(nfnmin,*) itype` |
| 125 | CASE (8,9) | `READ(nfnmin,*) solver(1)%param(2)` |
| 163 | CASE (8,9) | `READ(nfnmin,*) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 11 | `case(1)` |
| 13 | `case(2)` |
| 16 | `case default` |
| 121 | `CASE (8,9)` |
| 166 | `CASE("*in")` |
| 168 | `CASE("*un")` |
| 170 | `CASE DEFAULT` |
| 175 | `CASE DEFAULT` |
| 315 | `CASE(2)` |
| 317 | `CASE(-2)` |
| 319 | `CASE(11)` |
| 321 | `CASE DEFAULT` |
| 356 | `CASE ("pardiso","cpardiso")` |
| 389 | `CASE ('n_threads')` |
| 400 | `CASE ('matrix_type')` |
| 406 | `CASE ('end solver')` |
| 415 | `CASE(2)` |
| 417 | `CASE(-2)` |
| 419 | `CASE(11)` |
| 421 | `CASE DEFAULT` |
| 430 | `CASE DEFAULT` |
| 436 | `CASE ("sheff")` |
| 455 | `CASE ('backend')` |
| 457 | `CASE ('solver')` |
| 459 | `CASE ('preconditioner')` |
| 461 | `CASE ('relative_tolerance')` |
| 463 | `CASE ('maximum_iterations')` |
| 465 | `CASE ('petsc_opts')` |
| 467 | `CASE ('debug_opts')` |
| 469 | `CASE ('end solver')` |
| 486 | `CASE DEFAULT` |
| 492 | `CASE DEFAULT` |