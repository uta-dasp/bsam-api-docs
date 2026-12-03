# Inclusion, transformation, and approximation controls

The current user-facing mesh entry point is `CLUSTERS` with `*TYPE` / `solid`, internally approximation type `100`. “Inclusion based” in the new manual means that defined clusters and cracks participate in the model by default, subject to explicit boundary restrictions. It does **not** mean that a separate `INCLUSIONS` keyword or arbitrary historical spline approximation types are supported. See [geometry and clusters](geometry-and-clusters.md).

This page covers all remaining mesh-control branches of `mod_fe_input.f90:applycommand`: included files, geometric transforms, build/tolerances, exclusions, and mesh-local crack controls. Global `CRACK` definitions and failure models are described in [failure and cracks](failure-and-cracks.md). All examples below are source-derived syntax fragments, not independently solved models.

## `*INCLUDE,FILE=path`

```text
*INCLUDE,FILE=mesh.inp
```

`FILE` is a required character path. The mesh reader opens `trim(in_dir)//path`, where `in_dir` is the main input directory established by the runtime. Thus paths are based on the main input directory, not automatically the directory of the including file. The command consumes its own first data line by switching to the included stream; no numeric payload follows the card itself.

Included mesh content is interpreted by the same command parser. The reader changes file units for includes and returns to the parent stream when its include stream reaches EOF; a `*STOP` in included content ends the cluster. Use included files for mesh commands, not as evidence of a general preprocessor for every top-level block. Preserve relative filenames and all dependencies when moving an input deck. Source: `mod_fe_input.f90:743–767`, `read_include_block:1531`, include EOF handling following `applycommand`.

## `*SHIFT` and `*SCALE`

```text
*SCALE,ALL
0.001,0.001,0.001
*SHIFT,NSET=cap
0.0,0.0,0.2
```

Both accept either `ALL` (the default) or `NSET=existing_set`; these choices are mutually exclusive. The following data row has three real numbers. `*SHIFT` adds `(dx,dy,dz)` in model length units. `*SCALE` multiplies coordinates by dimensionless `(sx,sy,sz)` about the global origin. Each card consumes one effective numeric row; repeat the card to apply another transformation.

Transforms operate on nodes already present and set `group%updated=.false.`, so later element geometry must be refreshed. Order matters: scale then shift differs from shift then scale. These operations change mesh geometry, not automatically all other length-valued inputs such as material separation, crack spacing, boundary displacements, or search tolerances. A partial-set transform can distort attached elements. Source: `applycommand:769–873`, `read_shift_block:3350`, `read_scale_block:3509`.

## `*FLIP,TYPE=...`

This command applies a 90-degree axis rotation to every existing node. It takes no numeric data row. The default option is `XY`. Use uppercase option values.

| TYPE | Coordinate result `(x',y',z')` |
|---|---|
| `XY` | `(-y,x,z)` |
| `YX` | `(y,-x,z)` |
| `XZ` | `(-z,y,x)` |
| `ZX` | `(z,y,-x)` |
| `YZ` | `(x,-z,y)` |
| `ZY` | `(x,z,-y)` |

The action is a signed rotation, not an unsigned swap/reflection. The code changes node coordinates and marks geometry stale; do not assume material-orientation vectors or external loads are rotated along with the mesh. Source: `applycommand:966–1009`, `read_flip_block:3610`.

## `*TRANSFORM,INERTIA[,FLATTEN=thickness]`

The `INERTIA` flag is required. `read_transform_block` computes geometric properties, centers the cluster at its center of mass, obtains an inertial frame, and transforms the group. It takes no explicit numeric matrix row. The underlying `transform_group` also rotates prescribed displacement vectors when all three components are constrained; it stops on partially constrained nodes because it cannot retain their simple component flags after an arbitrary rotation. It does not establish a general transformation of every material/load input. The parser also accepts a `FLATTEN=real` parameter, described in a source comment as replacing the short direction by a specified thickness; however, those parsed values are **not passed to or used by** `read_transform_block` in this snapshot. Do not rely on flattening from that parameter.

There is an additional reader caveat: `read_transform_block` falls through its EOF/error labels after reading the next line, setting `eof=.true.` and changing `err`. It is a source-visible control-flow concern and this documentation makes no claim that a complete deck using `*TRANSFORM` has been validated. Use locally proven transforms or pretransform the mesh when a dependable preprocessing path is required. Source: `applycommand:1128–1160`, `read_transform_block:4148`.

## `*BUILD` and `*STOP`

`*BUILD` updates nodal coordinates on elements and constructs finite-element topology, allowing later operations to use current geometric data before the cluster is finished. It has no data payload. `*STOP` finishes mesh input for the cluster and updates elements if needed. The two commands have distinct effects: `*BUILD` continues parsing, while `*STOP` returns control to `IAP_INI`. Source: `mod_fe_input.f90:717–741`, `read_build_block:4111`.

## `*TOLERANCE,TYPE=...`

The next nonblank/noncomment record contains one real value. Use explicit uppercase `TYPE` values:

| TYPE | Group field | Allocated default | Role from source declarations |
|---|---|---:|---|
| `PTOL` | `ptol` | `1e-6` | Geometric proximity tolerance. |
| `ITOL` | `itol` | `1e-8` | Accuracy for finding natural/parametric element coordinates. |
| `FTOL` | `ftol` | `1e-10` | Shape-function magnitude below which contributions may be ignored. |
| `OTOL` | `otol` | `0` | Additional allowable parametric extent when judging whether a point lies inside an element. |

These are mesh/interpolation controls. They are separate from a boundary connection's `tolerance` and a nonlinear convergence criterion. Parametric/shape-function tolerances are dimensionless; proximity tolerances depend on the geometry length scale and the consuming algorithm. The omitted TYPE path defaults to PTOL, but explicit selection avoids ambiguity.

Sources: `applycommand:659–697`, `read_tolerance_block:3439`; `mod_fe_types.f90:537–540`, `AllocateGroup:676–681`.

## `*EXCLUSION`

Exclusions create entries in a linked list, subsequently applied to element eligibility flags. They are not a mesh Boolean operation and do not delete node/element records at parse time.

| Keyword card | Next data record | Meaning |
|---|---|---|
| `*EXCLUSION,BOX,INSIDE` | `xmin,ymin,zmin,xmax,ymax,zmax` | Exclude elements classified inside the box. BOX and INSIDE are defaults. |
| `*EXCLUSION,BOX,OUTSIDE` | Same six coordinates | Exclude elements classified outside the box. |
| `*EXCLUSION,PLANE,INSIDE` | `px,py,pz,nx,ny,nz,distance` | Exclude elements with a node within the given absolute normal distance of the plane. |
| `*EXCLUSION,PLANE,OUTSIDE` | Same seven values | Exclude elements with no node in that plane band. |
| `*EXCLUSION,PREVIOUS` | `distance` | Set the group's `max_diameter` used in previous-crack exclusion logic. |

All coordinates/distances are real lengths; the plane normal is normalized internally and must be nonzero. BOX, PLANE, PREVIOUS are mutually exclusive, as are INSIDE/OUTSIDE. PREVIOUS cannot be combined with either side flag. Do not assume “inside” requires an element centroid or every node to be inside: the implementation tests nodes. In the BOX path the `flag` is initialized once per element and remains false after an earlier outside node; this can make classification depend on node ordering rather than a robust geometric overlap test. Inspect actual excluded elements if boundaries cut through elements.

Sources: `applycommand:875–964`, `read_exclusion_block:1441`, `fe_apply_exclusions:1307`, `fe_apply_exclusion:1329–1431`.

## Mesh-local crack spacing

```text
*CRACK SPACING,VALUE=0.02
```

`*CRACK SPACING` and the alias `*SPACING` use the same reader. They accept keyword parameters on the card, with no following numeric row:

| Parameter | Stored value | Meaning |
|---|---|---|
| `STRICT` | `spacing=0` | Strict spacing policy; also the allocation default. |
| `VALUE=positive_real` | Supplied value | Explicit minimum crack spacing in model length units. Zero/negative values stop this branch. |
| `RELAXED` | `spacing=-1` | Relaxed spacing sentinel interpreted downstream. |

If more than one of these is supplied, the later parameter overwrites the earlier assignment; choose exactly one. The significance of strict/relaxed restrictions follows the crack insertion library and must be checked for the selected crack type. Source: `CRACK_SPACING_INPUT:4952`.

## Mesh-local initiation location

`*CRACK INITIATION,LOCATION=INTEGRATION POINTS`, `LOCATION=NODES`, or `LOCATION=CENTER` selects where candidate cracks are initiated. The parser compares the first three characters and maps integration points to code 0, nodes to code 1, and center to code 2. There is no numeric payload. This selects candidate locations; it does not provide the material failure threshold, crack capacity, or fracture-energy law. Source: `CRACK_INITIATION_INPUT:5008`.

## Eligible crack regions

```text
*CRACK REGION,REPLACE,ELSET=damage_zone
*CRACK REGION,REMOVE,BOX
-1,-1,-1,0,1,1
```

`REPLACE` clears every element's `allow_cracks` flag and enables only the chosen region. `ADD` enables the chosen region without clearing earlier choices; `REMOVE` disables it. REPLACE is the default. One geometry/selection method is needed:

| Method | Arguments | Effect |
|---|---|---|
| `ELSET=name` | Existing element-set label on the card; no numeric row | Select all members of that set. This is the default mode, but still supply an actual set. |
| `COORDINATES` or `BOX` | Next row `xmin,ymin,zmin,xmax,ymax,zmax` | Select elements having a node in the box. |
| `SPHERE` | Next row `cx,cy,cz,radius` | Select elements with a node inside the sphere. |
| `CYLINDER` | Next row `x1,y1,z1,x2,y2,z2,radius` | Select using the finite cylinder defined by axis endpoints and radius. |

All geometry values are real lengths. Shape selection uses element nodal positions, not a centroid test; the region helpers resolve element node labels into the current group node coordinates. Region eligibility is separate from defining an initial crack: enabling an element does not immediately insert a crack there. Source: `CRACK_REGION_INPUT:5068`, `Element_In_a_Box:5289`, `Element_In_a_Sphere:5344`, `Element_In_a_Cylinder:5414`.

## Local crack definitions and function mode: legacy hazards

The dispatcher recognizes `*CRACK DEFINITION,TYPE=PLANE` and `TYPE=CYLINDER`. The intended plane row is `px,py,pz,nx,ny,nz`; cylinder adds `radius`. It also recognizes `*CRACK FUNCTION,TYPE=SIMPLE` or `TYPE=WEIGHTED`, storing `group%gamf=.false.` or `.true.`. WEIGHTED is the allocation default.

These interfaces have unresolved implementation issues in this snapshot:

- Both command branches read `TYPE` from the first five characters of the complete command line instead of `firstword%val`, which can turn an otherwise plausible TYPE card into an invalid option.
- `read_crack_block` enters its loop without reading/initializing its local `thisline` first.
- The cylinder branch reads a radius but the shown assignments store only the point and normal; it does not establish a complete cylinder definition.

They are documented for completeness because the branches exist. They should not be treated as working substitutes for the current global `CRACK` interface and a validated crack model. Source: `applycommand:1067–1125`, `read_crack_block:3091–3197`.

## Source coverage map

Together with [geometry and clusters](geometry-and-clusters.md), this reference covers the current mesh dispatch branches: TYPE, DIMENSION, NAME, CONSTITUTIVE, NODE, NGEN, NCOPY, ELEMENT, ELGEN, NSET, ELSET, BOUNDARY, LOAD, FIELD, SELECTION, TOLERANCE, INTEGRATION, ORIENTATION, BUILD, STOP, INCLUDE, SHIFT, SCALE, EXCLUSION, FLIP, SPACING, SECTION, CRACK subcommands, TRANSFORM, and the blank-line case. Historical routines such as `read_model_ID` remain in source but have no matching current dispatch card; their mere existence is not a supported `*MODEL` API.
