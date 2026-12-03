# Geometry, meshes, and clusters

BSAM represents a structure as one or more finite-element clusters. A cluster contains its nodes, elements, named sets, optional sections, material directions, and a reference to a constitutive definition. Connections assemble independently meshed clusters into a boundary value problem; see [connections](connections.md). This page documents the current `CLUSTERS` input interface, including the lower-level mesh commands accepted inside a cluster or included mesh file.

**Evidence:** `bsam20/source/libbsam/iap_ini.f90`, routine `IAP_INI`; `mod_fe_input.f90`, routines `fe_read_inputfile`, `applycommand`, and the readers cited below. Conceptual context: *BSAM2020_Edit_026*, sections “Introduction” and “CLUSTERS.” All numerical examples on this page are syntax fragments, not complete or runtime-validated analyses.

## Cluster envelope and order

```text
CLUSTERS
*TYPE
solid
*DIMENSION
8,1,0,0
*NAME
cube
*CONSTITUTIVE
1
** Mesh commands follow here.
*STOP
END CLUSTERS
```

Repeat the `*TYPE` through `*STOP` portion for each cluster. `IAP_INI` requires `*TYPE` as the first command and recognizes a type value beginning with `soli`; internally this is approximation type `100`. Unsupported approximation types stop input processing. A second `*TYPE` inside the same mesh is an error. Old examples using an `APPROXIMATION` top-level block and a numeric `100` are historical syntax; the current entry point locates `CLUSTERS`.

| Record | Argument | Type and meaning |
|---|---|---|
| After `*TYPE` | `solid` | Current finite-element cluster type; required. |
| After `*DIMENSION` | `nnodes, nelems, nsel, nsect` | Four integers allocating node, element, numbered-selection, and section capacity. Include subsequently generated nodes/elements in these totals. |
| After `*NAME` | `cluster_name` | Character token, up to 80 characters at this stage; used by hierarchical references such as `cube.fixed`. Use short unique names without spaces or periods. |
| After `*CONSTITUTIVE` | `constitutive_id` | Integer index into `CONSTITUTIVE`; connects the cluster to its bulk constitutive law. |
| `*STOP` | None | Finishes this cluster and updates element geometry if needed. |

`*DIMENSION` also increments the global cluster count, so supply it once per cluster. `read_dimensions_block` reads **four integers only**. A fifth “name” field shown in old Doxygen examples does not set the current cluster name. Set the name with `*NAME`.

`IAP_INI` assigns a fallback `nonameN`, but named references are clearer when `*NAME` is explicit. The implementation's fallback formats only single- and double-digit cluster indices, so avoid relying on fallback naming for larger models. Names are converted to lowercase after reading. The input helper rejects exact uppercase matches to reserved block names; use ordinary unique lowercase identifiers and keep references consistent. Node-set and element-set searches perform uppercase comparisons, whereas cluster-name resolution in boundary connections compares stored names.

The new input philosophy includes all clusters by default. A modern boundary's `*clusters` option can restrict the participating clusters. Constitutive IDs and material IDs are different reference spaces: do not substitute a material number for the cluster's constitutive number.

**Observed scanner limitation:** a controlled run during documentation preparation reproduced repeated cluster reads with one input-reading thread. The current `IAP_INI` loop re-enters `CLUSTERS` each iteration while its block-skipping branch runs only when `max_threads>1`; with one thread it can reread the first cluster rather than advance. The included elastic cube completed using two threads and four explicit node selections. See [example validation](../appendices/example-validation.md) for the executable, measured result and exact scope of that observation. It is a snapshot-specific workaround, not a general physical thread-count requirement.

Sources: `iap_ini.f90:221–301`; `mod_fe_input.f90:233–258`, `:1556–1692`.

## Mesh command rules

Cluster mesh commands use a comma-separated keyword card beginning with `*` in column one, followed by data records. `**` introduces a full-line comment. Most readers skip blank/comment lines, but some fixed-count readers consume a line even when it is a comment; keep compact numeric payloads uninterrupted. Commands and subcommands are uppercased by the parser, but some values are compared directly: use uppercase `TYPE=NODE`, `TYPE=ELEMENT`, `TYPE=XY`, and `NAME=ORI-ELE` as shown.

Most list blocks finish at the next single-star command. The parser stores many keywords in fixed-width character fields: mesh set labels are generally 20 characters and input mesh lines are 240 characters. Prefer short labels and split long lists across lines.

## Nodes: `*NODE`, `*NGEN`, and `*NCOPY`

### Explicit nodes

```text
*NODE,NSET=all_nodes
1,0.0,0.0,0.0
2,1.0,0.0,0.0
```

Each record is `node_label, x, y, z`: a positive integer label and three real coordinates in the model's length unit. Optional `NSET=name` adds every created node to that set, creating it if necessary. The local label is mapped to a dense internal index. Labels must be unique within the cluster, and element connectivity uses labels, not dense indices. `AllocateGroup` allocates lookup tables through label `999999`; keep node and element labels within `1..999999`, independently of the smaller number of actual nodes/elements. Missing coordinate fields stop the reader.

`read_node_block` initializes nodal moisture to `0.005`; this is an implementation default, not a universal physical moisture condition. Set environmental state through the appropriate analysis inputs when it matters.

Source: `mod_fe_input.f90:258–291`, `read_node_block:1700`.

### Generate intermediate nodes

```text
*NGEN,NSET=edge,BIAS=1.0
1,9,1
```

The straight-line payload is either `start_node_label, end_node_label, label_increment` or `start_nset, end_nset, label_increment`. Endpoint nodes must exist. Set pairs must contain the same number of nodes in the intended pairing order. Endpoints are added to the optional output node set; newly generated labels lie strictly between endpoint labels at the specified increment.

The fraction along each segment is `s=((label-start)/(end-start))**BIAS`; the default `BIAS=1` gives uniform spacing. The parser does not establish a safe bound for arbitrary bias values: use a positive value. It also accepts the flag `ARC`. In that branch the first numeric row is a circle center `cx,cy,cz`, followed by endpoint-label/increment rows, and interpolation follows a circular arc. The ARC reader has mixed reads from its current buffer and the input stream; no runtime validation was performed here. Treat that branch as source-documented and verify it with a small mesh before use.

Source: `mod_fe_input.f90:293–329`, `read_ngen_block:1807`.

### Copy a node set

```text
*NCOPY,NSET=generated
edge,3,100,0.0,1.0,0.0
```

The logical payload is `source_nset, ncopies, label_offset, dx, dy, dz`. Copy `j` receives label `old_label+j*label_offset` and coordinates `old_coordinates+j*(dx,dy,dz)`. `ncopies` and `label_offset` are integers; shifts are lengths. The source set must exist, and generated labels/capacities must remain valid.

The last coordinate must remain the final field with no trailing comma: the reader parses delimited prefixes and then reads `dz` from the remaining text. A trailing comma changes that behavior. Source: `read_ncopy_block:2135`, especially `mod_fe_input.f90:2177–2187`.

## Elements: `*ELEMENT` and `*ELGEN`

```text
*ELEMENT,TYPE=C3D8,ELSET=solid_elements
1,1,2,3,4,5,6,7,8
```

An element record is `element_label, node_1, ..., node_n`, all integer labels. `TYPE` selects topology/interpolation. Always give `ELSET` explicitly: the command branch does not reliably initialize its label when omitted.

| Type | Nodes | Meaning established by the element-library dispatch |
|---|---:|---|
| `C3D8` | 8 | Linear hexahedral solid. |
| `Y3D8` | 8 | Eight-node hexahedral variant with its own integration implementation. |
| `X3D8` | 8 | Hexahedron supporting supplied integration data. |
| `LC3D8` | 8 | Layered hexahedral element, used with `*SECTION`. |
| `C3D4` | 4 | Linear tetrahedron. |
| `C3D10` | 10 | Quadratic Lagrange tetrahedron: corner labels followed by midside labels. |
| `B3D10` | 10 | Input alias mapped to `C3D10` with the Bernstein flag enabled. |

Use the element's own nodal convention. An arbitrary node permutation can reverse the Jacobian or change faces. `B3D10` is handled in the explicit `*ELEMENT` branch; the `*ELGEN` branch does not perform the same alias conversion. Unknown element types stop input.

Sources: `mod_fe_input.f90:365–419`, `read_element_block:2264`; `mod_fe_element_library.f90`, `AllocateElement:32`, `GetElementSize:83`.

For `C3D8`, the connectivity positions correspond to these natural coordinates. The standard full integration uses eight points at `±1/sqrt(3)` in the same sign ordering.

| Local node | xi | eta | zeta |
|---:|---:|---:|---:|
| 1 | -1 | -1 | -1 |
| 2 | +1 | -1 | -1 |
| 3 | +1 | +1 | -1 |
| 4 | -1 | +1 | -1 |
| 5 | -1 | -1 | +1 |
| 6 | +1 | -1 | +1 |
| 7 | +1 | +1 | +1 |
| 8 | -1 | +1 | +1 |

For `C3D10`, positions 1–4 are vertices and positions 5–10 lie on edges `(1,2)`, `(2,3)`, `(3,1)`, `(1,4)`, `(2,4)`, `(3,4)`, respectively. These are positions in the connectivity row, not prescribed user node labels. Sources: `mod_fe_elem_c3d8.f90:71–79`; `mod_fe_elem_c3d10.f90:63–98`.

`*ELGEN,TYPE=C3D8` generates copies from an existing seed element. Each record is:

```text
seed_element, nrows, ncols, nlayers, row_node_offset, column_node_offset, layer_node_offset
```

All fields are integers. The seed position is included in the counts; a zero aggregate offset is skipped. Other elements copy the seed connectivity after adding `(row-1)*row_offset+(column-1)*column_offset+(layer-1)*layer_offset` to every node label. Generated element labels increment from the seed label. This creates connectivity, not new nodes, and does not automatically add the new elements to an element set. Source: `read_elgen_block:2363`.

## Named node and element sets

```text
*NSET,NSET=fixed
1,2,3,4
*NSET,NSET=odd_nodes,GENERATE
1,7,2
*NSET,NSET=left_face,BOX
0.0,-1.0,-1.0,0.0,1.0,1.0
*ELSET,ELSET=bulk,GENERATE
1,20,1
```

| Command/option | Data | Effect |
|---|---|---|
| `*NSET,NSET=name` | Integer node labels, comma-separated, any number of rows | Creates or extends the named node set. |
| `*NSET,...,GENERATE` | `first_label,last_label,increment` | Adds the inclusive integer range. |
| `*NSET,...,BOX` | `xmin,ymin,zmin,xmax,ymax,zmax` | Adds existing nodes inside the axis-aligned bounds. Coordinates use the current transformed positions. |
| `*ELSET,ELSET=name` | Integer element labels | Creates or extends an element set. |
| `*ELSET,...,GENERATE` | `first_label,last_label,increment` | Adds the inclusive range of existing elements. |

`BOX` and `GENERATE` are mutually exclusive on `*NSET`. Set membership refers to previously created nodes/elements. Do not include unknown labels: some mapping paths do not validate them before using the internal index. The `all` suffix is special in some modern boundary helpers; where mesh readers require an actual named set, explicitly create an `all` set instead of assuming it exists.

Source: `mod_fe_input.f90:421–518`, `read_nset_block:2482`, `read_elset_block:2589`.

## Numbered selections

`*SELECTION,ID=k,TYPE=NODE` or `TYPE=ELEMENT` maps a mixture of existing set names and individual labels into a numbered selection. The following lines contain comma-separated set names or integer labels. `TYPE=NODE` is the default; the parser looks for uppercase `NODE`/`ELEM` prefixes in the value. `ID` must be between one and the `nsel` dimension. A selection cannot be redefined, and at most ten named sets can be associated with one selection.

The modern boundary syntax refers directly to `cluster_name.set_name`, but **the inspected execution path still depends on the numbered selection mapping**. `fe_FindNSET` returns `nset%id`; `Create_NodeSet` does not initialize that ID, and `read_selection_block` assigns it from the selection ID. `IBN_Bconditions` and `connect_nodal` then pass that value to `fe_selection_to_doflist`, which indexes `group%selections`. Therefore allocate selections and map every node set used by these paths to a valid node selection. A named node set alone is insufficient evidence of a working boundary/tie in this snapshot.

```text
*SELECTION,ID=1,TYPE=NODE
fixed
```

For the example above, `nsel` on `*DIMENSION` must be at least one. Create separate mappings for independently referenced node sets; combining several named sets into one selection assigns the same selection ID to all of them and can broaden a later reference to the combined membership. The element-label fallback contains a check against `inode` rather than the computed `ielem`; prefer existing named element sets for element selections.

Sources: `mod_fe_input.f90:588–657`, `read_selection_block:3207`, `Create_NodeSet:4518`, `fe_FindNSET:4629`; `mod_fe_module.f90:fe_selection_to_doflist:1012`; `ibn_Bconditions.f90:135`; `connect_nodal.f90:48`.

## Material directions: `*ORIENTATION`

```text
*ORIENTATION,NAME=ORI-ELE
solid_elements,1,0,0,0,0,1,0.6
```

Each payload is `target, v1x,v1y,v1z, v3x,v3y,v3z, fiber_volume`. `target` is an existing element set/element label for `NAME=ORI-ELE`, or node set/node label for `NAME=ORI` and `NAME=ORI-NODE`. Fiber volume is dimensionless. The first vector describes the longitudinal/fiber direction. **The second supplied vector is the thickness direction (local 3), despite local reader variable names calling it a second vector.** The transverse local 2-direction is formed as `v3 × v1`.

The element reader checks `abs(v1·v3)<=1e-8`, rejects zero magnitudes, and normalizes the three directions. Its orthogonality check occurs before normalization, so supply unit orthogonal vectors. The nodal reader assigns vectors without the same explicit checks/normalization; supply a valid orthonormal frame yourself. `ORI-ELE` also marks the cluster's element-orientation flag. Without explicit orientation input, `AllocateNode` supplies local 1 along global x and local 2 along global y (`mod_fe_types.f90:757–760`); do not confuse that default with an automatically inferred laminate direction.

The command dispatcher accesses the value of the first keyword after `*ORIENTATION` and does not check its name; the conventional `NAME=` spelling is used in local inputs. Supply that parameter explicitly. Source: `mod_fe_input.f90:703–715`, `read_orientation_block:3762`, `read_orientation_block_ele:3868`.

## Layer sections: `*SECTION`

```text
*SECTION,ELSET=laminate,LAYERS=2
0.125,1
0.125,2
```

`ELSET` must name an existing element set. `LAYERS` is a positive integer. Provide exactly that many rows of `layer_thickness, material_id`. Thicknesses are real and share a consistent unit; the reader divides each thickness by the sum, storing fractions. Material IDs are integers. Ensure a positive total thickness. The number of sections must fit `nsect` from `*DIMENSION`.

The optional flag `CONSTANT` sets the section's `const` boolean; its use is delegated to the layered element implementation. It is not a separate constitutive ID. The reader checks too few rows but can write beyond the allocated arrays if too many are supplied, so keep the declared and actual counts equal. Source: `mod_fe_input.f90:1015–1065`, `read_section_block:4003`; applicable element path `LC3D8`.

## Integration: `*INTEGRATION`

For each affected element, supply `element_label,nint`, followed by exactly `nint` rows of `p1,p2,p3,weight`. The labels/count are integers; positions are real coordinates in the element's natural coordinate system and weights are quadrature weights. The implementation routes custom integration arrays for `X3D8`, `Y3D8`, and `LC3D8`; this is not a generic global quadrature switch.

Do not put comments among the `nint` point rows: the fixed-count loop consumes the physical line without retrying when it encounters a comment. Source: `read_integration_block:3696`; `mod_fe_element_library.f90`, `fe_size_integration_arrays` and `fe_set_integration_point`.

## Mesh-level boundary data, loads, and fields

These are commands inside the mesh reader. They are distinct from the top-level `BOUNDARY` analysis block.

| Command | Per-row arguments | Behavior |
|---|---|---|
| `*BOUNDARY` or `*BOUNDARY,FORMAT=ABAQUS` | `node_or_nset,first_dof,last_dof,value` | Prescribes one real displacement value for every DOF in the inclusive integer range. |
| `*BOUNDARY,FORMAT=LIST` | `node_label,ux,uy,uz` | Prescribes all three translations of the named node. This form takes a node label, not a node-set name. |
| `*BOUNDARY,FORMAT=POLYNOMIAL` | `node_or_nset,dof,coordinate_index,order,a0,...,a_order` | Prescribes a coordinate polynomial; order at most four. The node-set path evaluates it at each node. |
| `*LOAD` | `node_or_nset,dof,force` | Assigns the given real nodal force to the selected DOF of each node. A node-set value is per node, not the total resultant. |
| `*FIELD,VARIABLE=n` | `node_or_nset,value_1,...,value_n` | Assigns `n` real field values to selected nodes. Their physical interpretation depends on the consuming model. |

For three-dimensional translational solids, DOFs/coordinate indices 1, 2, 3 correspond to x, y, z. Displacements are lengths, nodal loads are forces, and polynomial coefficients must provide consistent displacement dimensions after multiplying coordinate powers. Repeated `*LOAD` entries overwrite that nodal DOF rather than accumulating it.

The individual-node polynomial branch contains a diagnostic `pause` and assigns through a loop variable rather than the requested DOF (`mod_fe_input.f90:2844–2845`); treat it as an unresolved implementation defect. The field reader's individual-node branch also writes `group%nodes(i)%nfield` using a loop variable; do not infer robust arbitrary-field support solely from accepted syntax. Modern boundary data should normally use the top-level analysis interface documented elsewhere.

Sources: `read_boundary_block:2661`, `read_load_block:2889`, `read_field_block:2985`.

## File inclusion, transformations, and crack controls

See [inclusions and approximation](inclusions-and-approximation.md) for `*INCLUDE`, `*SCALE`, `*SHIFT`, `*FLIP`, `*TRANSFORM`, `*BUILD`, `*TOLERANCE`, exclusions, and mesh-local crack controls. Those commands operate in the order they appear; later named-set generation sees the transformed coordinates.

## Practical validation

Before solving, compare declared capacities with actual and generated node/element totals, resolve every connectivity label, check positive element volume/Jacobian, inspect the material frame, and confirm every boundary/connection name identifies an existing participating cluster/set. A mesh that parses can still describe the wrong geometry, connectivity, or constitutive assignment.
