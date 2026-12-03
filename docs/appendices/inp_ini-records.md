# Parser records: `source/libbsam/inp_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 40 | — | `READ(nfnmin,*,IOSTAT=efile) fl` |
| 58 | — | `READ(nfnmin,*) inpt(i)%type` |
| 71 | CASE(2) | `READ(nfnmin,*) inpt(i)%filename` |
| 73 | CASE(2) | `READ(nfnmin,*)inpt(i)%unitnum, inpt(i)%closing` |
| 90 | — | `READ(nfnmin,*) fl` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 62 | `CASE (0)` |
| 66 | `CASE (1)` |
| 69 | `CASE(2)` |
| 78 | `CASE (3)` |
| 84 | `CASE DEFAULT` |