# Parser records: `source/libbsam/mat_ini.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 253 | CASE(999) | `read(nfnmin,'(a)') line` |
| 276 | CASE(998) | `read(nfnmin,'(a)') line` |
| 309 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) s_sup` |
| 315 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE( "*fibe") | `READ(nfnmin,*) s_sup, mat(i)%strength(1,2)` |
| 333 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE( "*bimo") | `READ(nfnmin,*) s_sup,mat(i)%bimod_compression_modulus,mat(i)%bimod_strain_threshold` |
| 346 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) s_sup` |
| 350 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(1,1)` |
| 351 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(2,1)` |
| 352 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(3,1)` |
| 353 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(4,1)` |
| 354 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(5,1)` |
| 355 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(6,1)` |
| 356 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(7,1)` |
| 357 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 358 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(9,1)` |
| 359 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(10,1)` |
| 360 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(11,1)` |
| 362 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==1.or.itype ==7) READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 363 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==5) READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 364 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==6) READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 366 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==100) READ(nfnmin,*) mat(i)%coeff(22:27,1)` |
| 367 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(1:2,1)` |
| 368 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(1,2)` |
| 369 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(3:4,1)` |
| 370 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(2,2)` |
| 371 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(5:6,1)` |
| 372 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(3,2)` |
| 373 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%strength(1:3,3)` |
| 380 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) s_sup,  mat(i)%coeff(1,1),mat(i)%coeff(13:14,1)` |
| 382 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(1,1),mat(i)%coeff(13:14,1)` |
| 387 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(2,1),mat(i)%coeff(15:16,1)` |
| 391 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,'(A80)') all_string` |
| 403 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(3,1)` |
| 404 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(4,1),mat(i)%coeff(17:19,1)` |
| 408 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → case(103,104,106) | `READ(nfnmin,*) mat(i)%coeff(5,1),                              mat(i)%coeff(17:19,2)` |
| 412 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → case default | `READ(nfnmin,*) mat(i)%coeff(5,1)` |
| 416 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(6,1)` |
| 420 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*)  eblock, mat(i)%coeff(7,1)` |
| 421 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 422 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) s_sup,mat(i)%coeff(9,1),mat(i)%coeff(20:21,1)` |
| 433 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(7,1)` |
| 434 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 435 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(9,1),mat(i)%coeff(20:21,1)` |
| 438 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(10,1)` |
| 439 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(11,1)` |
| 440 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==1.or.itype ==7.or.itype ==101.or.                      itype ==102.or.itype ==105.or.itype ==103.or.                     itype ==104.or.itype ==106)                                       READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 444 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==5) READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 445 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==6) READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 446 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `IF(itype ==100) READ(nfnmin,*) mat(i)%coeff(22:27,1)` |
| 451 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,'(A80)') all_string` |
| 455 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) mat(i)%coeff(1:2,2),mat(i)%coeff(3,2)` |
| 478 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) s_sup` |
| 486 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,*) eblock` |
| 492 | CASE (1,100,5,6,7,101,102,105, 103,104,106) | `READ(nfnmin,'(A80)') all_string` |
| 514 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE(1) | `READ( nfnmin,*) mat(i)%stat(istat)%param(1),mat(i)%stat(istat)%coeff(1:2,1)` |
| 523 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE(1) | `READ( nfnmin,*) mat(i)%stat(istat)%attrib(1:mat(i)%stat(istat)%param(1),1)` |
| 531 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE(1) | `READ(nfnmin,*) eblock` |
| 534 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE(1) | `READ(nfnmin,*) eblock, mat(i)%stat(istat)%param(3)` |
| 557 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE(2) | `READ( nfnmin,*) mat(i)%stat(istat)%param(1),mat(i)%stat(istat)%file_name` |
| 564 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE(2) | `READ( nfnmin,*) mat(i)%stat(istat)%attrib(1:mat(i)%stat(istat)%param(1),1)` |
| 569 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE (3) | `READ(nfnmin,'(A80)') all_string` |
| 619 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE (3) | `READ( nfnmin,*) mat(i)%stat(istat)%param(1),mat(i)%stat(istat)%coeff(1:2,1)` |
| 628 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE (3) | `READ( nfnmin,*) mat(i)%stat(istat)%attrib(1:mat(i)%stat(istat)%param(1),1)` |
| 636 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE (3) | `READ(nfnmin,*) eblock` |
| 639 | CASE (1,100,5,6,7,101,102,105, 103,104,106) → CASE (3) | `READ(nfnmin,*) eblock, mat(i)%stat(istat)%param(3)` |
| 762 | CASE (10) | `READ(nfnmin,*) mat(i)%coeff(1:3,1)` |
| 763 | CASE (10) | `READ(nfnmin,*) mat(i)%coeff(4:6,1)` |
| 791 | CASE (12) | `READ(nfnmin,*) mat(i)%coeff(1:2,1)` |
| 794 | CASE (12) | `READ(nfnmin,'(A80)') all_string` |
| 804 | CASE (12) | `READ(nfnmin,*) mat(i)%coeff(3:5,1)` |
| 805 | CASE (12) | `READ(nfnmin,*) mat(i)%coeff(6:7,1)` |
| 810 | CASE (12) | `READ(nfnmin,*) s_sup` |
| 815 | CASE (12) | `READ(nfnmin,*) s_sup, mat(i)%coeff(8,1)` |
| 820 | CASE (12) | `READ(nfnmin,*) s_sup` |
| 823 | CASE (12) | `READ(nfnmin,*) s_sup, mat(i)%coeff(9,1)` |
| 831 | CASE (12) | `READ(nfnmin,'(A80)') all_string` |
| 835 | CASE (12) | `READ(nfnmin,*)mat(i)%strength(4:7,2)` |
| 836 | CASE (12) | `READ(nfnmin,*)mat(i)%strength(8,2)` |
| 850 | CASE (12) | `READ(nfnmin,'(A80)') all_string` |
| 854 | CASE (12) | `READ(nfnmin,*)mat(i)%strength(2:3,2),mat(i)%strength(11,2)` |
| 898 | CASE (15) | `READ(nfnmin,*) mat(i)%coeff(1:3,1)` |
| 899 | CASE (15) | `READ(nfnmin,*) mat(i)%coeff(4:5,1)` |
| 900 | CASE (15) | `READ(nfnmin,*) mat(i)%param(1)` |
| 901 | CASE (15) | `READ(nfnmin,*) mat(i)%param(2)` |
| 902 | CASE (15) | `READ(nfnmin,*) mat(i)%param(3)` |
| 927 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(1,1), mat(i)%coeff(13:14,1)` |
| 928 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(2,1), mat(i)%coeff(15:16,1)` |
| 929 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(3,1)` |
| 930 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(4,1), mat(i)%coeff(17:19,1)` |
| 931 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(5,1)` |
| 932 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(6,1)` |
| 933 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(7,1)` |
| 934 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 935 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(9,1), mat(i)%coeff(20:21,1)` |
| 936 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(10,1)` |
| 937 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(11,1)` |
| 938 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 941 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(1:6,2)` |
| 942 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(7:12,2)` |
| 943 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(13:18,2)` |
| 944 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(19:24,2)` |
| 945 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(25:30,2)` |
| 946 | CASE (2) | `READ(nfnmin,*) mat(i)%coeff(31:36,2)` |
| 980 | CASE (200) | `READ(nfnmin,*) UCStatus` |
| 981 | CASE (200) | `READ(nfnmin,*) mat(i)%UC_file` |
| 999 | CASE (200) | `READ(nfnmin,*) s_sup` |
| 1002 | CASE (200) | `READ(nfnmin,*) mat(i)%microT` |
| 1015 | CASE (200) | `READ(19,*)stmp` |
| 1016 | CASE (200) | `READ(19,*)NumPhases` |
| 1021 | CASE (200) | `READ(19,*)NUM(k)` |
| 1025 | CASE (200) | `READ(19,*)NumUCPoints` |
| 1034 | CASE (200) | `READ(19,*)mat(i)%UCphase(k)` |
| 1035 | CASE (200) | `READ(19,4013)ClusterList(k,1:NUM(k))` |
| 1061 | CASE (200) | `READ(19,*)stmp` |
| 1068 | CASE (200) | `READ(19,4011)mat(i)%coeff(p,1:6)` |
| 1071 | CASE (200) | `READ(19,4011)mat(i)%strength(1,1:6)` |
| 1072 | CASE (200) | `READ(19,4011)mat(i)%strength(2,1:6)` |
| 1073 | CASE (200) | `READ(19,4011)mat(i)%density(1)` |
| 1080 | CASE (200) | `READ(19,*)stmp` |
| 1087 | CASE (200) | `READ(19,4011)mat(i)%coeff(7*k+p,1:6)` |
| 1090 | CASE (200) | `READ(19,4011)mat(i)%strength(2+k,1:6)` |
| 1091 | CASE (200) | `READ(19,4011)mat(i)%density(k+1)` |
| 1099 | CASE (200) | `READ(19,*)stmp` |
| 1107 | CASE (200) | `READ(19,4012)mat(i)%UCcoordinate(pt,1:3),mat(i)%UCstrain(pt,1:6),mat(i)%UCcluster(pt)` |
| 1170 | CASE (210) | `READ(nfnmin,*) s_sup` |
| 1174 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(1,1), mat(i)%coeff(13:14,1)` |
| 1175 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(2,1), mat(i)%coeff(15:16,1)` |
| 1176 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(3,1)` |
| 1177 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(4,1), mat(i)%coeff(17:19,1)` |
| 1178 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(5,1)` |
| 1179 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(6,1)` |
| 1180 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(7,1)` |
| 1181 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 1182 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(9,1), mat(i)%coeff(20:21,1)` |
| 1183 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(10,1)` |
| 1184 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(11,1)` |
| 1185 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(22:27,1)` |
| 1191 | CASE (210) | `READ(nfnmin,*) mat(i)%strength(k,1:6)` |
| 1198 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(1,1), mat(i)%coeff(13:14,1)` |
| 1199 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(2,1), mat(i)%coeff(15:16,1)` |
| 1200 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(3,1)` |
| 1201 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(4,1), mat(i)%coeff(17:19,1)` |
| 1202 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(5,1)` |
| 1203 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(6,1)` |
| 1204 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(7,1)` |
| 1205 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 1206 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(9,1), mat(i)%coeff(20:21,1)` |
| 1207 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(10,1)` |
| 1208 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(11,1)` |
| 1210 | CASE (210) | `READ(nfnmin,*) mat(i)%coeff(22:27,1)` |
| 1221 | CASE (210) | `READ(nfnmin,*) s_sup` |
| 1229 | CASE (210) | `READ(nfnmin,*) eblock` |
| 1237 | CASE (210) | `READ( nfnmin,*) mat(i)%stat(istat)%TYPE` |
| 1246 | CASE (210) → CASE(1) | `READ( nfnmin,*) mat(i)%stat(istat)%param(1),mat(i)%stat(istat)%coeff(1:2,1)` |
| 1255 | CASE (210) → CASE(1) | `READ( nfnmin,*) mat(i)%stat(istat)%attrib(1:mat(i)%stat(istat)%param(1),1)` |
| 1263 | CASE (210) → CASE(1) | `READ(nfnmin,*) eblock` |
| 1266 | CASE (210) → CASE(1) | `READ(nfnmin,*) eblock,mat(i)%stat(istat)%param(3)` |
| 1342 | CASE (210) | `READ(nfnmin,*) UCStatus` |
| 1343 | CASE (210) | `READ(nfnmin,*) mat(i)%UC_file` |
| 1361 | CASE (210) | `READ(nfnmin,*) s_sup` |
| 1364 | CASE (210) | `READ(nfnmin,*) mat(i)%microT` |
| 1405 | CASE (210) | `READ(19,*)stmp` |
| 1420 | CASE (210) | `READ(19,*)mat(i)%UCstrain((0)*                                        mat(i)%param(5)+j,k),                                     mat(i)%UCstrain((1)*                                      mat(i)%param(5)+j,k),                                     mat(i)%UCstrain((2)*                                      mat(i)%param(5)+j,k),                                     mat(i)%UCstrain((3)*                                      mat(i)%param(5)+j,k),                                     mat(i)%UCstrain((4)*                                      mat(i)%param(5)+j,k),                                     mat(i)%UCstrain((5)*                                      mat(i)%param(5)+j,k)` |
| 1448 | CASE (210) | `READ(19,*)stmp` |
| 1463 | CASE (210) | `READ(19,*)mat(i)%UCstrain(6*mat(i)%param(5)+j,k)` |
| 1488 | CASE (300) | `READ(nfnmin,*) N` |
| 1497 | CASE (300) | `READ(nfnmin,*) mat(i)%param(j), mat(i)%coeff(j-1,1)` |
| 1506 | CASE (300) | `READ(nfnmin,*) mat(i)%volfrac(1)` |
| 1516 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(1,1), mat(i)%coeff(13:14,1)` |
| 1517 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(2,1), mat(i)%coeff(15:16,1)` |
| 1518 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(3,1)` |
| 1519 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(4,1), mat(i)%coeff(17:19,1)` |
| 1520 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(5,1)` |
| 1521 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(6,1)` |
| 1522 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(7,1)` |
| 1523 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(8,1)` |
| 1524 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(9,1), mat(i)%coeff(20:21,1)` |
| 1525 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(10,1)` |
| 1526 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(11,1)` |
| 1527 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(12,1)` |
| 1530 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(1:6,2)` |
| 1531 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(7:12,2)` |
| 1532 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(13:18,2)` |
| 1533 | CASE (3) | `READ(nfnmin,*) mat(i)%coeff(19:21,2)` |
| 1568 | CASE (11) | `READ(nfnmin,*) mat(i)%param(1:ncoeff),mat(i)%coeff(1:ncoeff,1)` |
| 1589 | CASE (4) | `READ(nfnmin,*) mat(i)%select(1,1), mat(i)%coeff(1:2,1)` |
| 1590 | CASE (4) | `READ(nfnmin,*) mat(i)%select(2,1), mat(i)%coeff(3:4,1)` |
| 1591 | CASE (4) | `READ(nfnmin,*) mat(i)%select(3,1)` |
| 1592 | CASE (4) | `READ(nfnmin,*) mat(i)%select(4,1), mat(i)%coeff(5:7,1)` |
| 1593 | CASE (4) | `READ(nfnmin,*) mat(i)%select(5,1)` |
| 1594 | CASE (4) | `READ(nfnmin,*) mat(i)%select(6,1)` |
| 1595 | CASE (4) | `READ(nfnmin,*) mat(i)%select(7,1)` |
| 1596 | CASE (4) | `READ(nfnmin,*) mat(i)%select(8,1)` |
| 1597 | CASE (4) | `READ(nfnmin,*) mat(i)%select(9,1), mat(i)%coeff(8:9,1)` |
| 1598 | CASE (4) | `READ(nfnmin,*) mat(i)%select(10,1)` |
| 1599 | CASE (4) | `READ(nfnmin,*) mat(i)%select(11,1)` |
| 1600 | CASE (4) | `READ(nfnmin,*) mat(i)%select(12,1)` |
| 1635 | CASE (40) | `READ(nfnmin,'(A80)') all_string` |
| 1673 | CASE (40) | `READ(nfnmin,*) mat(i)%coeff(1:3,1)` |
| 1696 | CASE (41) | `READ(nfnmin,*) mat(i)%select(1:4,1)` |
| 1698 | CASE (41) | `READ(nfnmin,*) mat(i)%coeff(1:3,1)` |
| 1726 | CASE (50) | `read(nfnmin,'(a)') line` |
| 1746 | CASE (500) | `READ(nfnmin,*) mat(i)%attrib(1,1), mat(i)%select(1,1)` |
| 1752 | CASE (500) | `READ(nfnmin,*) mat(i)%param(k), mat(i)%coeff(k,1)` |
| 1771 | case(800) | `READ(nfnmin,*) approx_id` |
| 1772 | case(800) | `READ(nfnmin,*) filename` |
| 1790 | case(800) | `read(nfnmin, *) (mat(i)%coeff(k,1), k=1, ncoeff)` |
| 1816 | case(800) | `read(800, *) gg,pp,(mat(i)%compro(k,jj,ii), ii=1,28)` |
| 1894 | — | `READ(nfnmin,*) eblock` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 151 | `case('type')` |
| 154 | `case('mise','50  ')` |
| 157 | `case('name')` |
| 168 | `CASE (1, 100)` |
| 171 | `CASE (10)` |
| 173 | `CASE (12)` |
| 175 | `CASE (15)` |
| 177 | `CASE (2)` |
| 179 | `CASE (200)` |
| 181 | `CASE (210)` |
| 183 | `CASE (300)` |
| 185 | `CASE (500)` |
| 188 | `CASE (3)` |
| 190 | `CASE (11)` |
| 192 | `CASE (4)` |
| 194 | `CASE (5)` |
| 196 | `CASE (6)` |
| 199 | `CASE (7)` |
| 203 | `CASE (40)` |
| 205 | `CASE (41)` |
| 207 | `case (50)` |
| 210 | `CASE(101, 102)` |
| 212 | `CASE(103)` |
| 214 | `CASE(104)` |
| 216 | `CASE(105)` |
| 218 | `CASE(106)` |
| 220 | `CASE(800)` |
| 222 | `CASE(999)` |
| 224 | `CASE(998)` |
| 227 | `CASE DEFAULT` |
| 242 | `CASE(999)` |
| 261 | `CASE(998)` |
| 284 | `CASE (1,100,5,6,7,101,102,105, 103,104,106)` |
| 313 | `CASE( "*fibe")` |
| 318 | `CASE( "*cfv_")` |
| 322 | `CASE( "*shea")` |
| 326 | `CASE( "*tens")` |
| 330 | `CASE( "*bimo")` |
| 337 | `CASE DEFAULT` |
| 407 | `case(103,104,106)` |
| 411 | `case default` |
| 512 | `CASE(1)` |
| 555 | `CASE(2)` |
| 566 | `CASE (3)` |
| 575 | `CASE("#AP")` |
| 578 | `CASE("#SE")` |
| 581 | `CASE("COOR")` |
| 595 | `CASE("ELEM")` |
| 597 | `CASE("FILE")` |
| 611 | `CASE DEFAULT` |
| 662 | `CASE DEFAULT` |
| 731 | `CASE(1)` |
| 733 | `CASE(2)` |
| 735 | `CASE(3)` |
| 757 | `CASE (10)` |
| 781 | `CASE (12)` |
| 891 | `CASE (15)` |
| 921 | `CASE (2)` |
| 977 | `CASE (200)` |
| 1153 | `CASE (210)` |
| 1244 | `CASE(1)` |
| 1287 | `CASE DEFAULT` |
| 1482 | `CASE (300)` |
| 1510 | `CASE (3)` |
| 1561 | `CASE (11)` |
| 1582 | `CASE (4)` |
| 1625 | `CASE (40)` |
| 1653 | `Case('E')` |
| 1657 | `Case('G')` |
| 1661 | `Case('U')` |
| 1665 | `Case('ALF')` |
| 1688 | `CASE (41)` |
| 1715 | `CASE (50)` |
| 1739 | `CASE (500)` |
| 1768 | `case(800)` |