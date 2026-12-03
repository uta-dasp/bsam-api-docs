# Parser records: `source/libbsam/interface_material.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 204 | `case("k","penalty","penalty_stiffness")` |
| 207 | `case("tol","tolerance")` |
| 210 | `case("fric","friction")` |
| 213 | `case("initval","init")` |
| 216 | `case("yt")` |
| 219 | `case("yc")` |
| 222 | `case("s")` |
| 225 | `case("gic","g1c")` |
| 228 | `case("giic","g11c")` |
| 231 | `case("giiic","g111c")` |
| 234 | `case("s1")` |
| 237 | `case("s2")` |
| 240 | `case("eta1")` |
| 243 | `case("m1")` |
| 246 | `case("m2")` |
| 249 | `case("c1")` |
| 252 | `case("c2")` |
| 255 | `case("eta2")` |
| 258 | `case("cure_temp","tcure")` |
| 261 | `case("amp")` |
| 264 | `case("test_temp")` |
| 267 | `case("davila")` |
| 270 | `case("tangent")` |
| 273 | `case("rel_t")` |
| 276 | `case default` |