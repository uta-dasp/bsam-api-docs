# Functions, lookup tables, and statistical distributions

[Documentation home](../../README.md) · [Materials](materials.md) · [Failure and cracks](failure-and-cracks.md)

BSAM contains two different user-function systems. `USER` defines numbered functions in the historical `usf` array; `UFUNCTIONS` defines named spline data in `ufunction_arr`. Their reference syntax and range behavior differ. `TABLES` supplies named state-dependent data; `STATISTICAL DISTRIBUTIONS` supplies named multiplicative random fields.

Current evidence is in `source/libbsam/usf_ini.f90`, `usf_val.f90`, `ufunction_ini.f90`, `ufunction.f90`, `table_ini.f90`, `table.f90`, `stat_dist_ini.f90`, `statistical_dist.f90`, and the material parameter classes. Names below match active source. The local *BSAM 2020 User Manual v004*, sections USER FUNCTIONS, UFUNCTIONS, TABLES, STATISTICAL DISTRIBUTIONS and MATERIALS, provides engineering use cases.

## Numbered USER functions

```text
USER
1
2
0.0
1.0
0.0
END USER
```

This fragment defines numbered function 1 as a degree-two polynomial with coefficients `(0,1,0)`, so its intended value is `f(x)=x`. One coefficient row is consumed per polynomial coefficient. Function IDs are encounter order; the integer `1` at the first entry is a type selector.

`USF_INI` searches for the `USER` block, returns if absent, and stores each positive selector. A nonpositive selector returns. The between-entry end token is `END`. Evidence: `usf_ini.f90:34–62,259–269`.

### Complete numbered-function type reference

| Type | Required data after selector | Meaning |
|---|---|---|
| 1 | Integer degree `p`; then `p+1` scalar rows `a0`, `a1`, …, `ap` | Polynomial `Σ ai x^i` |
| 2 | Integer term count `N`; then `N` rows `Ai Bi` | Sum of exponentials `Σ Ai exp(Bi x)` |
| 3 | Integer term count `N`; then `N` rows `Ai Bi` | Sum of logarithms `Σ Ai log(Bi x)` |
| 4 | Integer term count `N`; then `N` rows `Ai Bi` | Sum of powers `Σ Ai x^Bi` |
| 5 | Integer segment count `N`; then `x0 y0`; then `N` rows `slope_i endpoint_x_i` | Continuous piecewise-linear function beginning at `(x0,y0)` |
| 100 | Filename on its own fixed-width record; external file starts with `N`, then `N` rows `x y` | Cubic spline from external data |
| 101 | Integer point count `N`; then `N` rows `x y` | Cubic spline from inline scalar data |
| 201 | Integer point count `N`; then `N` rows `t x y z` | Three coordinate splines parameterized by `t` |
| 301 | Sparse-matrix input consumed by `SpMat_IO` | Specialized sparse-matrix payload; not an ordinary scalar function |

The filename for type 100 is read with `A30`, then prefixed with the input directory. Preserve its length limit and case as needed by the host filesystem. Type 201 allocates three sets of spline coefficients. Type 301 is accepted by the first selector but does not initialize the same `nparam/ncoeff/ncolm` scalars as ordinary types before later allocation; treat it as a specialized, implementation-sensitive path requiring an existing working deck. A comment lists type 0 as combined functions and evaluation admits type 200 for vector curves, but the active `USF_INI` selector does not implement those input types. Evidence: `usf_ini.f90:64–135,145–204`.

### Evaluation and domains

`USF_VAL(id,x,value,derivative)` returns a scalar and first derivative. For types 1–4 it evaluates the formulas above analytically. Type 3 explicitly rejects `x≤0` but does not independently validate every `Bi*x`; all logarithm arguments must be positive. Fractional powers and negative bases similarly require a valid real domain.

For type 5, `x` must lie between `x0` and the last endpoint. The derivative is the selected segment slope. Breakpoints must be ordered; repeated or descending breakpoints are not repaired by initialization.

Types 100/101 **clamp** arguments below/above the knot range to the nearest endpoint, set module flag `out_of_bounds=1`, and return the spline value/derivative there. `x` is not declared `intent(in)` and is overwritten when clamped. Do not assume that a call preserves the argument variable. A returned endpoint derivative need not be zero even though values outside the interval are clamped.

`USF_VAL3(id,t,xyz,dxyz_dt)` evaluates a type-201 curve and returns three values and three derivatives. It also clamps the parameter and modifies its working argument. The derivative describes the space curve with respect to its chosen parameter; it is not necessarily a unit tangent.

`USF_VAL`'s polynomial loop includes the constant term in an expression containing `x**(-1)` multiplied by zero. The mathematically correct constant derivative is zero, but evaluating at `x=0` can expose compiler/floating-point behavior. This source issue is recorded rather than silently promising every numeric corner case.

Evidence: `usf_val.f90:10–133,145–194`; spline construction is in `spline_fit_m.f90`.

## Named UFUNCTIONS

```text
UFUNCTIONS
ufunc-shearcurve
0.0 0.0
0.01 50.0
0.02 80.0
*end
END UFUNCTIONS
```

This is a named data fragment, not a full model. A material property references it with `ufunc_shearcurve`. The outer reader collects each literal `*end`, allocates one function per collected sub-block, and requires the literal final `END UFUNCTIONS`. Use exactly these terminators and keep `*end` without leading spaces because the block collector checks `trim(line)` before the later cleaning stage.

The class cleans whitespace, commas, blank lines, and case. It splits the name line on spaces, hyphens and underscores, then takes the last token as its name. Consequently `ufunc-my_curve` does not reliably produce the name `my_curve`; choose simple names with no internal separators. Leading `*` options between the name and data are counted/skipped but not interpreted as functional settings. The meaningful ordinary payload is two numeric columns with increasing distinct first-column arguments and enough knots to form intervals. Non-two-column data may be stored, but spline coefficients are only allocated for two columns. Evidence: `ufunction_ini.f90:27–64`; `ufunction.f90:46–99`.

### Named-function methods

| Call | Inputs | Result/side effects |
|---|---|---|
| `uf = block` / `setup_ufunction_from_block(self,ufblock)` | `string_list` containing name, numeric rows, `*end` | Stores knots and builds cubic spline coefficients |
| `uf%get(arg)` / `get_uf_val(self,arg)` | Real(8) scalar argument | Real(8) pair `(value,derivative)` |
| `uf%get_knots(xy_data,dim)` | Allocatable Real(8) 2-D array, integer `dim` | Integer knot count; copies stored two-column data; allocates output if `dim≤0` |
| `uf%inv_get(ph0,s1122,S12)` | Three real physical inputs to nonlinear shear inverse procedure | Real triple `(argument,value,derivative)` from `SPL_ARG_FOR_DERIV` |

`arg` is declared optional in `get_uf_val` but is passed directly to spline evaluation; supply it. For `get_knots` with positive `dim`, the caller must provide a sufficiently allocated array. `inv_get` solves the specialized derivative/equilibrium problem encoded in its routine; it is not an arbitrary inverse function `x=f⁻¹(y)`. Evidence: `ufunction.f90:102–145`.

### Named spline range behavior

`SPL_VAL` extends the curve using endpoint tangents, in contrast to the historical numbered spline's clamping. This range handling is implemented in `ufunction.f90:285–326`: below the first knot it uses the first value/slope, and above the last knot it adds the endpoint slope times the excess argument. Include knots covering the calibrated strain range because the extrapolated segment follows that tangent rather than additional material data.

For a bulk shear modulus defined by `ufunc_name`, `get_ufunc_secant_der` interprets the function as **stress versus strain**, returns a secant modulus `stress/strain`, and supplies tangent separately. At zero/nonpositive argument it uses the initial slope; for positive strain it limits secant and tangent to the initial slope. Supplying an already computed modulus-versus-strain curve changes the meaning of the calculation. Evidence: `material_param.f90:120–153`.

## TABLES

```text
TABLES
table-modulus
temp-moisture 0.0 1.0
20.0 10000.0 9000.0
80.0 8000.0 7000.0
*end
END TABLES
```

This fragment creates table `modulus`: temperature varies vertically and moisture horizontally. A material references it with `table_modulus`. At temperature 50 and moisture 0.5, bilinear interpolation gives 8500 in the table's property units. The numbers are an interpolation demonstration, not a material dataset.

### Table record contract

| Record | Meaning |
|---|---|
| `table-name` | Named table identifier after the literal prefix `table-` |
| `row_label-col_label h1 h2 ... hn` | Two axis labels, then horizontal lookup values |
| `v1 data11 data12 ... data1n` | First vertical lookup value and one data value per horizontal coordinate |
| Further numeric rows | Remaining vertical coordinates and data |
| `*end` | End this table |
| `END TABLES` | End outer collection |

The axis-label separator can be `-`, `/`, `|`, or `_`; it must split into exactly two labels. The class lowercases names and labels. Numeric axes must strictly increase; source assumes this without checking. Every data row must have exactly `n+1` values. A warning for wrong width does not make the row safe: later array slices still assume a complete numeric row. The collector uses exact uppercase outer terminator and literal `*end` before cleaning, as described for UFUNCTIONS. Evidence: `table_ini.f90:43–77`, `table.f90:65–161`.

### Lookup state mapping

`table%get(lookup_in)` receives a real vector conventionally containing:

| Position | State |
|---|---|
| 1 | Temperature |
| 2 | Moisture |
| 3 | Time |
| 4 | Fiber volume fraction |

Axis labels `temp`, `moisture`, `time`, and `fvf` select these positions for either axis. Other labels retain the default first/second component arrangement; a shorthand like `t-m` is therefore descriptive only and does not reverse an axis automatically. Supply a sufficiently long lookup vector whenever a time/FVF axis is present. The initial assignment always copies positions 1–2, so even a table with only one variable expects that base pair when a lookup is supplied.

The getter uses exact-knot retrieval, linear interpolation when one coordinate is fixed, and bilinear interpolation when both vary. Values outside an axis range produce a warning and clamp that coordinate to the nearest boundary; they are not extrapolated. With no lookup argument it returns the first stored value. Table units are supplied by the model, not attached to the table. Evidence: `table.f90:208–341`.

### Table source methods

`setup_table_from_block(self,table_block)` initializes a table from a `string_list`; overloaded assignment also allows a deep copy from another table through `init_from_table`. `get(self,lookup_in)` returns a Real(8) scalar. `write(unit)`/`print_table` writes formatted data, with optional output unit defaulting to standard output. `table_ptr` exists to hold an individual table pointer in coefficient arrays; it is an internal Fortran wrapper, not another deck command.

## STATISTICAL DISTRIBUTIONS

```text
STATISTICAL DISTRIBUTIONS
stat-strength
type = 3
approx = 1
seeding = coordinates
coordinates = 0.5 0.5 0.125
alpha = 13
v0 = 1.0
generation = 7
*end
END STATISTICAL DISTRIBUTIONS
```

This fragment requires an already initialized mesh in approximation 1. It defines a **multiplier field**; it does not itself specify a strength. A material reference such as `yt = stat_strength_60` combines the field with a nominal value of 60. One distribution may be referenced by multiple properties, giving them correlated variation.

### Complete named distribution keys

| Key | Type | Meaning |
|---|---|---|
| `type` | Integer | Currently implemented generated-field type is 3 |
| `approx`, `approximation` | Integer | Mesh/approximation ID whose elements define field locations |
| `seed`, `seeding` | String | `coordinates`, `fiber`, or `fibers` |
| A key equal to the chosen seed type | Three reals | Window dimensions in global XYZ for `coordinates`, or material/fiber-oriented directions for fiber seeding |
| `alpha` | Real | Weibull shape parameter; must be positive |
| `v0` | Real | Reference volume, with length³ units; must be positive |
| `gen`, `generation` | Integer | MT19937 random-stream seed/entry value; zero invokes a dummy test path |
| `seed_window_section` | Integer | Section selector checked by fiber seeding; define explicitly for that path |

Supply the seeding type before its three parameter values because the parser recognizes the parameter key only after reading the seed type. The name line accepts `stat-name` and normalizes `dist-name` to the same form. Names containing internal hyphens/underscores can be split by reference parsing, so use simple identifiers. Core numeric fields are declared without initialization; there is no reliable omitted-value default for `alpha`, `v0`, `approx`, type or generation. Evidence: `statistical_dist.f90:30–55,97–132,157–259`.

### Random-field construction

For type 3 with nonzero generation, the code partitions the mesh into seeding windows. Element centers assign elements to windows; each window's physical volume is the sum of assigned element volumes. An MT19937 stream produces uniform numbers `U`. At an integration point belonging to a seed of volume `V`, the multiplier follows the implemented form

```text
w = [1/Gamma(1+1/alpha)] * [(v0/V)*log(1/(1-U))]^(1/alpha)
```

The volume dependence matters: refining the mesh while changing seeding windows can change both correlation and effective strength statistics. Keep nominal strengths, reference volume, seeding dimensions, orientation convention, mesh, and generation value together when reproducing a model.

Coordinate seeding uses global mesh bounds. Fiber seeding builds coordinates using the orientation of the first element; this is not a general smoothly varying per-element orientation frame. It checks `seed_window_section`, but the orientation assignment in this snapshot takes the first element's orientation rather than a section's constitutive rotation. The fiber seed-volume accumulation loop also uses an element pointer left from an earlier loop instead of resetting it for each volume addition; nonuniform-element-volume models therefore require particular verification before interpreting this path quantitatively. Evidence: `statistical_dist.f90:290–510`.

`generation=0` allocates a dummy 100-entry array containing zeros specifically for tests; it does **not** mean “disable randomness and return nominal properties.” Applying such a field to a strength multiplies it by zero. To leave a property unchanged, omit its statistical reference.

`statistical_dist%get(lookup)` returns a multiplier. With no lookup or an invalid index it returns 1; invalid indices also produce a warning. With a valid index it returns the stored integration-point value. A missing lookup therefore means nominal behavior even if a field was generated. Evidence: `statistical_dist.f90:505–512,551–566`.

### Named distribution source methods

`setup_dist_from_block(self,dist_block)`/overloaded assignment cleans input, applies each key, then calls `calc_dist_coef`. Copy assignment uses `init_from_stat_dist`; the explicit copy routine copies most fields but does not copy `seed_window_section` in this snapshot. `calc_dist_coef(self)` needs mesh/module state and Intel MKL VSL; it is not an independent probability function. `write(unit)` reports stored controls. `get(lookup)` returns a scalar multiplier.

## Referencing named data from materials

These forms are parsed by `class_material%init_param`, `material.f90:410–632`, and the analogous interface routine. Definition prefixes use hyphens; **references use underscores**.

| Value expression | Meaning |
|---|---|
| `10000.0` | Constant real |
| `table_modulus` | Interpolated named table |
| `stat_strength_60` | Nominal constant 60 times named distribution |
| `stat_strength` | Nominal constant defaults to 1 times distribution |
| `table_modulus_stat_strength` | Interpolated table value times distribution |
| `ufunc_shearcurve` | Named two-column spline, using that property's consumer convention |
| `poly_c1_c2_c3` | Bulk-only nonlinear shear polynomial with table-defined coefficients |

The combined table/statistical grammar relies on finding both substrings and splitting the corresponding suffixes. Use simple names without underscores, `table`, `stat`, `poly`, or `ufunc` embedded as unintended keywords. References resolve against initialized global arrays. A missing definition emits a warning/pause and can leave later invalid access; it is not a safe fallback to a literal.

Allocation priority is combined table/statistics, table, statistics, polynomial, user function, constant. A value containing multiple unrelated reference tokens does not compose arbitrary operations. The interface parameter class implements no polynomial branch. Do not infer an expression evaluator, addition, multiplication by arbitrary expressions, or mixed named/numbered-function syntax.

### Polynomial-table shear

`poly_c1_c2_...` references tables whose interpolated values supply coefficients in stress `σ(γ)=Σ ci γ^i`; the getter returns secant modulus `σ/γ`, with the first coefficient returned at zero strain. It estimates a strength cutoff from `strength/c1`, and beyond that uses a small-slope continuation. The optional derivative output in this branch is assigned the secant value, not the exact analytic tangent of the polynomial. The working coefficient array has length 10, so do not provide more than ten tables. Missing strain/strength arguments generate warnings and use working defaults 1 and 10000, which are implementation fallbacks, not a calibrated model. Evidence: `material_param.f90:194–273`.

## Legacy statistics inside MATERIALS

Ordinary legacy orthotropic materials accept `*statistical` after the numeric property records and optional S–N data, then up to five entries and a final `*end`. The type header may include an `ELEMENT` token. These local statistics differ from named `STATISTICAL DISTRIBUTIONS`.

| Statistical type | Required records | Meaning |
|---|---|---|
| 1 | `N alpha v0`; then `N` property indices; optional `#generation seed` | Correlated variation of selected strength components |
| 2 | `N filename`; then `N` property indices | Values read directly for integration points from a separate file |
| 3 | Two control rows beginning `#approx...` and `#seed...`; then `N alpha v0`; `N` property indices; optional `#generation seed` | Element/seed-region correlated Weibull variation |

For type 3, the two control rows are parsed by their first three characters: `#AP` selects approximation and `#SE` selects seeding. Seeding forms include `COORDINATES XYZ dx dy dz`, `ELEMENT`, and `FILE NAME filename MAXSEED n MAXELEM m`. The file name in the last form is limited to 20 characters in its assignment. Case is selectively normalized for these two rows, but optional `#generation` is checked through a short lower-case token; preserve working spellings.

The property-index comments list `1 Xt`, `2 Xc`, `3 Yt`, `4 Yc`, `5 S12`, `6 S13`, `7 GIc`, `8 GIIc`, with later shear/strain slots; these indices are a packed strength convention and should be verified against the actual material's `MAT_STRNG` path. `ELEMENT` requests correlated variation over an element rather than independent integration points. An unset generation slot is initialized to -1 and interpreted by downstream random-generation logic, historically using a material-dependent default.

Type 210 includes a related local statistical parser that supports type 1 but does not implement the same full 1/2/3 set. Evidence: `mat_ini.f90:478–666,1221–1289`. The `_HomProp`/external statistics file schemas are specialized and should travel with the matching input deck.

## Practical integrity checks

Before running a model using named data, confirm that every reference resolves, each table row has the declared width, axes/knots increase strictly, no required property is unallocated, and statistical seeding volumes are nonzero. Check actual material-frame curves for positivity/stability and use the same units as the mesh/load data. The readers often warn and continue or use sentinels; successful parsing alone is weaker than a physically valid and numerically stable constitutive definition.
