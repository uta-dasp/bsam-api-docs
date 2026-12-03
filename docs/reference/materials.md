# Materials and constitutive laws

[Documentation home](../../README.md) · [Failure and cracks](failure-and-cracks.md) · [Functions and tables](functions-and-tables.md)

This page documents the BSAM solver input interface implemented by `MAT_INI` and `CON_INI`. A material stores properties; a constitutive entry associates a material, failure criterion, and orientation with a model region. Both collections use encounter order as their integer ID. A material type number is a model selector, not an ID.

Evidence: `source/libbsam/mat_ini.f90:129–284`, `con_ini.f90:51–109`, in the BSAM source snapshot identified in this repository. The local *BSAM 2020 User Manual v004*, sections MATERIALS and CONSTITUTIVE, supplies engineering terminology. Active source takes precedence where those descriptions differ.

## Units and conventions

BSAM expects a consistent unit system; these records do not declare or convert units. For a force–length system, elastic moduli and strengths have force/length², fracture energies have force/length, cohesive penalty stiffness has force/length³, and separation has length. Poisson ratios, damage fractions, and curve shape ratios are dimensionless. Thermal coefficients use inverse temperature difference. Use positive tensile and compressive strength magnitudes unless the chosen law explicitly says otherwise. Material directions 1, 2, and 3 usually denote fiber, transverse, and thickness directions.

The field called `rho` or `density` is overloaded: current fiber CDM paths use it as ply/element thickness. `MAT_STIFFNESS` at `mat_stiffness.f90:1206,1417,1605` and `MAT_STRNG` at `mat_strng.f90:158,248` substantiate this. Do not assume that every material's historical density slot denotes mass density.

## MATERIALS collection

```text
MATERIALS
<material type>
<records for this type>
<next material type>
<records for that type>
END MATERIALS
```

The numeric/positional types finish when their required records and recognized trailing options finish. Types 998, 999, and 50 have an additional `*end` terminating each material's keyword body. `END MATERIALS` terminates the collection. `MAT_INI` reads a three-character end token between entries; preserve the documented terminator spelling and avoid empty/incomplete entries.

### Type index

| Selector | Model | Detailed input below |
|---|---|---|
| 1 | Linear orthotropic | Twelve-record orthotropic family |
| 100 | Orthotropic with six prescribed nonmechanical strain components | Orthotropic family, special final record |
| 5 | Orthotropic with stress limit | Orthotropic family |
| 6 | Orthotropic with GDM damage | Orthotropic family |
| 7 | Orthotropic adhesive | Orthotropic family |
| 101, 102 | Orthotropic fiber CDM variants | Orthotropic family and CDM options |
| 103 | Orthotropic compression CDM | Orthotropic family and compression energy record |
| 104 | Orthotropic/isotropic maximum-stress CDM variant | Same extended family |
| 105 | Orthotropic with nonlinear shear | Function IDs replace two shear moduli |
| 106 | Criterion-based fiber CDM | Same extended family |
| 10 | Linear isotropic | Two records |
| 12 | Legacy cohesive/interface material | Three records and optional fatigue/contact data |
| 15 | Interface with user-function compliance | Five records |
| 2 | Full 36-entry anisotropic stiffness | Orthotropic-like metadata, then 6×6 matrix |
| 3 | Symmetric 21-entry anisotropic stiffness | Orthotropic-like metadata, then triangular matrix |
| 11 | Combination of two anisotropic materials | IDs and fractions |
| 4 | Orthotropic properties defined by numbered user functions | Twelve function-ID records |
| 40 | Variable isotropic moduli | Function-selection record and strengths |
| 41 | Two variable secant isotropic moduli | Four function IDs and strengths |
| 50 | J2 plasticity with isotropic/kinematic hardening | Keyword material body |
| 200 | Heterogeneous unit-cell material | Unit-cell execution flag and file |
| 210 | Boeing heterogeneous unit-cell material | Metadata, optional statistics, unit-cell file |
| 300 | Interpolation among heterogeneous materials | IDs, volume fractions, default fraction |
| 500 | Viscoelastic series | Branch count, shift-function ID, material/time pairs |
| 800 | COMPRO import | Cluster, file, six strengths |
| 998 | Named/variable cohesive properties | Interface keyword material |
| 999 | Named/variable bulk properties | Bulk keyword material |

These selectors come from `mat_ini.f90:167–232`. Acceptance by the initializer establishes that a parser branch exists; it does not establish that every element, solver, or failure-law combination supports that model.

## Orthotropic family: 1, 100, 5, 6, 7, 101–106

The ordinary layout is twelve separate list-directed records. Keep one row per record even when a row contains only one scalar. A Fortran `READ` starts a new record; combining successive scalar rows changes what the parser consumes.

| Record | Values, in order | Interpretation |
|---|---|---|
| 1 | `E11 Xt Xc` | Fiber modulus, tensile strength, compressive strength |
| 2 | `E22 Yt Yc [MAX_ANGLE=value]` | Transverse modulus and strengths; optional fracture-plane search limit, default 53 degrees in this branch |
| 3 | `E33` | Thickness modulus |
| 4 | `nu13 p17 p18 p19` | Poisson ratio and three legacy energy/CDM slots |
| 5 | `nu23` | For 103, 104, 106: `nu23 Gxc Fxc Fgc` |
| 6 | `nu12` | In-plane Poisson ratio |
| 7 | `G13` | Replaced by `uf= function_id` for type 105 or `*shear` option |
| 8 | `G23` | Transverse shear modulus |
| 9 | `G12 S S13` | In-plane shear modulus and in-plane/transverse shear strengths; function variant starts `uf= function_id S S13` |
| 10 | `rho_or_thickness` | Historical density slot; CDM uses ply/element thickness |
| 11 | `alpha11` | Longitudinal thermal expansion coefficient |
| 12 | `alpha22` | Transverse and thickness thermal expansion; type 100 instead reads six nonmechanical strain components |

Evidence: `mat_ini.f90:376–446`. In ordinary type-1 examples the three slots on record 4 are labeled `GIc GIIc GIIIc`; CDM paths interpret them as `Gxt Fxt Fgt`. Match the selected material law. A name printed in an old example cannot change how a downstream law uses a slot. `MAT_STRNG`, `mat_strng.f90:246–247`, explicitly transfers those slots into tensile/compressive fiber CDM arrays.

`Gxt` and `Gxc` describe the area under fiber failure traction–separation curves; `Fxt`, `Fxc`, `Fgt`, and `Fgc` are curve shape ratios. They require calibration and a length measure for regularized softening. Their units and meaning differ from ordinary elastic coefficients even though they share a legacy numeric array.

### Leading orthotropic options

Insert recognized option records after the selector and before the twelve numeric records. The parser makes five option-probe passes and compares a five-character token; long customary spellings are recognized by their first five characters.

| Record | Meaning/default |
|---|---|
| `*fiber value` | Residual/cutoff parameter for fiber failure; ordinary legacy initialization sets its slot to 0 |
| `*cfv_initial` | Enables CFV-based initial damage flag |
| `*shear` | Interprets records 7 and 9 as numbered user-function references |
| `*tension` | Enables tensile function behavior; record 1 begins with a string token followed by the three numeric values |
| `*bimodular compression_modulus strain_threshold` | Assigns a second compressive modulus and transition strain |

Do not exceed the available option-probe passes. The implementation's nonlinear-shear check uses `.and.` when rejecting two malformed labels: it is weaker than checking both individually. Supply `uf=` on both records as intended.

### Separated strength form: `*strength`

After the leading options, `*strength` activates a second layout. First supply the elastic records `E11`, `E22`, `E33`, `nu13`, `nu23`, `nu12`, `G13`, `G23`, `G12`, `rho`, `alpha11`, and the branch-specific last thermal/nonmechanical record. Then supply seven records:

```text
Xt Xc
fiber_cutoff
Yt Yc
transverse_parameter
S S13
shear_parameter
GIc GIIc GIIIc
```

The three one-value records are stored in `strength(1:3,2)`; their historical names are less reliable than their storage and consumer. The separated form reads `alpha22` only for types 1, 5, 6, 7 and the six-component record for 100; unlike the ordinary form, its code does not consume an `alpha22` record for 101–106. This is an implementation difference, not a recommended way to omit needed properties. Evidence: `mat_ini.f90:346–373`.

### Trailing S–N and statistical data

The ordinary family optionally accepts a `*S-N ... [RRATIO=value]` marker after the final thermal/nonmechanical row, followed by `S1 S2 eta`. The leading numeric values on the marker are only used to recognize it; the three coefficients are read on the following row. `RRATIO` sets the material-specific stress ratio used by fatigue code. See [failure and cracks](failure-and-cracks.md) for static/fatigue associations.

Legacy `*statistical` data, if used, follow the material data and any S–N block. This parser accepts up to five statistical entries terminated by `*end`. The layouts are in [functions and tables](functions-and-tables.md#legacy-statistics-inside-materials).

### Syntax example: ordinary type 1

This is a material block fragment; no solver run is claimed.

```text
MATERIALS
1
150000 2000 1200
10000 60 200
10000
0.3 0.3 0.8 0.8
0.4
0.3
5000
3500
5000 80 80
0.125
0.0
2.5e-5
END MATERIALS
```

Here moduli/strengths can be interpreted in N/mm² and toughness in N/mm if all other input uses N and mm. The example's values are illustrative, not a material dataset.

## Isotropic material: type 10

```text
10
E nu alpha
Xt Xc S
```

`E` is Young's modulus, `nu` Poisson's ratio, `alpha` isotropic thermal expansion, and `Xt Xc S` are strength magnitudes. The parser reads exactly two records (`mat_ini.f90:757–764`). It does not read a separate density or toughness row. Elastic admissibility, for example `E>0` and `-1<nu<0.5` for stable isotropic elasticity, is a modeling requirement rather than a guarantee supplied by this parser.

## Legacy interface: type 12

```text
12
K tolerance [KNORMAL=value]
Yt Yc S
GIc GIIc
```

`K` is traction per displacement jump, not Young's modulus. `KNORMAL` optionally overrides the separate normal penalty coefficient; its unset sentinel is -1. `Yt`, `Yc`, and `S` are normal tensile, normal compressive, and shear strengths. Modes I and II supply the two energy values; historical output repeats mode II for mode III.

The second value is named displacement tolerance/compression increase in source; the newer manual calls its analogous interface input a stiffness reduction factor at full damage. These terms are not dimensionally interchangeable. Preserve a calibrated working model's convention and verify the specific cohesive law consumer before transferring values between implementations.

Optional trailing records are probed in five passes (`mat_ini.f90:808–866`):

| Option | Following data | Behavior |
|---|---|---|
| `*damage ...` | None consumed as a property | Marker is consumed; code says the damage option is no longer used |
| `*maxgap value` | Same record | Maximum contact gap, default `1e12` |
| `*friction value` | Same record | Friction coefficient, default 0 |
| `*Paris ... [RRATIO=value]` | `C1 M1 C2 M2`, then `eta2` on its own row | Mode I/II fatigue propagation coefficients/exponents and mixity |
| `*S-N ... [RRATIO=value]` | `S1 S2 eta1` | Fatigue initiation parameters and mixity |

The Paris read order follows the manual's coefficient/exponent interpretation and the legacy array slots. The named `Paris_law()` accessor uses a different return order, `(M1,M2,C1,C2,eta2)`; see the source API below.

## Function-defined legacy interface: type 15

Supply five records after the selector:

1. `K Xt Gc`: control penalty, strength, fracture energy.
2. `U1 U2`: lower linear-limit and upper zero-stiffness separation bounds.
3. Integer numbered user-function ID for mode I compliance.
4. Integer numbered user-function ID for mode II compliance.
5. Integer numbered user-function ID for the phase/mode mix function.

Evidence: `mat_ini.f90:891–902`. The diagnostic print mistakenly prints the strength slot for `Gc`; the third input value is still read and stored separately. Use actual input and consumer behavior when auditing a listing.

## Anisotropic and combined materials: 2, 3, 11

Types 2 and 3 first consume the same twelve metadata rows as the ordinary orthotropic layout, without its leading options. Elastic engineering constants in that preamble do not replace the explicitly supplied stiffness matrix. Thermal and strength slots remain relevant.

Type 2 then reads six rows of six values, storing the full matrix in row order. It does not enforce symmetry (`mat_ini.f90:921–946`).

Type 3 then reads 6, 6, 6, and 3 values. The actual mapping in `mat_stiffness.f90:591–605` is columnwise upper triangular:

```text
C11 C12 C22 C13 C23 C33
C14 C24 C34 C44 C15 C25
C35 C45 C55 C16 C26 C36
C46 C56 C66
```

`mat_ini.f90:1533` comments label the first value of the last row `C45`; the stiffness assembly proves it is `C46`. The lower triangle is filled by symmetry. Check the solver's stress/engineering-shear vector convention before importing a matrix from another program.

Type 11 reads a single row `material_id_1 material_id_2 fraction_1 fraction_2`. The first two fields are integers, the last two reals. It combines referenced materials; it does not read a fresh stiffness matrix or a fraction count. The parser does not normalize the fractions (`mat_ini.f90:1561–1569`).

## Numbered-function materials: 4, 40, 41

Type 4 reads twelve records parallel to the orthotropic family, but the elastic/thermal quantities are integer IDs in the `USER` collection:

```text
uf_E11 Xt Xc
uf_E22 Yt Yc
uf_E33
uf_nu13 GIc GIIc GIIIc
uf_nu23
uf_nu12
uf_G13
uf_G23
uf_G12 S S13
uf_rho
uf_alpha11
uf_alpha22
```

Only the function-ID positions are integers; strengths/energy slots remain real constants. Evidence: `mat_ini.f90:1582–1600`.

Type 40 accepts one uppercase-key record such as `E=1 G=2 ALF=3` or `E=1 U=2 ALF=3`, where `E`, `G`, `U`, and `ALF` select numbered functions for Young's modulus, shear modulus, Poisson ratio, and thermal expansion. Select the intended two isotropic mechanical quantities consistently. Then supply `Xt Xc S`. The older all-numeric form reads three integer selectors; the internal flags in that path mark E and G as given even though some diagnostic text labels the second entry Poisson ratio. Prefer the explicit key form when constructing a model (`mat_ini.f90:1625–1673`).

Type 41 reads `uf_E_J1 uf_E_J2 uf_nu uf_alpha`, then `Xt Xc S`. It is the double-variable-secant isotropic branch. This initializer supplies function IDs but does not fully define the invariant conventions; consult its `MAT_STIFFNESS` branch when extending the implementation.

## Named bulk material: type 999

```text
999
e11 e22 e33 = 150000 10000 10000
g13 g23 g12 = 5000 3500 5000
nu13 nu23 nu12 = 0.3 0.4 0.3
xt xc yt yc = 2000 1200 60 200
s13 s23 s12 = 80 60 80
a11 a22 a33 = 0 2.5e-5 2.5e-5
*end
```

This fragment illustrates keys and values. It is not a complete verified analysis input. Lines are cleaned to lowercase, commas and extra spaces are removed, and each line splits at `=`. Parallel keys map to parallel values. If there are extra values, the parser joins them and assigns that string to the last key; missing values produce a warning and leave remaining keys unassigned. Unknown keys can stop execution. Use one key/value pair per row for complex references.

| Key(s) | Type/value meaning |
|---|---|
| `e11 e22 e33` | Three Young's moduli |
| `g13 g23 g12` | Three shear moduli |
| `nu13 nu23 nu12` | Poisson ratios |
| `xt xc` | Longitudinal tensile/compressive strengths |
| `yt yc` | Transverse tensile/compressive strengths |
| `s13 s23 s12` | Directional shear strengths |
| `s` | Historical alias for in-plane shear strength; overrides `s12` when both are supplied |
| `gxt gxc` | Tensile/compressive fiber fracture energies |
| `fxt fxc fgt fgc` | Fiber CDM shape ratios |
| `rho`, `density` | Historical density/thickness slot; CDM uses thickness |
| `a11 a22 a33` | Thermal expansion coefficients |
| `b11 b22 b33` | Moisture swelling coefficients |
| `lv1` through `lv6` | Six prescribed nonmechanical strain/load-vector components |
| `s1 s2 eta1` | S–N/fatigue parameters |
| `*fiber` | Plain real fiber failure cutoff; default -1 |
| `*max_crack_angle` | Plain real angle limit; default 45 degrees |
| `cure_temp`, `tcure` | Plain real stress-free/cure temperature; sentinel default -460 |
| `test_temp` | Plain real test temperature; sentinel default -460 |
| `amp` | Plain real ambient moisture percentage; sentinel default -1 |
| `*cdm` | Plain string, default `LaRC04`; manual describes `mpstress` as alternative |
| `e nu y0 yinf pbeta hiso hkin` | Isotropic/plastic fields shared with type 50 |

The keyword advertisement contains `load_vector`, but there is no matching `CASE` implementation. Supply `lv1`…`lv6` individually. Values without explicit default initialization remain unallocated. Their generic getter returns the largest representable double, not zero. Supply all properties required by the selected calculation. Evidence: `material.f90:26–80,164–404,636–665`.

### Variable values

Most physical scalar keys above accept a literal real, `table_name`, `stat_name_initial`, `ufunc_name`, or supported combinations. The exact reference grammar is documented in [functions and tables](functions-and-tables.md#referencing-named-data-from-materials). The plain control keys (`*fiber`, angles, temperatures, moisture level, `*cdm`) are not polymorphic parameters.

## Named interface material: type 998

```text
998
penalty tolerance = 1.0e6 1.0e-5
yt yc s = 60 200 80
gic giic giiic = 0.3 0.8 0.8
friction = 0.0
*end
```

The keyword parsing rules are the same as 999. `*end` closes the body. `MAT_INI` checks this terminator with `trim(line)` in the 998 branch; preserve `*end` without leading indentation even though other branches use `adjustl`.

| Key(s) | Meaning and default |
|---|---|
| `k`, `penalty`, `penalty_stiffness` | Penalty stiffness |
| `tol`, `tolerance` | Interface tolerance/compression-increase parameter; see type-12 terminology caveat |
| `yt yc s` | Tensile, compressive, and shear strengths |
| `gic`, `g1c` | Mode I fracture energy |
| `giic`, `g11c` | Mode II fracture energy |
| `giiic`, `g111c` | Mode III fracture energy |
| `s1 s2 eta1` | Initiation S–N parameters; accessor default `eta1=2.225` if missing |
| `c1 m1 c2 m2 eta2` | Mode I/II Paris-law coefficients/exponents and mixity; default `eta2=2.225` if missing |
| `fric`, `friction` | Friction coefficient; getter default 0 |
| `initval`, `init` | Historical initial/max-gap value; getter default `1e12`; `init` dispatches despite not appearing in advertised key string |
| `cure_temp`, `tcure`; `test_temp`; `amp` | Plain real state controls, defaults -460, -460, -1 |
| `davila` | Integer control flag, default 0; parser converts input via floating conversion then integer assignment |
| `tangent` | Plain real CZM 35/36 tangent control, default 1 |
| `rel_t` | Plain real CZM 35/36 relaxation time, default 0 |

Except the explicitly plain controls, values use the polymorphic parameter system. The interface implementation supports constants, named tables, statistics, combined table/statistics, and named user functions; it does not implement the bulk polynomial-table branch. Do not omit required stiffness/strength/energy properties merely because the parser permits their omission. Missing values generally produce a `huge(real(8))` sentinel.

Evidence: `interface_material.f90:25–64,205–292,472–555,586–663`.

## Plasticity: type 50

Type 50 collects a keyword body ending `*end`, initializes a `class_material` instance in `ipmats`, and zeroes the legacy Mises parameter cache. Supply `e`, `nu`, `y0`, `yinf`, `pbeta`, `hiso`, and `hkin` as applicable:

| Key | Interpretation |
|---|---|
| `e`, `nu` | Isotropic Young's modulus and Poisson ratio |
| `y0` | Initial yield stress |
| `yinf` | Saturation/ultimate yield stress |
| `pbeta` | Saturation/hardening parameter |
| `hiso` | Isotropic hardening modulus |
| `hkin` | Kinematic hardening modulus |

The common keyword machinery allows variable parameter representations, but supported usage must also agree with the `MISES` consumer. The alternative header parser recognizes `type` with `mise`/`50` and `name`; the unambiguous numeric `50` header avoids that parser's limited four-token arrangement. Evidence: `mat_ini.f90:137–161,1715–1737`; `material.f90:378–397`; `mises.f90`.

## Heterogeneous and imported materials

### Type 200

Read integer `UCStatus`, then the unit-cell input file base name. `UCStatus=0` invokes a nested external command built from `..\bsam` and that filename; nonzero uses existing results. An optional `*delta...` marker is followed by a temperature-change scalar; otherwise micro-temperature defaults to 0. The parser opens `<unit_cell_file>_HomProp` and reads phase counts, per-phase cluster counts, output-point metadata, homogenized elastic/thermal data, and localization arrays. It is a file-coupled interface, not two standalone elastic records. The relative command is platform-specific and an external executable dependency. Evidence: `mat_ini.f90:977–1152`.

### Type 210

This Boeing heterogeneous branch first reads an orthotropic-like metadata preamble. A leading `*strength` changes that preamble to a separately supplied strength/localization arrangement; otherwise it reads engineering/strength rows with six final nonmechanical strain values. It optionally reads a legacy `*statistical` block (type 1 supported here), then `UCStatus`, unit-cell filename, and optional micro-temperature as above; the `_HomProp` file supplies its localization/homogenization data. Several arrays retain specialized phase/cluster semantics. Use an existing type-210 deck and its `_HomProp` file together when constructing this specialized model; the initializer alone does not establish a universally portable external file schema. Evidence: `mat_ini.f90:1153–1481`.

### Type 300

Read integer `N`, then `N` rows `material_id volume_fraction`, then a real default volume fraction. The referenced materials provide the heterogeneous endpoints to interpolate. The parser does not generate a unit-cell file or automatically infer fractions. Evidence: `mat_ini.f90:1482–1506`.

### Type 500

Read `N shift_function_id` (both integers), then `N` rows `material_id relaxation_time`. Material IDs point to elastic contributions; each relaxation time uses the time unit of the analysis. The shift ID references numbered user data used by the viscoelastic calculation. Evidence: `mat_ini.f90:1739–1753`.

### Type 800

Read integer cluster/approximation ID, COMPRO filename, then six strengths `Xt Xc Yt Yc S S13`. The file must exist relative to the input directory. For each element the importer reads eight integration-point rows containing element/point labels and 28 values. It averages three material orientation vectors from the imported rows, assigns element orientations, and swaps integration points 3↔4 and 7↔8. It therefore changes material orientations as part of import. The old manual's illustrative selector `600` is not accepted by the current material selector; use 800. The eight-point contract is specific and must match the imported mesh. Evidence: `mat_ini.f90:1768–1887`.

## CONSTITUTIVE collection

```text
CONSTITUTIVE
1
1 1 0.0
END CONSTITUTIVE
```

This fragment defines constitutive ID 1 with material ID 1, failure criterion ID 1, and zero Z rotation. Angles passed through the rotation utilities are degrees (`transformation_matrices.f90:29`). IDs reference entries rather than selector values. An unset/nonpositive failure association is a model-specific way to avoid failure evaluation; confirm the caller's treatment before relying on it.

### Leading constitutive options

The initializer probes up to three option records after the type:

| Option | Meaning |
|---|---|
| `*xyzload` | Sets the external XYZ-load flag to 1; default 0 |
| `*MIC= a [b c]` | Associated MIC constitutive references stored in a three-value array; scalar `mic` uses second value if nonzero, otherwise first |
| `*fatigue criterion_id` | Integer fatigue criterion reference; default 0 |

The `*MIC=` check first reads a five-character token. Preserve this spelling and spacing rather than replacing it with an arbitrary key/value format. The main constitutive record follows these optional records. Evidence: `con_ini.f90:60–94`.

### Constitutive selector and argument reference

All `material_id`, `failure_id`, user-function IDs, counts, subdivisions, and region indices are integers. All angles are reals.

| Type | Required records after options | Purpose |
|---|---|---|
| 1 | `material_id failure_id angle_z` | Orthotropic law with Z rotation |
| 10 | `material_id failure_id angle_z` | Nonlinear orthotropic Z-rotation variant |
| 2 | `material_id failure_id angle_z angle_y angle_x` | Three rotations in Z, Y, X order |
| 3 | `material_id failure_id bias_option uf_x uf_y uf_z uf_twist bias_angle` | Tow centerline space curve; three coordinate functions and twist function |
| 4 | `material_id failure_id bias_option uf_x1 uf_y1 uf_z1 uf_x2 uf_y2 uf_z2 bias_angle` | Orientation interpolated between two space curves |
| 5 | `material_id failure_id parametric_tow_direction` | Jacobian-based orientation |
| 6 | `material_id failure_id parametric_tow_direction macro_geometry_id` | Jacobian orientation from macro geometry |
| 7 | `material_id failure_id` | External cosine-matrix transformation |
| 8 | `material_id failure_id` | COMPRO orientation/material path |
| 11, 12, 13 | `N`, followed by `N` rows `label constitutive_id` | Constitutive assignment over X, Y, Z intervals respectively |
| 110, 120, 130 | `N subdivision`, followed by `N` rows `label constitutive_id` | Constitutive assignment by X, Y, Z coordinate subdivisions |
| 21 | `N`, followed by `N` rows `step_label constitutive_id` | Constitutive assignment by time/load step |

The labels on list rows are read into a temporary integer; the stored list follows encounter order. Do not infer sparse indexing from those labels. For type 21, `CON_IDE` calculates the active list index as `int(last_load+1e-8)` and stops if it exceeds `N`. The initialization record therefore needs enough entries for the actual schedule. Cyclic/self-referential constitutive associations are not a valid way to define recursion.

Evidence: `con_ini.f90:98–356`, `con_ide.f90:50–62`. Constitutive selectors 11/12/13 and 110/120/130 refer to geometry/interval behavior whose downstream lookup also depends on the approximation representation.

## Material class accessors for source developers

These are Fortran calls inside BSAM, not a packaged Python/HTTP API. Source signatures, declared intents, and remaining implementation routines are catalogued in the source API pages. Common optional inputs are `table_lookup(:)` (real state vector), `dist_lookup` (integration-point distribution index), and `strain` (real scalar or vector as declared).

| `class_material` method | Result and contract |
|---|---|
| `init(material_block)` | Initializes an instance from a `string_list` body; named datasets must already exist |
| `ymod(table_lookup,dist_lookup,strain)` | Three Young's moduli; `strain` is indexed as three components by the implementation |
| `smod(table_lookup,dist_lookup,strain,deriv)` | Three secant shear moduli ordered 13,23,12; optional `deriv` carries corresponding tangents |
| `poisson(...)` | Three ratios ordered 13,23,12 |
| `xstrength(...)`, `ystrength(...)` | Two values: tension and compression |
| `sstrength(...)` | Three shear strengths ordered 13,23,12; `s` takes precedence over `s12` |
| `Gx(...)`, `Fx(...)`, `Fg(...)` | Tensile/compressive energy or shape pairs |
| `density(...)` | Historical scalar density/thickness field |
| `alpha(...)`, `beta(...)` | Three thermal or swelling coefficients |
| `load_vector(...)` | Six prescribed load/nonmechanical strain components |
| `sn_curve(...)` | `(S1,S2,eta1)`; unset eta defaults to 2.225 |
| `iymod(...)`, `ipoisson(...)` | Isotropic modulus and ratio arrays used by plasticity |
| `pstress(...)`, related plastic accessors | Yield/hardening parameters; see source declarations for vector sizes |
| `write(print_unit,mat_type)` | Formatted diagnostic output; optional unit defaults to standard output |

For `class_interface_material`, `penalty`, `tol`, `fric`, and `initval` return scalars; `strength` returns `(Yt,Yc,S)`; `toughness` returns `(GIc,GIIc,GIIIc)`; `sn_curve` returns `(S1,S2,eta1)`; `Paris_law` returns `(M1,M2,C1,C2,eta2)`. `get_knots(param,xy_data,dim)` exposes a named function's stored knots for specialized cohesive laws and returns -1 for an ordinary constant parameter.

Missing mechanical parameters are not automatically filled with physically sensible values. Optional strain arguments are sometimes accessed directly inside vector getters; callers must supply the inputs required by the actual dynamic parameter representation.
