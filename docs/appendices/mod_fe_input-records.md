# Parser records: `source/libbsam/mod_fe_input.f90`

[Input grammar](../reference/input-format.md) · [Parser record index](parser-records.md)

This is a lexical audit of current source, complementing the prose argument tables. A `READ` of `nfnmin` consumes the solver input stream; a `READ` of a string/list is a second-stage conversion; other units may be included mesh or result files. Loops repeat records. CASE conditions are lexical nesting, not a proof of runtime reachability. Commented statements are excluded.

| Source line | Enclosing CASE branches | READ statement / conversion |
|---|---|---|
| 221 | — | `read(iUnit,'(a240)') thisline` |
| 305 | case ('*NGEN') → case ('BIA') | `read(firstword%val,*) dopt1` |
| 575 | case ('*FIEL') → case ('VAR') | `read(firstword%val,*) nField` |
| 601 | case ('*SELE') → case ('ID') | `read(firstword%val(1:20),*) iopt1` |
| 1031 | case ('*SECT') → case ('LAY') | `read(option,*) iopt1` |
| 1082 | case ('*CRAC') → case ('K DEF') → case ('TYP') | `read(thisline,'(A5)') option` |
| 1106 | case ('*CRAC') → case ('K FUN') → case ('TYP') | `read(thisline,'(A5)') option` |
| 1123 | case ('*CRAC') → case ('K FUN') | `read(iUnit,'(a240)') thisline` |
| 1144 | case ('*TRAN') → case ('FLA') | `read(firstword%val,*) dopt1` |
| 1164 | case ("") | `read(iUnit,'(a240)') thisline` |
| 1185 | — | `read(kUnit,'(a240)') thisline` |
| 1457 | — | `read(iUnit,'(a240)') thisline` |
| 1459 | — | `read(iUnit,'(a240)') thisline` |
| 1466 | case (0,1) | `read(thisline,*,err=101,end=102) x1,y1,z1,x2,y2,z2` |
| 1482 | case (2) | `read(thisline,*,err=101,end=102) x1,y1,z1,x2,y2,z2,dist` |
| 1499 | case (3) | `read(thisline,*,err=101,end=102) dist` |
| 1515 | — | `read(iUnit,'(a240)',err=101,end=102) thisline` |
| 1540 | — | `read(iUnit,'(a240)',err=101,end=102) thisline` |
| 1568 | — | `read(iUnit,'(a240)') thisline` |
| 1570 | — | `read(iUnit,'(a240)') thisline` |
| 1573 | — | `read(thisline,*) nnodes, nelems, nsel, nsect` |
| 1577 | — | `read(iUnit,'(a240)') thisline` |
| 1600 | — | `read(iUnit,'(a240)') thisline` |
| 1602 | — | `read(iUnit,'(a240)') thisline` |
| 1605 | — | `read(thisline,*) cluster_name` |
| 1621 | — | `read(iUnit,'(a240)') thisline` |
| 1637 | — | `read(iUnit,'(a240)') thisline` |
| 1639 | — | `read(iUnit,'(a240)') thisline` |
| 1642 | — | `read(thisline,*) cl_type` |
| 1644 | — | `read(iUnit,'(a240)') thisline` |
| 1660 | — | `read(iUnit,'(a240)') thisline` |
| 1662 | — | `read(iUnit,'(a240)') thisline` |
| 1665 | — | `read(thisline,*) cl_model` |
| 1667 | — | `read(iUnit,'(a240)') thisline` |
| 1683 | — | `read(iUnit,'(a240)') thisline` |
| 1685 | — | `read(iUnit,'(a240)') thisline` |
| 1688 | — | `read(thisline,*) cl_const` |
| 1690 | — | `read(iUnit,'(a240)') thisline` |
| 1720 | — | `read(iUnit,'(a240)',err=701,end=700) thisline` |
| 1727 | — | `read(thisline,*,err=702,end=800) iNode, X, Y, Z` |
| 1775 | — | `read(iUnit,'(a240)',err=703,end=704) thisline` |
| 1857 | — | `read(iUnit,'(a240)',err=711,end=710) thisline` |
| 1861 | — | `read(iUnit,'(a240)',err=714,end=719) thisline` |
| 1864 | — | `read(thisline,*) cent(1),cent(2),cent(3)` |
| 1868 | — | `read(iUnit,*) jnode1,jnode2,jinc` |
| 1956 | — | `read(iUnit,'(a240)',err=714,end=719) thisline` |
| 1990 | — | `read(thisline,*) jinc` |
| 2049 | — | `read(label1,*,err=711) jnode1` |
| 2050 | — | `read(label2,*,err=712) jnode2` |
| 2051 | — | `read(thisline,*,err=713) jinc` |
| 2101 | — | `read(iUnit,'(a240)',err=714,end=719) thisline` |
| 2167 | — | `read(iUnit,'(a240)',err=711,end=710) thisline` |
| 2177 | — | `read(labels(2),*) ncopies` |
| 2178 | — | `read(labels(3),*) noffset` |
| 2179 | — | `read(labels(4),*) shift(1)` |
| 2180 | — | `read(labels(5),*) shift(2)` |
| 2181 | — | `read(thisline,*) shift(3)` |
| 2232 | — | `read(iUnit,'(a240)',err=714,end=719) thisline` |
| 2304 | — | `read(iUnit,'(a240)',err=801,end=800) thisline` |
| 2309 | — | `read(thisline,*,err=802) iElem,(NodeList(j),j=1,cntNodes)` |
| 2333 | — | `read(iUnit,'(a240)',err=803,end=804) thisline` |
| 2400 | — | `read(iUnit,'(a240)',err=811,end=810) thisline` |
| 2405 | — | `read(thisline,*,err=812) ielem, nrows, ncols, nlays, irow, jcol, klay` |
| 2450 | — | `read(iUnit,'(a240)',err=813,end=814) thisline` |
| 2505 | — | `read(iUnit,'(a240)',err=901,end=900) thisline` |
| 2522 | — | `read(thisline,*,err=902) iLabel1, iLabel2, iSkip` |
| 2530 | — | `read(thisline,*,err=902) xmin,ymin,zmin,xmax,ymax,zmax` |
| 2558 | — | `read(iUnit,'(a240)',err=903,end=904) thisline` |
| 2604 | — | `read(iUnit,'(a240)',err=891,end=890) thisline` |
| 2618 | — | `read(thisline,*,err=892) iLabel1, iLabel2, iSkip` |
| 2630 | — | `read(iUnit,'(a240)',err=893,end=894) thisline` |
| 2690 | — | `read(iUnit,'(a240)',err=911,end=910) thisline` |
| 2700 | — | `read(label2,*) idof1` |
| 2701 | — | `read(label3,*) idof2` |
| 2702 | — | `read(thisline,*) val` |
| 2726 | — | `read(label1,*) nodelabel` |
| 2747 | — | `read(iUnit,'(a240)',err=913,end=914) thisline` |
| 2757 | — | `read(thisline,*) nodelabel, ux, uy, uz` |
| 2776 | — | `read(iUnit,'(a240)',err=913,end=914) thisline` |
| 2790 | — | `read(label2,*) idof1` |
| 2791 | — | `read(label3,*) idof2` |
| 2796 | — | `read(label2,*) n` |
| 2811 | — | `read(label2,*) val` |
| 2815 | — | `read(thisline,*) val` |
| 2837 | — | `read(label1,*) nodelabel` |
| 2856 | — | `read(iUnit,'(a240)',err=913,end=914) thisline` |
| 2911 | — | `read(iUnit,'(a240)',err=921,end=920) thisline` |
| 2919 | — | `read(label2,*) idof1` |
| 2920 | — | `read(thisline,*) val` |
| 2937 | — | `read(label1,*) nodelabel` |
| 2954 | — | `read(iUnit,'(a240)',err=923,end=924) thisline` |
| 3007 | — | `read(iUnit,'(a240)',err=931,end=930) thisline` |
| 3016 | — | `read(label2,*) val(i)` |
| 3019 | — | `read(thisline,*) val(nField)` |
| 3040 | — | `read(label1,*) nodelabel` |
| 3061 | — | `read(iUnit,'(a240)',err=933,end=934) thisline` |
| 3133 | case ('PLA') | `read(thisline,*) (pnt(i),i=1,3),(norm(j),j=1,3)` |
| 3139 | case ('PLA') | `read(iUnit,'(a240)',err=943,end=944) thisline` |
| 3164 | case ('CYL') | `read(thisline,*) (pnt(i),i=1,3),(norm(j),j=1,3), rad` |
| 3170 | case ('CYL') | `read(iUnit,'(a240)',err=943,end=944) thisline` |
| 3229 | — | `read(iUnit,'(a240)',err=951,end=950) thisline` |
| 3266 | — | `read(label1,*) node_label` |
| 3300 | — | `read(label1,*) elem_label` |
| 3320 | — | `read(iUnit,'(a240)',err=953,end=954) thisline` |
| 3373 | — | `read(iUnit,'(a240)',err=102,end=101) thisline` |
| 3378 | — | `read(thisline,*,err=103,end=101) shiftx,shifty,shiftz` |
| 3407 | — | `read(iUnit,'(a240)',err=104,end=101) thisline` |
| 3412 | — | `read(iUnit,'(a240)',err=105,end=101) thisline` |
| 3454 | — | `read(iUnit,'(a240)',err=102,end=101) thisline` |
| 3459 | — | `read(thisline,*,err=103,end=101) tol_value` |
| 3477 | — | `read(iUnit,'(a240)',err=104,end=101) thisline` |
| 3482 | — | `read(iUnit,'(a240)',err=105,end=101) thisline` |
| 3533 | — | `read(iUnit,'(a240)',err=102,end=101) thisline` |
| 3538 | — | `read(thisline,*,err=103,end=101) scalex,scaley,scalez` |
| 3571 | — | `read(iUnit,'(a240)',err=104,end=101) thisline` |
| 3576 | — | `read(iUnit,'(a240)',err=105,end=101) thisline` |
| 3677 | — | `read(iUnit,'(a240)',err=105,end=101) nextline` |
| 3715 | — | `read(iUnit,'(a240)',err=891,end=890) thisline` |
| 3719 | — | `read(thisline,*,err =891) elemlabel,nint` |
| 3724 | — | `read(iUnit,'(a240)',err=893,end=894) thisline` |
| 3726 | — | `read(thisline,*,err=892) p1, p2, p3, gwt` |
| 3732 | — | `read(iUnit,'(a240)',err=893,end=894) thisline` |
| 3790 | — | `read(iUnit,'(a240)',end=900) thisline` |
| 3796 | — | `read(thisline,*) x1, x2, x3, y1, y2, y3, fv` |
| 3829 | — | `read(label1,*) nodelabel` |
| 3848 | — | `read(iUnit,'(a240)',end = 900) thisline` |
| 3897 | — | `read(iUnit,'(a240)',end=900) thisline` |
| 3903 | — | `read(thisline,*) x1, x2, x3, y1, y2, y3, fv` |
| 3964 | — | `read(label1,*) elemlabel` |
| 3984 | — | `read(iUnit,'(a240)',end = 900) thisline` |
| 4033 | — | `read(iUnit,'(a240)',err=102,end=101) thisline` |
| 4049 | — | `read(thisline,*,err=103) dthick, imat` |
| 4055 | — | `read(iUnit,'(a240)',err=105,end=101) thisline` |
| 4128 | — | `read(iUnit,'(a240)',err=102,end=101) thisline` |
| 4168 | — | `read(iUnit,'(a240)',err=102,end=101) thisline` |
| 4763 | — | `read(dataline(1:comma_index-1),*,err=101) parselist` |
| 4779 | case (1) → case (48:57) | `read(c1,*) parselist` |
| 4784 | case default | `read(dataline,*) parselist` |
| 4972 | case ('VAL') | `read(firstword%val,*) dopt1` |
| 4991 | — | `read(iunit,'(a240)',end=900) nextline` |
| 5051 | — | `read(iunit,'(a240)',end=900) nextline` |
| 5163 | — | `read(iunit,*) X1,Y1,Z1,X2,Y2,Z2` |
| 5187 | — | `read(iunit,*) X1,Y1,Z1,RAD` |
| 5203 | — | `read(iunit,*) X1,Y1,Z1,X2,Y2,Z2,RAD` |
| 5221 | — | `read(iunit,'(a240)',end=900) nextline` |

## Dispatch branches

These selectors include internal and unsupported legacy branches; consult the prose reference for active gates.

| Source line | Branch |
|---|---|
| 235 | `case('*TYPE')` |
| 242 | `case ('*DIME')` |
| 253 | `case ('*NAME')` |
| 255 | `case ('*CONS')` |
| 258 | `case ('*NODE')` |
| 268 | `case ('NSE')` |
| 270 | `case default` |
| 293 | `case ('*NGEN')` |
| 302 | `case ('NSE')` |
| 304 | `case ('BIA')` |
| 306 | `case ('ARC')` |
| 308 | `case default` |
| 331 | `case ('*NCOP')` |
| 340 | `case ('NSE')` |
| 342 | `case default` |
| 365 | `case ('*ELEM')` |
| 372 | `case ('TYP')` |
| 380 | `case ('ELS')` |
| 382 | `case default` |
| 400 | `case ('*ELGE')` |
| 407 | `case ('TYP')` |
| 410 | `case default` |
| 421 | `case ('*NSET')` |
| 446 | `case ('GEN')` |
| 453 | `case ('BOX')` |
| 460 | `case ('NSE')` |
| 462 | `case default` |
| 483 | `case ('*ELSE')` |
| 494 | `case ('GEN')` |
| 496 | `case ('ELS')` |
| 498 | `case default` |
| 520 | `case ('*BOUN')` |
| 531 | `case ('FOR')` |
| 533 | `case default` |
| 544 | `case ('')` |
| 546 | `case ('ABAQ')` |
| 548 | `case ('LIST')` |
| 550 | `case ('POLY')` |
| 552 | `case default` |
| 561 | `case ('*LOAD')` |
| 566 | `case ('*FIEL')` |
| 574 | `case ('VAR')` |
| 576 | `case default` |
| 588 | `case ('*SELE')` |
| 600 | `case ('ID')` |
| 602 | `case ('TY')` |
| 604 | `case ('NODE')` |
| 606 | `case ('ELEM')` |
| 608 | `case default` |
| 611 | `case default` |
| 659 | `case ('*TOLE')` |
| 672 | `case ('TY')` |
| 674 | `case ('PTOL')` |
| 676 | `case ('ITOL')` |
| 678 | `case ('FTOL')` |
| 680 | `case ('OTOL')` |
| 682 | `case default` |
| 688 | `case default` |
| 699 | `case ('*INTE')` |
| 703 | `case ('*ORIE')` |
| 717 | `case ('*BUIL')` |
| 721 | `case ('*STOP')` |
| 743 | `case ('*INCL')` |
| 752 | `case ('FIL')` |
| 769 | `case ('*SHIF')` |
| 779 | `case ('ALL')` |
| 787 | `case ('NSE')` |
| 796 | `case default` |
| 822 | `case ('*SCAL')` |
| 832 | `case ('ALL')` |
| 840 | `case ('NSE')` |
| 849 | `case default` |
| 875 | `case ('*EXCL')` |
| 884 | `case ('BOX')` |
| 892 | `case ('PLA')` |
| 900 | `case ('INS')` |
| 913 | `case ('OUT')` |
| 926 | `case ('PRE')` |
| 939 | `case default` |
| 966 | `case ('*FLIP')` |
| 973 | `case ('TYP')` |
| 976 | `case ('XY')` |
| 979 | `case ('YX')` |
| 982 | `case ('XZ')` |
| 985 | `case ('ZX')` |
| 988 | `case ('YZ')` |
| 991 | `case ('ZY')` |
| 994 | `case default` |
| 1001 | `case default` |
| 1011 | `case ('*SPAC')` |
| 1015 | `case ('*SECT')` |
| 1026 | `case ('ELS')` |
| 1029 | `case ('LAY')` |
| 1032 | `case ('CON')` |
| 1034 | `case default` |
| 1067 | `case ('*CRAC')` |
| 1071 | `case ('K DEF')` |
| 1081 | `case ('TYP')` |
| 1089 | `case ('K REG')` |
| 1091 | `case ('K SPA')` |
| 1093 | `case ('K INI')` |
| 1095 | `case ('K FUN')` |
| 1105 | `case ('TYP')` |
| 1128 | `case ('*TRAN')` |
| 1140 | `case ('INE')` |
| 1142 | `case ('FLA')` |
| 1145 | `case default` |
| 1162 | `case ("")` |
| 1166 | `case default` |
| 1353 | `case ('BOX')` |
| 1389 | `case ('PLANE')` |
| 1423 | `case ('PREVIOUS')` |
| 1427 | `case default` |
| 1463 | `case (0,1)` |
| 1479 | `case (2)` |
| 1496 | `case (3)` |
| 1502 | `case default` |
| 1509 | `case(0,1)` |
| 1511 | `case(2)` |
| 3112 | `case ('PLA')` |
| 3143 | `case ('CYL')` |
| 3174 | `case default` |
| 3462 | `case (0)` |
| 3464 | `case (1)` |
| 3466 | `case (2)` |
| 3468 | `case (3)` |
| 3470 | `case default` |
| 3625 | `case(1)` |
| 3633 | `case(2)` |
| 3641 | `case(3)` |
| 3649 | `case(4)` |
| 3657 | `case(5)` |
| 3665 | `case(6)` |
| 4346 | `case (0)` |
| 4347 | `case (3)` |
| 4355 | `case default` |
| 4772 | `case (0)` |
| 4774 | `case (1)` |
| 4778 | `case (48:57)` |
| 4780 | `case default` |
| 4783 | `case default` |
| 4969 | `case ('STR')` |
| 4971 | `case ('VAL')` |
| 4980 | `case ('REL')` |
| 4982 | `case default` |
| 5025 | `case ('LOC')` |
| 5029 | `case ('INT')` |
| 5031 | `case ('NOD')` |
| 5033 | `case ('CEN')` |
| 5035 | `case default` |
| 5042 | `case default` |
| 5104 | `case ('REP')` |
| 5106 | `case ('ADD')` |
| 5108 | `case ('REM')` |
| 5110 | `case ('ELS')` |
| 5120 | `case ('COO')` |
| 5122 | `case ('BOX')` |
| 5124 | `case ('SPH')` |
| 5126 | `case ('CYL')` |
| 5128 | `case default` |