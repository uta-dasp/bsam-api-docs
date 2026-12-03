# Parser records: `source/libbsam/iap_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 157 | — | `read(req,*) buffer` |
| 181 | — | `read(req,*,iostat = error) temp_string` |
| 189 | — | `read(req,*) buffer` |
| 204 | — | `read(req,*,iostat = error) temp_string` |
| 220 | — | `read(req,*) buffer` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 251 | `CASE (100)` |
| 261 | `CASE DEFAULT` |
| 278 | `CASE DEFAULT` |
| 281 | `CASE (100)` |