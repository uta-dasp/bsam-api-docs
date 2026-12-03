# Parser records: `source/libbsam/material.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 376 | case("*cdm") | `read(val%chars,*) self%cdm` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 243 | `case("e11")` |
| 246 | `case("e22")` |
| 249 | `case("e33")` |
| 252 | `case("g13")` |
| 255 | `case("g23")` |
| 258 | `case("g12")` |
| 261 | `case("nu13")` |
| 264 | `case("nu23")` |
| 267 | `case("nu12")` |
| 270 | `case("xt")` |
| 273 | `case("xc")` |
| 276 | `case("yt")` |
| 279 | `case("yc")` |
| 282 | `case("s")` |
| 285 | `case("s13")` |
| 288 | `case("s12")` |
| 291 | `case("s23")` |
| 294 | `case("fxt")` |
| 297 | `case("fxc")` |
| 300 | `case("fgt")` |
| 303 | `case("fgc")` |
| 306 | `case("gxt")` |
| 309 | `case("gxc")` |
| 312 | `case("rho", "density")` |
| 315 | `case("a11")` |
| 318 | `case("a22")` |
| 321 | `case("a33")` |
| 324 | `case("b11")` |
| 327 | `case("b22")` |
| 330 | `case("b33")` |
| 333 | `case("lv1")` |
| 336 | `case("lv2")` |
| 339 | `case("lv3")` |
| 342 | `case("lv4")` |
| 345 | `case("lv5")` |
| 348 | `case("lv6")` |
| 351 | `case("s1")` |
| 354 | `case("s2")` |
| 357 | `case("eta1")` |
| 360 | `case("*fiber")` |
| 363 | `case("*max_crack_angle")` |
| 366 | `case("cure_temp","tcure")` |
| 369 | `case("amp")` |
| 372 | `case("test_temp")` |
| 375 | `case("*cdm")` |
| 378 | `case("e")` |
| 381 | `case("nu")` |
| 384 | `case("y0")` |
| 387 | `case("yinf")` |
| 390 | `case("pbeta")` |
| 393 | `case("hiso")` |
| 396 | `case("hkin")` |
| 398 | `case default` |
| 698 | `case (1)` |
| 737 | `case (0)` |