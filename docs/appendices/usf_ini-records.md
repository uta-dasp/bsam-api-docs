# Parser records: `source/libbsam/usf_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 57 | — | `READ(nfnmin,*,IOSTAT=ios) itype` |
| 74 | CASE (1) | `READ(nfnmin,*) nparam` |
| 79 | CASE (2) | `READ(nfnmin,*) nparam` |
| 84 | CASE (3) | `READ(nfnmin,*) nparam` |
| 89 | CASE (4) | `READ(nfnmin,*) nparam` |
| 94 | CASE (5) | `READ(nfnmin,*) nparam` |
| 99 | CASE (100) | `READ(nfnmin,'(A30)') fnusf` |
| 103 | CASE (100) | `READ(25,*) nparam` |
| 108 | CASE (101) | `READ(nfnmin,*) nparam` |
| 114 | CASE (201) | `READ(nfnmin,*) nparam` |
| 147 | CASE (1,2,3,4) | `READ(nfnmin,*) (usf(i)%coeff(j,k),k=1,ncolm)` |
| 150 | CASE (5) | `READ(nfnmin,*) (usf(i)%rang(j),j=1,2)` |
| 152 | CASE (5) | `READ(nfnmin,*) (usf(i)%coeff(j,k),k=1,ncolm)` |
| 162 | CASE (100, 101) | `READ(inp,*) x_dat(j), y_dat(j)` |
| 189 | CASE (201) | `READ(inp,*) x_dat(j),y1_dat(j),y2_dat(j),y3_dat(j)` |
| 261 | — | `READ(nfnmin,*) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 73 | `CASE (1)` |
| 78 | `CASE (2)` |
| 83 | `CASE (3)` |
| 88 | `CASE (4)` |
| 93 | `CASE (5)` |
| 98 | `CASE (100)` |
| 107 | `CASE (101)` |
| 113 | `CASE (201)` |
| 119 | `CASE (301)` |
| 124 | `CASE DEFAULT` |
| 145 | `CASE (1,2,3,4)` |
| 149 | `CASE (5)` |
| 154 | `CASE (100, 101)` |
| 174 | `CASE (201)` |
| 215 | `CASE (1)` |
| 222 | `CASE (2,3,4)` |
| 233 | `CASE (5)` |
| 245 | `CASE (100,101,200)` |
| 254 | `CASE(301)` |