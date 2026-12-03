# Using the BSAM implementation interfaces

BSAM exposes a source-level Fortran implementation, a static `libbsam` build target, three supporting C++ crack libraries, and SHEFF interoperation. Its complete analysis interface is the input deck and executable driver. The procedure catalogue documents internal routines so developers can understand or extend the solver; callers of those routines must also establish the state normally created by the driver.

Start with the [routine index](../appendices/routine-index.md) for a symbol, or the [source API index](../source-api/README.md) for a file. The [input references](../reference/geometry-and-clusters.md) explain model construction without requiring direct library calls. The descriptions below interpret actual calling code; they do not define a new Python package, service, or portable full-solver C interface.

## Build and compatibility boundary

`bsam20/CMakeLists.txt` collects the files directly under `source/libbsam/*.f` and `*.f90` into a static `libbsam` target. It also links the ordinary, reduced-spacing, and tetrahedral crack libraries, OpenMP, Intel MKL, MPI where enabled, and selected SHEFF modules. The nested `source/libbsam/deprecated` tree is outside that source glob. Its routines are historical evidence and require separate integration before they can be treated as active code.

Fortran `.mod` interfaces, name mangling, compiler flags, default integer/real kinds, preprocessing options, and linked dependencies form part of the practical ABI. Build a custom driver with the same toolchain/configuration and link it through the existing CMake targets. A routine existing in a module does not by itself establish that arbitrary compiler-generated symbols are an installed stable binary API. Some source procedures are module-private and can only be called through their public parent operations unless the source is changed.

The code uses extensive module globals, pointer components, saved solver state, and C++ global entity lists. Calling analyses concurrently in one address space requires an explicit state/isolation design; the inspected driver does not create independent solver-context objects for arbitrary callers. An executable invocation naturally follows the intended lifecycle.

## The real analysis lifecycle

The driver is `source/bsam/mainf1.f90:program BSAM`. In execution order it:

1. Starts MPI through `mpi_util_start`, selects filenames/options and checks the local license through `VARNAM` on rank zero, broadcasts the input filename, and opens the input stream.
2. Calls `INP_INI` and `SOLVE_INI`; solver configuration is read on every participating rank.
3. On rank zero reads `UFUNCTION_INI`, `MOI_INI`, `IAP_INI`, `IBN_INI`, `CON_INI`, `TABLE_INI`, `STAT_DIST_INI`, `MAT_INI`, `FAI_INI`, `USF_INI`, and `CRK_INI`, in that order. `CRK_INI` receives the first boundary's `run_option`.
4. Broadcasts the number of boundary problems and calls `IBN_DIS(i)` for each one.
5. Closes the input stream, records final timing, and calls `mpi_util_stop`.

Input block lookup permits the physical deck order to differ from that initialization order. Direct routine callers must preserve semantic dependencies: for example, clusters/names must exist before boundary named-set resolution; constitutive/material/failure arrays must exist before element constitutive evaluation; the solver backend must be configured before solving.

The production boundary driver is a stateful incremental analysis, represented at a high level as:

```mermaid
flowchart TD
  A[Parsed cluster and boundary state] --> B[Assign crack twins and DOF maps]
  B --> C[Build interface connections and boundary constraints]
  C --> D[Set stage loads and current displacement state]
  D --> E[Evaluate element stresses and constitutive stiffness]
  E --> F[Assemble bulk and interface contributions]
  F --> G[Form constrained residual and linear system]
  G --> H[Solve displacement increment]
  H --> I[Update state and test convergence]
  I -->|iterate| E
  I -->|converged| J[Commit history and produce requested output]
  J --> K[Check crack insertion and next stage]
  K -->|new crack| B
  K -->|next load increment| D
```

The diagram omits branch-specific restart, G-control, contact, and fatigue logic. Exact order/conditions are in [IBN_DIS](../source-api/libbsam--ibn_dis-f90.md), [IBN_NONLINEAR](../source-api/libbsam--ibn_nonlinear-f90.md), and [IBN_FNM_NL](../source-api/libbsam--ibn_fnm_nl-f90.md). An isolated call to a constitutive or solve routine does not execute this lifecycle.

MPI participation also matters: `IBN_DIS` runs coordinated loops on all ranks, while rank zero performs most model work. A custom root driver cannot skip the matching non-root solver operations for distributed backends.

## Core modules and state ownership

| Module/domain | Main records or state | Purpose |
|---|---|---|
| `fe_types` | `fe_group`, `fe_node`, `fe_element`, twins, sets, selections, sections | Mesh geometry, connectivity, DOFs, constitutive integration data, results, and damage state. |
| `approx_m` | Global `iap` cluster array and `number_of_clusters` | Associates each named cluster with its `fe_group`, constitutive ID, orientation/crack metadata, and transformations. |
| `boundary_m` | Global `ibn` boundary-problem array | Participating cluster IDs, constraints, connections, load stages, iteration controls, solver/assembly arrays, and boundary history. |
| `constit_m`, `material_m`, `failure_m` | Constitutive, material, and failure definitions | Relates physical models and property arrays to bulk/interface evaluations. `material_m` also carries shared working variables. |
| `connections_m` | `connection_m2`, `connection_nodal`, `connection_surface` | Geometry search and coupling descriptions for the three supported connection families. |
| `solve_m` and solver wrappers | Backend configuration, solver controls | Chooses PARDISO, cluster PARDISO, or SHEFF backend paths. |
| `crack_m`, `fe_twins` | Crack arrays and node/element twins | Enrichment, crack zones, additional DOFs, and mapping as cracking evolves. |
| `sparse_matrix_m` and `mod_fe_matrix_operations` | `sparse_matrix_t`, sparse operations | Row-pointer/column-index/value storage and assembly/multiplication. |
| `file_io_m`, `input_m`, `output_m` | Open units, paths, input configuration, output records | Stateful input/output and result requests. |

Module names and filesystem names differ: several modules are grouped into legacy files such as `module3.f90`/`module4.f90`. Use the source catalogue to resolve the actual declaration.

## Fundamental FE data types

The following fields describe the main data flow. The complete declarations remain in [mod_fe_types.f90](../source-api/libbsam--mod_fe_types-f90.md).

| Type | Important fields and interpretation |
|---|---|
| `fe_group` | `nodes(:)`, `elements(:)`, actual counts, label lookup arrays, linked `nsets`/`elsets`, numbered `selections(:)`, sections, topology arrays, `stiff`, `loads`, `disps`, `reactions`, `Ku_NL`, damage vectors, tolerances, and crack metadata. It is a cluster-level container. |
| `fe_node` | User `label` versus internal `id`; `coord(:)`, `dof(:)`, prescribed displacement flags/values, loads, displacements, stress/strain arrays, local material directions, fiber volume, thermal/moisture values, twin/zone metadata, and adjacency. |
| `fe_element` | `etype`, user label/internal ID, nodal labels and resolved indices/pointers, DOFs, integration locations/weights, shape/Jacobian data, B matrices, constitutive matrices, element stiffness/internal forces, material directions, stress/strain results, failure measures, and history. |
| `fe_ntwin` / `fe_etwin` | Enriched node/element records for crack zones; carry their own DOFs and results while retaining parent links. They change the active DOF population and cannot be ignored by generic postprocessing. |
| `fe_nset` / `fe_elset` | Linked named sets with stored IDs and lists of **internal indices**. Their labels are separate from numbered selection IDs. |
| `fe_selection` | Numbered node- or element-based membership, up to ten associated set labels. Used by coupling/constraint helpers even when the input uses hierarchical set names. |
| `fe_section` | Layer material IDs, normalized thickness entries, stacking direction, and constant flag. |
| `fe_exclusion` | Linked box/plane/previous-crack eligibility rule, coordinates/normal/distance and inside flag. |

Three distinctions are essential for direct calls:

- A user node/element **label** can be sparse; its internal **index** is its position in `group%nodes`/`elements`. A **DOF number** is a further mapping and changes after crack twinning.
- A material ID references physical properties; a constitutive ID references a constitutive definition that can also specify failure/interface behavior.
- A named set resolves to a pointer, while its stored ID is used by numbered-selection consumers. The current boundary mapping requires `*SELECTION` entries establishing those IDs; see [numbered selections](../reference/geometry-and-clusters.md#numbered-selections).

Many arrays are Fortran pointers and do not automatically own independent storage after record assignment. `fe_CopyGroup(group1,group2)` consists of `group2=group1`: pointer components remain associated with the same targets. Mutating or deallocating the apparent copy can affect the original. Implement an explicit deep-copy design if independent mesh/state ownership is required.

## Mesh construction calls

| Procedure | Arguments and practical contract |
|---|---|
| `AllocateGroup(group,nnodes,nelems,nsel,nsect)` | Allocates capacity and defaults. `nnodes`/`nelems` include later generation; lookup tables support labels through 999999. It does not populate mesh entries or establish connectivity. |
| `AllocateNode(node,ndof,nstr,twin)` | Allocates/zeros a node's main arrays; normal 3D solids use `ndof=3`, `nstr=6`. The optional `twin` value is copied into a local flag with no further effect in the inspected body. |
| `AllocateElement(elem,etype)` | Dispatches topology-specific allocation using a valid element-type string and element pointer. |
| `fe_read_inputfile(cl_id,iUnit,group,orient_flag,cluster_name,cl_const)` | Reads an already opened mesh stream into a group and returns cluster metadata. The normal caller supplies all three optional metadata arguments; downstream use is not consistently guarded by `PRESENT`. |
| `fe_prelim_size(group)` | Assigns preliminary node/element DOF and equation sizes after input. It does not build the full boundary constraints or nonlinear system. |
| `fe_createtopology(group)` | Builds incidence lists, unique edges/facets, and surfaces from resolved `elem%inodes`. The implementation uses hexahedral work-array/four-node-face assumptions; verify suitability before using it for high-order tetrahedra. |
| `fe_FindNSET(group,label,nset,setid)` | Case-insensitive linked-list search. Returns a null pointer when absent; optional `setid` is the stored ID, not the linked-list ordinal. Test pointer association before dereferencing. |
| `fe_FindELSET(group,label,elset,setid)` | Equivalent element-set lookup. |

`update_elements` in `fe_input` is private and maps connectivity labels to indices/pointers plus element coordinate arrays. The input `*BUILD` and `*STOP` paths call it. A direct constructor must provide the equivalent resolved state before routines that dereference element nodes. `fe_update_elements` in `fe_module` is a different routine that advances element history/state; their similar names describe different operations.

The `AllocateNode` field path merits care: it allocates `field(10)` and then nullifies that pointer, so assigning arbitrary field data through the low-level reader does not have a demonstrated valid target in this snapshot. The generated catalogue shows the declarations; direct callers must inspect state initialization as well.

## Element calculation and assembly calls

Element-specific modules (`fe_elem_c3d8`, `fe_elem_c3d10`, and the other supported topologies) implement interpolation, stiffness, constitutive evaluation, failure and results. `fe_element_library` centralizes dispatch on `elem%etype`; dispatch cases differ by operation, so an element supported for elastic stiffness does not necessarily support every damage/output routine.

| Procedure | Meaning of arguments and behavior |
|---|---|
| `GetElementSize(etype,nsize,ifailed)` | Returns `nsize=(nsd,nen,nee,nint)`: spatial dimensions, nodes, element DOFs, integration points. Optional `ifailed` reports an unknown type; otherwise unknown types stop. |
| `fe_prebuild_elements(group)` | Evaluates geometry-dependent element data such as shape/Jacobian caches through per-element prebuild dispatch. Mesh coordinates/connectivity must be resolved. |
| `fe_build_elements(group,constit_id,deltaT,process_step)` | Builds each element's bulk stiffness and MIC contribution with the cluster constitutive ID, thermal change, and current process step. It loops in OpenMP. |
| `fe_build_element(elem,constit_id,deltaT)` | Per-element bulk build dispatcher. Some element variants' called signatures omit `deltaT`; inspect that branch before assuming thermal support is uniform. |
| `fe_special_assemble(group)` | Assembles group element/twin stiffness and force information with the current DOF map. The production driver calls it after bulk element construction. |
| `fe_build_element_results(boundary_id,group,constit_id,temp,ksyst,Failure_calc)` | With `Failure_calc=.false.`, evaluates stress/strain from `group%disps`; with true, evaluates failure measures. `ksyst` is a coordinate/result mode forwarded to supporting element routines. |
| `fe_element_results(boundary_id,elem,constit_id,temp,disps,ksyst)` | Dispatches one element's stress/strain evaluation; `disps` must cover every DOF referenced by that element and its applicable enrichment. |
| `fe_update_elements(boundary_id,group)` | Advances/records per-element history through `fe_update_element`; use the driver's convergence/history schedule rather than committing after every trial iterate. |
| `fe_CFV_damage_element(elem,output_id,fe_cfv_out)` | Updates damage/history using configuration indexed by `output_id` and CFV statistics indexed by `fe_cfv_out`. Both are record indices; the latter is not a Boolean output flag. The dispatch omits LC3D8. |

`IBN_FNM_NL` demonstrates the intended group-level order: standardize material directions once, copy the boundary displacement vector into each cluster, evaluate element results, build element stiffness/MIC contributions, assemble cluster matrices, and assemble global contributions. `IBN_NONLINEAR` and `IBN_DIS` add interfaces, residuals, constraints and iteration control.

The comments identify six-component result order as `xx, yy, zz, yz, xz, xy` in `fe_build_element_results`. Other routines can store tensors as full 3×3 matrices, PK2/Cauchy stress, material/global coordinates, or engineering shear conventions. Follow the selected element/constitutive implementation; array length six alone does not identify strain/stress measure or frame. `Geo_nl` can change the constitutive kinematic path.

## Search, surface interpolation, and coupling

`fe_selection_to_doflist(group,sel_label,icomp,sel_list,nsel,values)` converts a numbered node selection into active DOFs, including applicable node twins. `icomp` accepts `1,2,3,12,13,23,123`; `-1` selects DOFs indicated by node boundary flags and additionally returns their prescribed values. Although a comment lists zero, the implemented `SELECT CASE` treats it as invalid. The caller supplies enough storage for `sel_list` and `values`; assumed-size arrays do not perform automatic capacity management.

`fe_selection_to_coordint(group,sel_label,coord_int,pf,nsip,ref_int,crack_id,phantom,defc)` constructs surface integration points and three sparse interpolation matrices from a selected surface. `ref_int` controls surface integration refinement. `coord_int` is allocated/populated through a pointer, `nsip` reports the count, `pf(1:3)` represents component interpolation, `crack_id` supplies optional crack context, `phantom` chooses a crack-related surface mode, and `defc` selects current deformed geometry where supported.

`fe_reverse_locate(elem,nnsd,nnen,coord,xip,shp,tol,iter,defc,shp_lin)` finds natural coordinates and shape functions for a spatial point. `coord` is the length-valued point, `xip` is the natural-coordinate output, `shp` is dimensionless interpolation of length `nnen`, and `iter` reports the applicable iterative search count. `defc` defaults false; optional `shp_lin(4)` supplies the corner-linear tetrahedral functions in the supported tetrahedral path. Defaults and iteration behavior vary by element type.

The source has both SHEFF and VTMS coordinate-to-interpolation helpers. `fe_coordint_to_pf_sheff` accepts `coord_int(12,nci)`, a selected region, search tolerance, candidate element list, three sparse PF matrices and initial-separation output `delta0(3,nci)`. These packed arrays contain algorithm-specific metadata in addition to spatial coordinates; preserve their exact source layout instead of assuming a generic `3×N` point cloud.

At boundary level, `ibn_connections(boundary_id,type60)` constructs coupling records: supported penalty paths first, then contact/nodal paths. See [connections](../reference/connections.md) for inputs and the parsed-but-unconstructed `-21` branch.

## Linear solver entry point

The main dispatcher is:

```fortran
root_solvers(solve_id,neq,ncoeff,LS,LSIND,RIG,DLOAD,ATERM,nrhs,control)
```

| Argument | Meaning |
|---|---|
| `solve_id` | Configured solver record index, selecting backend/options. |
| `neq` | Number of reduced equations; matrix is `neq×neq`. |
| `ncoeff` | Stored matrix coefficient count. |
| `LS` | Row starts for sparse storage, with sentinel at `neq+1`. |
| `LSIND` | Column index associated with each stored coefficient. |
| `RIG` | Stiffness/tangent values in the same order as `LSIND`. |
| `DLOAD` | Right-hand side/residual vector(s). Its physical unit is force for ordinary mechanical equilibrium. |
| `ATERM` | Output solution/displacement increment vector(s), normally length-valued. |
| `nrhs` | Number of right-hand sides; check backend-specific support. |
| `control(4)` | Optional backend lifecycle flags; omitted values default to all ones. Exact phase behavior is in the backend wrapper. |

The Fortran signature uses legacy one-element array declarations such as `LS(1)` and `RIG(1)` while downstream routines access the actual longer buffers. The catalogue faithfully records those declarations; they do not mean callers can provide a single coefficient for an arbitrary matrix. Use the actual dimensions from `neq`, `ncoeff`, and `nrhs`, and preserve the source's one-based indexing and symmetric-storage conventions for the chosen backend.

The current dispatcher contains `pardiso`, `cpardiso`, and `sheff` cases. A prose comment claiming only two solvers is older than that dispatch. Non-root MPI ranks participate through `non_root_solvers`. `fe_solver:fe_solve2(group)` is a testing-oriented helper that copies an assembled group matrix into its own PARDISO solve and writes `group%disps`; it omits the complete boundary/nonlinear analysis protocol.

Sources: [solvers.f90](../source-api/libbsam--solvers-f90.md), [pardisoD.f90](../source-api/libbsam--pardisod-f90.md), [clusterD.f90](../source-api/libbsam--clusterd-f90.md), [mod_fe_solver.f90](../source-api/libbsam--mod_fe_solver-f90.md).

## C++ and Fortran interoperability

The crack implementation includes narrow `extern "C"` functions in `crack_library/source/CPreCrack.cpp` and the other crack-library variants. Windows exports such as `INIT` correspond to lowercase trailing-underscore names such as `init_` in the non-Windows branch. Scalar inputs are pointer arguments, consistent with the current Fortran calls.

For the ordinary hexahedral crack library, `INIT(n,e,Hex,Nod,v1,v2,opt,min)` creates one cluster entity: `n` nodes, `e` elements, `Hex` containing eight one-based node references per element, and packed triples of nodal coordinates/orientation vectors. The C++ wrapper converts connectivity to zero-based indices internally. `INIT_ELE` uses element-based direction triples. Follow the existing call sites and test driver for array layout; the library assumes the C integer/double layout chosen by this build.

Other wrappers insert/grow/remove cracks, set options, exchange nodal/element values, read/write crack state and delete the global entity list. They operate on library-global `Entity_list`; they do not accept a full BSAM model-context handle. C++ record/container pointers carry lifecycle ownership, and operations such as `CTypedPtrArray::RemoveAll` remove stored pointers without necessarily deleting targets. Match the existing creation/destruction protocol when extending these interfaces.

SHEFF interoperation uses an explicitly typed `ISO_C_BINDING` path. `connection_search_setup(boundary_id,connection_state)` packs mesh counts, coordinates and connectivity into `C_INT`/`C_DOUBLE` arrays and returns an opaque `C_PTR` from `create_state_from_mesh_info`. If the boundary's `defcoord` flag is true, current nodal displacement is added to the reference coordinates. Use the matching SHEFF handle lifecycle; a `C_PTR` is not interchangeable with a Fortran `fe_group` or a crack-library `CEntity*`.

Sources: [CPreCrack.cpp](../source-api/crack_library--source--cprecrack-cpp.md), [Entity.cpp](../source-api/crack_library--source--entity-cpp.md), [connection_search_setup.f90](../source-api/libbsam--connection_search_setup-f90.md); local test example `source/crack_library/test_CCrack/test_CCrack.f90`.

## Concrete BSAM–SHEFF interfaces

The first-party component `sheff_modules/first_party/bsam_sheff_interface` contains actual C++ interfaces, generated C wrappers and generated Fortran modules. These are part of the local BSAM integration and are included in the source catalogue. Their narrow services are connection search, linear solves, enriched mesh/data output, and license checking. They do not supply a general create-model/run-analysis context API for the entire solver.

| Fortran module | User-facing wrapper operations | Underlying C/C++ scope |
|---|---|---|
| `sheff_connection_mod` | `set_sheff_debug`, `create_state_from_mesh_info`, `create_surface_quadrature`, `find_connections`, `find_unique_set`, `destruct_state` | `SHE_connection_*` C symbols wrapping C++ namespace `connection`. |
| `sheff_solvers_mod` | `solve`, `solve_non_root` | `SHE_solvers_solve_bufferify` and non-root C wrappers around namespace `solvers`. |
| `sheff_output_mod` | Output/cluster initialization, set transfer, twin geometry, field registration/population, finalization | `SHE_output_*` symbols wrapping namespace `output`. |
| `sheff_license_mod` | `check_license(bsam20_version_number)` | `SHE_license_check_license`, taking the version as `real(C_DOUBLE),value`. |
| `sheff_mod` | Empty module shell in this snapshot | Generated root namespace container. |

The generated wrappers identify Shroud 0.13.0 in their headers. Fortran-friendly functions handle character lengths and return allocatable arrays. Lower-level `c_*_bufferify` operations accept explicit lengths and Shroud descriptors. C++ declarations live under `include/bsam_sheff_interface/{Connection,Solvers,Output,License}.h`; implementation bodies and generated `wrapsheff_*` files establish the exact actual behavior and ABI.

### Connection state and mesh packing

`create_state_from_mesh_info(n_clusters,n_nodes_per_cluster,nodes,n_elements_per_cluster,element_connectivities,n_nodes_per_element_by_cluster)` returns a `C_PTR`. Integer quantities use `C_INT`; real coordinates use `C_DOUBLE`. The arrays are packed as follows:

- `n_nodes_per_cluster` and `n_elements_per_cluster` have `n_clusters` entries.
- `nodes` contains coordinate triples `(x,y,z)` for every node of cluster 1, then cluster 2, and so on: `3*sum(n_nodes_per_cluster)` values.
- `element_connectivities` concatenates each cluster's elements, using its declared nodes-per-element count. Values are **one-based local node positions**; `Connection.cpp` subtracts one. Sparse arbitrary user labels must first be mapped to local positions.
- `n_nodes_per_element_by_cluster` has one value per cluster. `Connection.cpp` infers supported geometry from 4, 8, 10, or 20 nodes per element and assumes a common topology/count within a cluster. This 20-node search capability does not establish a corresponding BSAM bulk `C3D20` dispatch.

The local `connection_search_setup` currently packs `elem%nodelabels` directly and selects a cluster's topology from its first element. Consequently noncontiguous labels, an empty cluster, or mixed topologies within one cluster need particular scrutiny: the helper has not demonstrated the label remapping/mixed-type support a generic API caller might expect. Use dense matching local labels for an unambiguous direct integration and verify the produced search mesh.

The state owns a copy of mesh/search structures; release it with `destruct_state(state)` after all searches. `set_sheff_debug` affects shared debug-file settings rather than only one state. These wrapper functions are implementation interfaces, and their return/status values must be checked against the actual selected code path.

### Surface quadrature and point-to-element search

`create_surface_quadrature(state,surface_cluster_index,n_nodes_in_surface_set,nodes_in_surface_set,...)` uses a **one-based cluster index** and **one-based node positions**. A volume-element face belongs to the selected surface only when all its face nodes are in the supplied node set. It returns an integer status plus:

| Output | Size and meaning |
|---|---|
| `n_surface_quad_points` | Integer quadrature count, denoted `q` below. |
| `parent_element_for_quad_points` | `q` one-based parent volume-element positions. |
| `parent_element_parametric_coord_for_quad_points` | `3*q` natural-coordinate values, packed in triples. |
| `coordinates_for_quad_points` | `3*q` global length-valued coordinate values. |
| `jxw_term_for_quad_points` | `q` surface-Jacobian-times-weight terms, with area units. |
| `normals_for_quad_points` | `3*q` outward-normal components, packed in triples. |

`find_connections(state,n_points,points,n_clusters_to_check,clusters_to_check,search_tolerance,...)` searches packed point triples against the listed one-based clusters. The C++ header defines `search_tolerance` in the **element parametric coordinates**, so it is dimensionless; it is not a distance in meters/inches. The result can contain several connected elements for one point, especially at shared boundaries.

The body returns `connection_cluster_offsets` of length **`n_clusters_to_check+1`**. Its entries are one-based starts and its final entry is `n_connections+1`. `connection_point_indices` and `connected_element_indices` each have `n_connections` one-based positions; `parametric_coordinates_in_connected_elements` has `3*n_connections` values. This body-derived length corrects the shorter count stated in the older `Connection.h` output comment. Connection range `j` is the half-open interval from offset `j` to offset `j+1` before translation to a language's array conventions.

`find_unique_set(n_values,values,n_unique_values,unique_values)` returns the sorted distinct integer values and their count, with zero success status in the shown C++ implementation. It operates on integer values only and does not validate cluster/node references.

### Linear solver wrapper

`sheff_solvers_mod:solve` accepts backend, solver and preconditioner names; relative tolerance; maximum iterations; PETSc/debug option strings; row count; CSR starts, columns and coefficients; RHS; and an allocatable `real(C_DOUBLE)` solution output. The Fortran wrapper sends string lengths explicitly, invokes the C buffer wrapper, allocates the returned size, and copies the C++ vector.

The CSR pointer arguments in the Fortran-friendly wrapper are declared scalar. Existing BSAM callers pass the **first element of a contiguous array**; the C++ side interprets the address as the full buffer. Supply `n_rows+1` row starts and the required coefficient/column buffers. In the MKL path `nnz=row_starts[n_rows]-1` and matrix storage is marked `SYMMETRIC_UPPER`; generic zero-based or full unsymmetric CSR is not interchangeable with this convention. The wrapper handles one RHS vector; the higher `root_solvers` `nrhs` argument does not create a multiple-RHS wrapper here.

`solve_non_root` takes the backend/settings strings and tolerances/iteration limit without root CSR data; it supplies matching distributed participation. Whether a named backend/preconditioner is available depends on the linked SHEFF build and selected implementation.

### Output object lifecycle and indexing

The output wrapper uses an opaque output object returned by `init_output(n_clusters,filepath)`. Its normal sequence is:

1. Initialize the output object.
2. Call `init_cluster` for each cluster, supplying cluster ID, enriched node count, enriched element count, and nodes per element.
3. Call `end_init_cluster` once all cluster capacities are established.
4. Transfer node/element sets, node/element twin geometry/connectivity, and registered result fields.
5. Call `finalize_output` after all data is transferred so the actual file I/O occurs.

`cluster_id`, `node_twin_id`, `element_twin_id`, parent IDs, and connectivity are **one-based**. Registered result `data_index` values from `init_float_node_data`, `init_int_node_data`, and `init_float_element_data` are **zero-based**. Keep those conventions distinct.

`set_node_twin_info` supplies a coordinate triple and parent ordinary-node ID for each output twin. `set_element_twin_info` supplies connectivity in output **twin IDs**, plus its parent ordinary-element ID. Unenriched nodes/elements still appear with matching parent/twin identity. Named set APIs take twin-ID lists, so sending only original IDs for an enriched mesh loses members or references the wrong output object.

The local `Output.cpp:add_element_set` body additionally subtracts `global_element_index_offsets_by_cluster[i]` using the membership-loop index `i`, whereas the header describes one-based twin IDs. This is an unresolved indexing concern in element-set export, especially for multiple clusters or longer lists; the documented one-based convention alone does not establish that this conversion works for arbitrary sets.

Field registration takes a human-readable label, component-name array, and component count. Setter calls transfer exactly that many real or integer values for one node/element twin. The C++ header marks cluster initialization, set addition and field registration as serial/thread-unsafe, while individual twin/data setters are documented thread-safe after initialization. Preserve that initialization boundary during parallel output.

### Memory transfer between languages

Returned C++ vectors are represented temporarily by `SHE_SHROUD_array` descriptors, which include an address, element length, size/rank metadata, and a destructor capsule. The Fortran-friendly wrapper allocates a Fortran target and invokes `SHE_ShroudCopyArray`; `utilsheff.cpp` copies the data and destroys the temporary C++ vector. The resulting Fortran allocatable array belongs to the Fortran caller. Do not retain the temporary descriptor address as persistent result storage or destroy the same capsule again.

Opaque search/output handles have their own lifecycles, separate from returned vector buffers and Fortran pointer components. This distinction is necessary when adding C/Python bindings around these narrow wrappers.

All of the preceding wrapper contracts are based on the local first-party component snapshot. The repository evidence records file hashes because a top-level BSAM commit alone does not identify uncommitted changes in an included submodule.

## Results and verification responsibilities

Element result evaluation precedes nodal averaging/output. `fe_build_nodal_results` and `fe_build_node_twin_results` have different purposes: enriched node twins can carry distinct stress/strain states on opposite crack sides, so averaging them into one ordinary node loses the discontinuity. `fe_vol_avg(group,stress,strain,volume)` forms volume-weighted six-component averages from element averages and divides by total volume; a zero-volume group is invalid for that operation.

A direct-call experiment should validate at least label/DOF maps, positive element geometry, constitutive/material resolution, constraints eliminating rigid modes, residual equilibrium and relevant history/energy behavior. Calling a routine without a crash establishes only that the supplied memory/state passed that code path. The documentation's source-derived signatures and snippets have not all been exercised as independent library integrations.
