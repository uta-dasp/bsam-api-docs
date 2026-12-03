# Failure criteria, fatigue, and global cracks

[Documentation home](../../README.md) · [Materials](materials.md) · [Physics and literature](../guides/physics-and-literature.md)

Failure criteria calculate initiation indices, directions, and cohesive or fatigue evolution quantities. They are associated with a material through a `CONSTITUTIVE` entry. Global `CRACK` entries control the geometry and capacity of mesh-independent crack insertion. These concepts interact, but a failure selector, material selector, crack definition ID, and constitutive ID are different values.

The authoritative readers are `source/libbsam/fai_ini.f90` and `crk_ini.f90`. The principal evaluators are `FAI_CRT` (`fai_crt.f90`), `CON_FAI`, `MAT_STRNG`, and the crack insertion libraries. The local *BSAM 2020 User Manual v004* sections FAILURE, MATERIALS, and CRACK explain intended terminology; the *Introduction to VTMS v3.0* manual supplies workflow context.

## FAILURE collection and IDs

```text
FAILURE
20
17
END FAILURE
```

This syntax fragment creates criterion ID 1 of type 20 and criterion ID 2 of type 17. The type-only selectors below consume no additional criterion-specific numeric record. Their needed strengths, fracture energies, and fatigue data come from the associated material and state. They are not parameter-free physics.

For every entry, the first field is an integer selector. Entries are numbered by encounter order. A nonpositive type exits initialization. The collection ends with `END FAILURE`. Evidence: `FAI_INI`, `fai_ini.f90:36–60,330–338`.

### Complete selector reference

| Type | Name used by current source | Additional records read by `FAI_INI` |
|---|---|---|
| 1 | Maximum stress, 9 equations/10 modes | Ten rows of eight real degradation coefficients |
| 2 | Maximum stress, 9 equations/11 modes | Eleven rows of eight real degradation coefficients |
| 3 | Ye interface strength | None |
| 4 | Maximum principal stress and orientation | None |
| 5 | SIFT, Gosse | None |
| 6 | Hashin | None |
| 7 | Gcrack | None |
| 8 | V-integral surface strength | None |
| 9 | Cohesive-law surface strength | None |
| 10 | Maximum strain | None |
| 11 | Raghava, Tandon/Dean | None |
| 12 | Stress invariants based on SIFT | None |
| 13 | Doyoyo–Wierzbicki | None |
| 14 | Wisnom cohesive law | None |
| 15 | EVI cohesive fracture | None |
| 16 | EVI cohesive fracture family | None |
| 17 | Dávila/Camanho cohesive law | None |
| 18 | Critical failure volume (CFV) | Three integers, followed by mode rows described below |
| 19 | Strain-based Doyoyo–Wierzbicki | None |
| 20 | LaRC03 static | None |
| 21 | Camanho decohesion-based initial criterion | None |
| 22 | Fatigue propagation wrapper | One integer static criterion ID on next row |
| 23 | Fatigue initiation wrapper | One integer static criterion ID on next row |
| 24 | Turon 2018 mode-invariant CZM with fatigue | None |
| 25 | Surface-contact-law-based volume failure | One integer surface criterion ID on next row |
| 26 | LaRC-3D/LaRC04 static | Optional `CFACTOR=value` on selector row |
| 27 | Coulomb friction | None |
| 28 | Turon 2018 reduced-input fatigue CZM | None |
| 29 | Fatigue propagation with strength tracking | One integer static criterion ID on next row |
| 30 | Fatigue initiation with strength tracking | One integer static criterion ID on next row |
| 31 | Turon 2018 CZM with cycle increment | None |
| 32 | Turon 3D/Hallett CZM | None |
| 33 | Turon 2018 two-dimensional CZM | None |
| 34 | PLIGCOE/Nelson CZM | None |
| 35 | Turon vector formulation, described as equivalent to 33 | None |
| 36 | Dávila direct CZM implementation | None |
| 45 | Maximum principal stress compression, BMV | None |

Evidence: all selector branches in `fai_ini.f90:62–323`. Source naming is retained to identify a branch; it is not a claim that a branch implements every equation or default in a named publication. In particular, source comments mix “2010,” “2018,” static, and fatigue terminology. Use the actual selected evaluator with the [literature guide](../guides/physics-and-literature.md).

### Types 1 and 2: degradation matrices

Each row corresponds to a failure mode and contains eight real coefficients. Type 1 allocates a 10×8 matrix and type 2 an 11×8 matrix. Rows modify stiffness after the selected mode fails. The initializer stores all eight values without naming or validating their physical interpretation. Therefore this page does not rename those eight positions as eight independent elastic constants; their application must follow the corresponding `CON_FAI`/degradation consumer.

The maximum-stress evaluator tests longitudinal tension/compression, two transverse normal directions in tension/compression, and three shear components. In `fai_crt.f90:198–209`, the stress ordering is normal 11,22,33 followed by shears 23,13,12. The final two shear denominators use the transverse shear strength and the final in-plane component uses `S12`. The additional post-matrix modes belong to the degradation algorithm, not additional input stress components.

### Type 18: critical failure volume

```text
18
static_criterion_id number_of_modes number_of_load_levels
mode_label alpha beta reference_volume minimum_distance
... one row per mode ...
```

The control row contains three integers. The mode label is read into an integer temporary; the four properties are real. `alpha` and `beta` are statistical/volume scaling parameters, `reference_volume` uses length³, and `minimum_distance` uses length. The initializer stores rows by encounter order; the supplied mode label is not retained as a sparse index. A misleading comment repeats `param(2)` for criterion and mode count; the diagnostic print and allocation show that the criterion is `param(1)` and mode count `param(2)`. Evidence: `fai_ini.f90:184–209`.

This criterion needs volume-weighted information computed elsewhere. Defining the block alone does not supply a volume history or replace material strengths.

### Wrapper criteria 22, 23, 29, 30, 25

```text
FAILURE
20
23
1
END FAILURE
```

This fragment makes ID 2 a fatigue-initiation wrapper using static criterion ID 1. Types 22/29 are propagation wrappers; 23/30 are initiation wrappers; 29/30 add strength tracking. Type 25 converts a selected surface failure law into a volume-failure calculation using a surface criterion ID.

References are IDs in the same FAILURE collection. Do not provide the static selector number where an ID is required. Avoid a wrapper referencing itself or a cycle of wrappers: `FAI_CRT` recursively calls selected criteria, and initialization does not perform a full cycle audit. Fatigue additionally requires appropriate material S–N/Paris data and load/cycle controls.

### Type 26: compression cutoff

```text
26 CFACTOR=1.0
```

`CFACTOR` is a real on the selector record. The evaluator uses it to suppress a compressive fiber-failure calculation in part of the stress range. The initializer's actual default is **10.0** (`fai_ini.f90:265`). Nearby comments describe 1.0 and a NASA value 0.5; those comments do not match the assignment. Set the value explicitly when reproducibility matters. This parameter is specific to BSAM's implementation, not a universal LaRC04 constant.

### Type 34 and the PliGCOE helper library

The type-34 evaluator uses piecewise-linear cohesive-law helpers in `pligcoe_bsam.f90`. Its mode-I and shear curves are represented as `(separation,traction)` knots and resampled on shared cumulative-damage coordinates. The helper `bi_lin_tsl` constructs three-point bilinear curves from fracture energies, strengths and penalty stiffness; `tlaws_iso_damage` merges their damage references; `dstat_fract_cr_ce` updates damage through a fracture residual; `dsec_ce_fract` computes secant stiffness; and `dtang_ce_fract` forms a numerical global tangent. These are source-level procedures, not additional deck commands.

The retained `UMAT` adapter in that file should not be treated as a ready external Abaqus API: several external parameter-table calls are commented out, and its tangent call predates additional BSAM-specific transformation arguments. Current BSAM calls the adapted helpers through its own evaluator. The fully damaged opening branch of `dsec_ce_fract` also lacks an explicit `knn` assignment in the shown implementation; verification of that endpoint is required before claiming robustness for complete separation. This documentation records these source observations without changing solver code. Evidence: `pligcoe_bsam.f90:27–177,684–906,1261–1408`.

## Fatigue data relationships

Static strength controls onset at a load state. Fracture energy controls propagation/softening work. S–N parameters describe initiation with cycles. Paris coefficients describe crack-growth rates with cycle count and driving force. Supplying one group does not infer the others.

The legacy type-12 material reads optional `*Paris` coefficients and `*S-N` coefficients. Type 998 uses `c1 m1 c2 m2 eta2` and `s1 s2 eta1` keys. Bulk type 999 exposes `s1 s2 eta1`. The `RRATIO` option on legacy markers changes a material-specific fatigue stress ratio; the load/cycle schedule remains a separate solver input.

The named interface accessor returns Paris data as `(M1,M2,C1,C2,eta2)` even though input keys are order-independent and the legacy row is coefficient/exponent pairs. Do not pass the input row directly as the accessor's output tuple. Evidence: `interface_material.f90:636–662`; `mat_ini.f90:831–859`.

## Global CRACK collection

```text
CRACK
101
0 100
6
1
*fiber
*min 3
*max 1000
END CRACK
```

This is a global crack-control fragment for existing meshed cluster 1. It declares no preinserted cracks and capacity for 100 cracks. It does not create the mesh, material, insertion criterion, or load schedule.

The active selector gate admits only:

| Type | Meaning |
|---|---|
| 101 | Mesh-independent FE crack, original spacing method |
| 201 | FE crack with reduced-spacing library |
| 301 | Crossing FE crack library |

`crk_ini.f90` contains later data-handling branches for historical selectors 2,3,4,5,12,31,32, but the earlier type gate stops for those selectors. They are **unreachable through this current initializer**, not active alternatives to document as working input. Evidence: `crk_ini.f90:140–163` versus the later legacy branches at approximately 994–1140.

### Required records

| Record | Type | Meaning |
|---|---|---|
| `n_predefined n_max` | Two integers | Number of initial cracks and maximum capacity; `0 ≤ n_predefined ≤ n_max` |
| `n_gap` | Integer | Nominal spacing in element counts; below 6 is raised to 6 for 101; below 2 is raised to 2 for 201/301 |
| `cluster_reference` | Integer or resolvable cluster selector string | Existing approximation/cluster whose mesh will carry cracks |

Crack arrays allocate at least one column even for zero capacity. Each of the two per-mode crack limits starts equal to `n_max`. A missing mesh produces a stop. The named reference passes through `Find_Clusters`; choose a reference resolving to the intended cluster because the reader takes the first result. Evidence: `crk_ini.f90:175–240,374–380`.

### Optional control records

The parser performs eight option-probe passes before reading preinserted crack records. It compares the first three characters of the adjusted line and uses explicit searches for multi-value options. Supply lower-case option spellings matching a working deck; internal searches selectively uppercase some options and not others.

| Option | Arguments | Effect/default |
|---|---|---|
| `*optional` | None | Compatibility marker only |
| `*fiber` | None | Follow fiber orientation; orientation mode 0, default |
| `*normal nx ny nz` | Three reals | Fixed normal; normalized if nonzero; zero vector stops |
| `*normal` without numeric vector | None | Requests stress-based initial normal for the applicable orientation mode; preinserted cracks should define normal explicitly |
| `*full_field t1 [t2 t3] [CRACK_EXTENSION=e1 e2 e3]` | Real thresholds | Stress-field-controlled curved orientation mode 2; growth threshold defaults 0.9 and extension threshold 0.2 |
| `*angle angle` | Real inclination | Enables inclination control; default angle 0 |
| `*min length` | Numeric assigned to integer parameter | Minimum crack length, default 3 element counts in original algorithm |
| `*max length` | Numeric assigned to integer parameter and real coefficient | Maximum length, default parameter 1000; for 201/301 also stores physical radius from insertion point |
| `*MODE_CRACKS n_mode1 n_mode2` | Two numeric capacities assigned to integers | Overrides per-mode maxima; default both equal global `n_max` |

The different storage of `*max` makes its interpretation algorithm-dependent: its legacy parameter is an element count, while reduced/crossing code also uses a real physical radius. Preserve the crack algorithm and calibrated units when moving this control between models. Avoid assuming a mesh-independent physical spacing from `n_gap` alone.

Evidence: `crk_ini.f90:223–365`. The historical comments and printed “(el)” labels cannot resolve every reduced-spacing geometric interpretation. This distinction remains explicit here rather than presenting one universal length convention.

### Preinserted cracks

For each of `n_predefined` cracks, the normal initialization path reads:

```text
x y z [NORMAL=nx ny nz] [LENGTH=radius]
```

The first three values are physical global coordinates. `NORMAL` supplies and normalizes a nonzero normal; `LENGTH` stores the real crack extent in the reduced-spacing coefficient. Use explicit values on each initial crack record because the code and comments warn against relying on one shared deprecated normal for all preinserted cracks. The insertion code can move a point slightly away from an element boundary to avoid degenerate enrichment. If no containing element is found it reports the omission and skips that crack rather than guaranteeing insertion.

Supported element dispatch includes C3D8/Y3D8 and C3D4/C3D10, with distinct nodal/element orientation paths. Reduced-spacing tetrahedral support appears in current source additions; older comments claiming no tetrahedral support are stale. A restart takes a different record-consumption path, so retain the original restart-compatible deck rather than applying the fresh-run preinserted grammar blindly. Evidence: `crk_ini.f90:506–579,615–672,688–832`.

### Mesh-local crack commands

The CLUSTERS mesh reader also recognizes commands such as `*CRACK DEFINITION`, `*CRACK REGION`, `*CRACK SPACING`, `*CRACK INITIATION`, and `*CRACK FUNCTION`. These act on mesh regions and are documented with [inclusions and approximation](inclusions-and-approximation.md). They do not make the older unreachable global CRACK selectors valid.

## Source-level failure evaluator contract

`FAI_CRT(failure_id,S123,e123,strength,fai,fai_norm,T,D_tang)` is a recursive Fortran routine. Its parameters are:

| Argument | Declared shape/type | Meaning |
|---|---|---|
| `failure_id` | Integer | ID in the initialized criterion collection |
| `S123` | Real(8), 6 | Material-frame stress/traction working vector; interpretation depends on volume/interface criterion |
| `e123` | Real(8), 6 | Strain/separation working vector; some interface paths repurpose slots |
| `strength` | Real(8), 40 | Packed property/state vector prepared by `MAT_STRNG` and callers |
| `fai` | Real(8), 40, output | Packed indices/evolution results; slots are criterion-specific |
| `fai_norm` | Real(8), 3×2 | Crack-normal working/result array |
| `T` | Optional Real(8), 3 | Specialized traction result/work array |
| `D_tang` | Optional Real(8), 3×3 | Specialized transformation/tangent array; source comments describe an incoming transformation in some paths |

For type 20, source documentation gives `fai(1)` as the combined fiber index and `fai(2)` as the combined matrix index. Those meanings do not apply to all 40 slots of every cohesive law. The evaluator accesses module state for loading, fatigue, material arrays, and current solver context; it is not a pure function of the explicit arguments. A complete caller must initialize that state and use the criterion-specific packing convention. Evidence: `fai_crt.f90:5–57,151–158`.

An index crossing a criterion's threshold is distinct from immediate model deletion or complete damage. Crack insertion, softening, contact, and load stepping decide what happens next. Interpret failure outputs using the selected material and algorithm, not the selector's short name alone.
