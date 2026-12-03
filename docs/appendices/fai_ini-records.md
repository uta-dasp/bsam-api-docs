# Parser records: `source/libbsam/fai_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 57 | — | `READ(nfnmin,*) itype` |
| 79 | CASE (1,2) | `READ(nfnmin,*) ifa(i)%coeff(j,1:ncoeff2)` |
| 189 | CASE (18) | `READ(nfnmin,*) ifa(i)%param(1:3)` |
| 197 | CASE (18) | `READ(nfnmin,*) ncoeff2, ifa(i)%coeff(j,1), ifa(i)%coeff(j,2),ifa(i)%coeff(j,3), ifa(i)%coeff(j,4)` |
| 235 | CASE (23,30) | `READ(nfnmin,*) ifa(i)%param(1)` |
| 250 | CASE (22, 29) | `READ(nfnmin,*) ifa(i)%param(1)` |
| 270 | CASE (26) | `read(nfnmin,'(A80)') G_string` |
| 308 | CASE (25) | `READ(nfnmin,*) ifa(i)%param(1)` |
| 331 | — | `READ(nfnmin,*) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 63 | `CASE (1,2)` |
| 95 | `CASE (3,8,9,14,15,16,17,24,28,31,32,33,34,35,36)` |
| 116 | `CASE (4)` |
| 125 | `CASE (45)` |
| 133 | `CASE (5)` |
| 140 | `CASE (6)` |
| 147 | `CASE (7)` |
| 154 | `CASE (10)` |
| 163 | `CASE (11)` |
| 170 | `CASE (12)` |
| 177 | `CASE (13)` |
| 184 | `CASE (18)` |
| 215 | `CASE (19)` |
| 222 | `CASE (20)` |
| 229 | `CASE (23,30)` |
| 243 | `CASE (22, 29)` |
| 259 | `CASE (26)` |
| 286 | `CASE (27)` |
| 296 | `CASE (21)` |
| 303 | `CASE (25)` |
| 319 | `CASE DEFAULT` |