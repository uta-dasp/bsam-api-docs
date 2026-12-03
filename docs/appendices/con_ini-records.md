# Parser records: `source/libbsam/con_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 56 | — | `READ(nfnmin,*) itype` |
| 66 | — | `READ(nfnmin,*) eblock` |
| 75 | CASE("*mic=") | `READ(nfnmin,'(A80)') all_string` |
| 84 | CASE("*fati") | `READ(nfnmin,*) eblock,icc(i)%fatigue` |
| 104 | CASE (1,10) | `READ(nfnmin,*) icc(i)%param(1:nparam), icc(i)%coeff(1,1)` |
| 123 | CASE (2) | `READ(nfnmin,*) icc(i)%param(1:nparam), icc(i)%coeff(1:3,1)` |
| 145 | CASE (21) | `READ(nfnmin,*) icc(i)%param(1:nparam)` |
| 151 | CASE (21) | `READ(nfnmin,*) j, icc(i)%attrib(io,1)` |
| 183 | CASE (11,12,13,110,120,130) | `READ(nfnmin,*) icc(i)%param(1:nparam)` |
| 189 | CASE (11,12,13,110,120,130) | `READ(nfnmin,*) j, icc(i)%attrib(io,1)` |
| 214 | CASE (3) | `READ(nfnmin,*) icc(i)%param(1:nparam),icc(i)%attrib(1:nattrib,1),icc(i)%coeff(1:ncoeff,1)` |
| 239 | CASE (4) | `READ(nfnmin,*) icc(i)%param(1:nparam),icc(i)%attrib(1:nattrib,1),icc(i)%coeff(1:ncoeff,1)` |
| 267 | CASE (5) | `READ(nfnmin,*) icc(i)%param(1:nparam)` |
| 289 | CASE (6) | `READ(nfnmin,*) icc(i)%param(1:nparam)` |
| 309 | CASE (7) | `READ(nfnmin,*) icc(i)%param(1:nparam)` |
| 325 | CASE (8) | `READ(nfnmin,*) icc(i)%param(1:nparam)` |
| 342 | — | `READ(nfnmin,*) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 70 | `CASE("*xyzl")` |
| 72 | `CASE("*mic=")` |
| 82 | `CASE("*fati")` |
| 87 | `CASE DEFAULT` |
| 96 | `CASE (1,10)` |
| 116 | `CASE (2)` |
| 138 | `CASE (21)` |
| 168 | `CASE (11,12,13,110,120,130)` |
| 204 | `CASE (3)` |
| 229 | `CASE (4)` |
| 257 | `CASE (5)` |
| 279 | `CASE (6)` |
| 303 | `CASE (7)` |
| 319 | `CASE (8)` |
| 335 | `CASE DEFAULT` |