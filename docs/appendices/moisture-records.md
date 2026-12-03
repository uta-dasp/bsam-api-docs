# Parser records: `source/libbsam/moisture.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 67 | — | `read(nfnmin,'(a)') buffer` |
| 70 | — | `read(nfnmin,'(a)') buffer` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 143 | `case("program")` |
| 145 | `case("converter")` |
| 147 | `case("converter_utils")` |
| 149 | `case("directory")` |
| 151 | `case("steps")` |
| 170 | `case default` |