# Parser records: `source/libbsam/statistical_dist.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 233 | `case ("type")` |
| 235 | `case ("approx", "approximation")` |
| 237 | `case ("seed", "seeding")` |
| 239 | `case ("alpha")` |
| 241 | `case ("v0")` |
| 243 | `case ("gen", "generation")` |
| 245 | `case ("seed_window_section")` |
| 292 | `case (3)` |
| 295 | `case('fiber', 'fibers')` |
| 380 | `case('coordinates')` |
| 403 | `case default` |
| 501 | `case default` |