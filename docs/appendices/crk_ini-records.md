# Parser records: `source/libbsam/crk_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 137 | — | `READ (nfnmin, *) itype` |
| 180 | CASE (101, 201, 301) | `READ (nfnmin, *) crk(i)%param(1:2)` |
| 194 | CASE (101, 201, 301) | `READ (nfnmin, *) crk(i)%param(3)` |
| 210 | CASE (101, 201, 301) | `read (nfnmin, *) temp_string` |
| 251 | CASE (101, 201, 301) | `READ (nfnmin, '(A)') ozone` |
| 280 | CASE (101, 201, 301) → CASE ("*fu") | `READ (nfnmin, '(A80)') all_string` |
| 304 | CASE (101, 201, 301) → CASE ("*no") | `READ (ozone, *) normCrack(1:3)` |
| 331 | CASE (101, 201, 301) → Case ("*an") | `READ (ozone, *) angle` |
| 632 | CASE (101, 201, 301) | `READ (nfnmin, *) crk(i)%coeff(1:5, id)` |
| 634 | CASE (101, 201, 301) | `READ (nfnmin, *) crk(i)%coeff(1:3, id)` |
| 659 | CASE (101, 201, 301) | `READ(nfnmin,'(A80)') all_string` |
| 1004 | CASE (12) | `READ (nfnmin, *) crk(i)%attrib(1:2, 1)` |
| 1007 | CASE (12) | `READ (nfnmin, *) crk(i)%attrib(1:3, 2)` |
| 1011 | CASE (12) | `READ (nfnmin, *) crk(i)%param(1:2)` |
| 1021 | CASE (12) → CASE (1) | `READ (nfnmin, *) crk(i)%coeff(1:3, id)` |
| 1024 | CASE (12) → CASE (2) | `READ (nfnmin, *) crk(i)%coeff(1:3, id)` |
| 1027 | CASE (12) → CASE DEFAULT | `READ (nfnmin, *) crk(i)%coeff(1:4, id)` |
| 1064 | CASE (2) | `READ (nfnmin, *) crk(i)%coeff(1:4, 1), crk(i)%param(1)` |
| 1076 | CASE (3) | `READ (nfnmin, *) crk(i)%param(1)` |
| 1085 | CASE (31) | `READ (nfnmin, *) crk(i)%param(1:3)` |
| 1095 | CASE (32) | `READ (nfnmin, *) crk(i)%param(1:2)` |
| 1106 | CASE (32) | `READ (nfnmin, *) crk(i)%attrib(j, 1:2)` |
| 1110 | CASE (32) → CASE (100) | `READ (nfnmin, *) crk(i)%coeff(j, 1)` |
| 1122 | CASE (4) | `READ (nfnmin, *) crk(i)%param(1:2)` |
| 1130 | CASE (5) | `READ (nfnmin, *) crk(i)%param(1:2)` |
| 1132 | CASE (5) | `READ (nfnmin, *) crk(i)%attrib(1:crk(i)%param(2), 1)` |
| 1144 | — | `READ (nfnmin, *) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 142 | `CASE (101)` |
| 147 | `CASE (201)` |
| 152 | `CASE (301)` |
| 157 | `CASE DEFAULT` |
| 173 | `CASE (101, 201, 301)` |
| 273 | `CASE ("*op")` |
| 276 | `CASE ("*fu")` |
| 289 | `CASE ("*no")` |
| 320 | `CASE ("*fi")` |
| 324 | `Case ("*an")` |
| 334 | `case ("*mi")` |
| 346 | `case ("*ma")` |
| 355 | `CASE DEFAULT` |
| 507 | `case ('C3D8','Y3D8')` |
| 513 | `case ('C3D10','C3D4')` |
| 524 | `case default` |
| 558 | `case ('C3D8','Y3D8')` |
| 564 | `case ('C3D4','C3D10')` |
| 573 | `case default` |
| 841 | `case ('C3D8','Y3D8')` |
| 844 | `case ('C3D10')` |
| 847 | `case default` |
| 994 | `CASE (12)` |
| 1020 | `CASE (1)` |
| 1023 | `CASE (2)` |
| 1026 | `CASE DEFAULT` |
| 1058 | `CASE (2)` |
| 1074 | `CASE (3)` |
| 1083 | `CASE (31)` |
| 1093 | `CASE (32)` |
| 1109 | `CASE (100)` |
| 1113 | `CASE DEFAULT` |
| 1120 | `CASE (4)` |
| 1128 | `CASE (5)` |