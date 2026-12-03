# Parser records: `source/libbsam/ibn_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 148 | CASE (1, 2) | `IF (itype == 2)  READ(nfnmin,*) ibn(i)%temperature` |
| 151 | CASE (1, 2) | `READ(nfnmin,'(A80)')all_string` |
| 223 | CASE (1, 2) → CASE("*g-co") | `READ(nfnmin,'(A80)') G_string` |
| 257 | CASE (1, 2) → case('*solv') | `READ(nfnmin,*)  ibn(i)%slv_shedule` |
| 270 | CASE (1, 2) → case('*name') | `READ(nfnmin,*) keyword` |
| 488 | CASE (1, 2) → CASE ('*boun') → case('glob') | `read(11,*) ktp` |
| 494 | CASE (1, 2) → CASE ('*boun') → case('glob') | `READ(11,*) cluster, nset, node, x, y,z, u, v, w, f1, f2, f3` |
| 1390 | CASE (1, 2) → CASE ('*conv') | `READ(nfnmin,*) file_n` |
| 1406 | CASE (1, 2) → CASE ('*conv') → CASE("mint") | `READ(nfnmin,'(A80)') G_string` |
| 1421 | CASE (1, 2) → CASE ('*conv') → CASE("d_in") | `READ(nfnmin,'(A80)') G_string` |
| 1430 | CASE (1, 2) → CASE ('*conv') → CASE("it_r") | `READ(nfnmin,'(A80)') G_string` |
| 1439 | CASE (1, 2) → CASE ('*conv') → CASE("d_re") | `READ(nfnmin,'(A80)') G_string` |
| 1448 | CASE (1, 2) → CASE ('*conv') → CASE("d_mi") | `READ(nfnmin,'(A80)') G_string` |
| 1457 | CASE (1, 2) → CASE ('*conv') → CASE("it_o") | `READ(nfnmin,'(A80)') G_string` |
| 1466 | CASE (1, 2) → CASE ('*conv') → CASE("d_ma") | `READ(nfnmin,'(A80)') G_string` |
| 1476 | CASE (1, 2) → CASE ('*conv') → CASE("fati") | `READ(nfnmin,'(A80)') G_string` |
| 1552 | CASE (1, 2) → CASE ('*conv') → CASE("rela","abso") | `READ(nfnmin,'(A80)') G_string` |
| 1580 | CASE (1, 2) → CASE ('*conv') → CASE("maxi") | `READ(nfnmin,'(A80)') G_string` |
| 1607 | CASE (1, 2) → CASE ('*conv') → CASE("inve") | `READ(nfnmin,'(A80)') G_string` |
| 2030 | — | `READ(nfnmin,*) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 144 | `CASE (1, 2)` |
| 219 | `CASE("*g-co")` |
| 231 | `CASE("*G-C")` |
| 232 | `case("UPDA","DAMP")` |
| 235 | `case("G_IT")` |
| 237 | `case("G_TH","GMIN")` |
| 239 | `case("GMAX")` |
| 241 | `case("GTHR")` |
| 243 | `case("NO_D")` |
| 245 | `case default` |
| 256 | `case('*solv')` |
| 259 | `case('*geo_')` |
| 262 | `case('*name')` |
| 284 | `case('*stat')` |
| 292 | `case ('rest')` |
| 294 | `case('no')` |
| 297 | `case default` |
| 303 | `CASE ('*clus')` |
| 372 | `CASE ('*boun')` |
| 414 | `case('type')` |
| 423 | `case('comp')` |
| 426 | `case('name')` |
| 428 | `case('valu')` |
| 430 | `case('nset')` |
| 465 | `case('glob')` |
| 514 | `case default` |
| 536 | `CASE('*conn')` |
| 597 | `case('-2  ')` |
| 601 | `case('-21 ')` |
| 605 | `case('noda')` |
| 609 | `case('surf')` |
| 634 | `case('type')` |
| 636 | `case('name')` |
| 638 | `case('comp','tole')` |
| 640 | `case('sear')` |
| 658 | `case('-2  ','-21 ')` |
| 694 | `case('mate')` |
| 697 | `case('cons')` |
| 700 | `case('fail')` |
| 703 | `case('mset','sset')` |
| 754 | `case('last')` |
| 798 | `case('noda')` |
| 821 | `case('mset')` |
| 827 | `case('sset')` |
| 837 | `case('surf')` |
| 879 | `case('mate')` |
| 882 | `case('cons')` |
| 885 | `case('fail')` |
| 888 | `case('mset','sset')` |
| 943 | `CASE('*load')` |
| 1097 | `case('stat')` |
| 1101 | `case('fati')` |
| 1107 | `case('2dfa')` |
| 1113 | `case('redu')` |
| 1119 | `case default` |
| 1136 | `case(1)` |
| 1139 | `case(2,3,21,22,31)` |
| 1196 | `case('stat')` |
| 1201 | `case('name')` |
| 1203 | `case('incr')` |
| 1205 | `case('nste')` |
| 1207 | `case('type','    ','bloc')` |
| 1209 | `case default` |
| 1216 | `case('fati','2dfa','redu')` |
| 1221 | `case('name')` |
| 1223 | `case('maxc')` |
| 1225 | `case('minc')` |
| 1227 | `case('incr')` |
| 1229 | `case('r   ')` |
| 1231 | `case('nste')` |
| 1233 | `case('inic')` |
| 1235 | `case('type','    ','bloc')` |
| 1237 | `case default` |
| 1241 | `case default` |
| 1279 | `case(1)` |
| 1282 | `case(2,3)` |
| 1289 | `case(1)` |
| 1291 | `case(2,3)` |
| 1306 | `case('chan')` |
| 1321 | `case('valu')` |
| 1323 | `case('type')` |
| 1337 | `case('maxc')` |
| 1344 | `case('minc')` |
| 1346 | `case('r   ')` |
| 1371 | `case(1)` |
| 1374 | `case(2,3)` |
| 1386 | `CASE ('*conv')` |
| 1404 | `CASE("mint")` |
| 1419 | `CASE("d_in")` |
| 1428 | `CASE("it_r")` |
| 1437 | `CASE("d_re")` |
| 1446 | `CASE("d_mi")` |
| 1455 | `CASE("it_o")` |
| 1464 | `CASE("d_ma")` |
| 1474 | `CASE("fati")` |
| 1488 | `CASE("g-co")` |
| 1544 | `CASE("rela","abso")` |
| 1560 | `CASE("RELA")` |
| 1565 | `case("ABSO")` |
| 1578 | `CASE("maxi")` |
| 1605 | `CASE("inve")` |
| 1623 | `CASE DEFAULT` |
| 1634 | `case('*outp')` |
| 1712 | `case('dat')` |
| 1716 | `case('sum')` |
| 1720 | `case('vol')` |
| 1724 | `case('tra')` |
| 1728 | `case('cfv')` |
| 1732 | `case default` |
| 1797 | `case (1)` |
| 1807 | `case('clus')` |
| 1814 | `case('form')` |
| 1818 | `case('inte')` |
| 1821 | `case('c_sy')` |
| 1823 | `case('','type')` |
| 1825 | `case default` |
| 1832 | `case (2)` |
| 1842 | `case('c_sy')` |
| 1844 | `case('nset')` |
| 1857 | `case('','type')` |
| 1859 | `case('inte')` |
| 1862 | `case default` |
| 1869 | `case (4)` |
| 1881 | `case('c_sy')` |
| 1883 | `case('nset')` |
| 1898 | `case('inte')` |
| 1901 | `case('','type')` |
| 1903 | `case default` |
| 1911 | `Case(3,5)` |
| 1921 | `case('c_sy')` |
| 1923 | `case('else')` |
| 1984 | `case('inte')` |
| 1988 | `case('','type')` |
| 1990 | `case default` |
| 2003 | `case default` |
| 2009 | `CASE DEFAULT` |
| 2015 | `case ('end  ','*type')` |
| 2023 | `CASE DEFAULT` |