# `source/libbsam/mod_fe_types.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `2abed091468a69652a6cf7f841e1c2fed464bb545cbd647aa9925ac7b3737b7a`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 41 | `type fe_section` |
| 58 | `type fe_node` |
| 139 | `type fe_ntwin` |
| 180 | `type fe_nodepointer` |
| 191 | `type fe_element` |
| 341 | `type fe_etwin` |
| 406 | `type fe_elset` |
| 420 | `type fe_nset` |
| 434 | `type fe_selection` |
| 448 | `type fe_exclusion` |
| 467 | `type fe_group` |
| 562 | `type fe_crack` |
| 576 | `type fe_surface` |
| 588 | `type fe_edge` |
| 598 | `type fe_facet` |
| 611 | `type fe_segment` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `fe_section`

Declaration at line 41: `type fe_section`.

| Line | Member declaration | Source comment |
|---|---|---|
| 42 | `integer                                 :: id` | Not documented. |
| 43 | `logical                                 :: const` | Not documented. |
| 44 | `character(len=20)                       :: label` | Not documented. |
| 45 | `integer                                 :: nlayers` | Not documented. |
| 46 | `integer, pointer                        :: material(:)` | Not documented. |
| 47 | `real(8), pointer                        :: thickness(:)` | Not documented. |
| 48 | `integer                                 :: direction` | Not documented. |

### `fe_node`

Declaration at line 58: `type fe_node`.

| Line | Member declaration | Source comment |
|---|---|---|
| 60 | `logical                     :: active = .false.` | a flag that indicates whether the node is active in the model |
| 62 | `integer                     :: label` | the label assigned to the node |
| 63 | `integer                     :: id` | The id is the index number in the list of indices (order of creation) |
| 64 | `integer                     :: cnt_elem` | A counter to tell how many elements this node is attached to |
| 65 | `integer                     :: ndof` | number of dof at this node |
| 66 | `integer                     :: nstr` | number of stress components |
| 67 | `integer                     :: nfield` | number of field variables |
| 70 | `logical                     :: log` | a dummy flag used in the crack region routines |
| 72 | `logical, pointer            :: bcflag(:)` | A flag to trigger boundary conditions |
| 73 | `real(8), pointer            :: bcvalue(:)` | Value of the prescribed dof |
| 74 | `real(8), pointer            :: loads(:)` | Loads to be applied on this node |
| 75 | `real(8), pointer            :: disp(:)` | Displacements at the node |
| 76 | `integer, pointer            :: dof(:)` | a listing of the degrees of freedom associated with this node |
| 77 | `real(8), pointer            :: coord(:)` | The 3 coordinates of the node |
| 78 | `real(8), pointer            :: field(:)` | field variables for a node |
| 80 | `real(8), pointer            :: eps(:)` | the strain tensor |
| 81 | `real(8), pointer            :: sig(:)` | the stress tensor |
| 82 | `real(8)                     :: dmg_mic` | damage parameter associated with mic |
| 83 | `real(8)                     :: dmg_delam` | damage parameter associated with delamination |
| 84 | `real(8)                     :: fail_crit` | value of the failure criteria (if calculated) |
| 85 | `real(8)                     :: dmg_fiber` | value of the fiber failure criteria (if calculated) |
| 86 | `real(8)                     :: volume` | volume associated with the node |
| 88 | `logical                     :: twinned  =.false.` | flag designating the node as a twinned node |
| 89 | `logical                     :: proximal1` | nodes representing boundaries between proximal1 and proximal2 elements |
| 90 | `logical                     :: proximal2` | nodes representing boundaries |
| 91 | `integer                     :: ntwins` | number of twins of this node |
| 92 | `integer                     :: zone` | the zone number of the original node, by default = 0 |
| 93 | `real(8), dimension(200)     :: h` | values of the regularized step function at the node |
| 94 | `real(8), dimension(200)     :: distf` | values of signed distance functions (one value for each crack_id) at the node //BMV// |
| 95 | `type(fe_ntwin), pointer     :: twins` | first twin in a sequence of twins |
| 96 | `logical                     :: dofset` | a flag indicating a node's dof have been set |
| 98 | `real(8)                     :: loc1(3)` | local 1-direction for material |
| 99 | `real(8)                     :: loc2(3)` | local 2-direction for material |
| 100 | `integer                     :: averaged_orientation_count` | used in averaging nodal orientations from elements (see elem_prebuild) |
| 101 | `real(8)                     :: fiber_volume` | fiber volume at node |
| 103 | `integer                     :: crack_insertion` | crack insertion location |
| 105 | `type(fe_box)                ::  elements` | a box containing the index numbers for all the attached elements |
| 106 | `type(fe_box)                ::  segments` | a box containing the index numbers for all the attached segements |
| 107 | `type(fe_box)                ::  facets` | a box containing the index numbers for all the attached facets |
| 109 | `logical                     :: exclude_from_results` | Not documented. |
| 112 | `real(8)                     :: moisture, temper` | Percent moisture content in the node & temperature 06/24/25 EVI |
| 115 | `integer                     :: zt, previous_zt` | Not documented. |
| 116 | `integer, dimension(200)     :: zones` | Not documented. |
| 117 | `integer, dimension(200)     :: fai_for_zones` | Not documented. |
| 118 | `real(8), dimension(3,200)   :: norm_for_zone` | Not documented. |
| 119 | `real(8)                     :: Hfunz` | this is a combined h*10*zone value for output. Defined in  fe_twin_pair_element_1 |
| 120 | `real(8), allocatable        :: damg_zone(:)` | nodal mic damege for each zone |
| 121 | `integer                     :: output_zone_loc` | Not documented. |
| 124 | `real(8), pointer            :: epsxyz(:)` | the strain tensor in global coordinates |
| 125 | `real(8), pointer            :: eps123(:)` | the strain tensor in local coordinates |
| 126 | `real(8), pointer            :: sigxyz(:)` | the stress tensor in global coordinates |
| 127 | `real(8), pointer            :: sig123(:)` | the stress tensor in local coordinates |
| 128 | `real                        :: max_mic` | maximum MIC damage variable across all zones |

### `fe_ntwin`

Declaration at line 139: `type fe_ntwin`.

| Line | Member declaration | Source comment |
|---|---|---|
| 140 | `integer                     :: id` | an id that uniquely identifies the twin (in the order of creation) |
| 142 | `type(fe_node), pointer      :: parent` | the parent from which the twin inherits its properties |
| 143 | `integer                     :: zone` | the zone number of the twinned node |
| 144 | `type(fe_ntwin), pointer     :: next` | the next twin in the sequence |
| 145 | `integer                     :: ndof` | the number of degrees of freedom |
| 146 | `integer, pointer            :: dof(:)` | twinned degree of freedom numbers |
| 147 | `integer, pointer            :: olddof(:)` | twinned old degree of freedom numbers for initial values |
| 148 | `logical                     :: new` | a flag that is set to true when it the twin is created. |
| 150 | `real(8)                     :: hi` | step function coefficient |
| 151 | `logical                     :: h_out` | outputflag to keep this twin element Hi in the output for display |
| 152 | `real(8), pointer            :: norm_zone(:,:)` | MIC normal in the zone |
| 154 | `integer                     :: zones(100)` | the zone numbers of the twinned node, EVI 07/27/2025 |
| 155 | `real(8)                     :: h(100)` | the corresponding step functions |
| 158 | `real(8), pointer                    :: eps(:,:)` | the strain tensor at each node, global coordinates |
| 159 | `real(8), pointer                    :: eps_log(:,:)` | the strain [logarithmic?] tensor at each node |
| 161 | `real(8), pointer                    :: sig(:,:)` | the stress tensor at each node, global coordinates |
| 164 | `integer                     :: cnt_elem` | A counter to tell how many elements this node is attached to |
| 165 | `real(8), pointer            :: epsxyz(:)` | the strain tensor in global coordinates |
| 166 | `real(8), pointer            :: eps123(:)` | the strain tensor in local coordinates |
| 167 | `real(8), pointer            :: sigxyz(:)` | the stress tensor in global coordinates |
| 168 | `real(8), pointer            :: sig123(:)` | the stress tensor in local coordinates |
| 169 | `real                        :: max_mic` | maximum MIC damage variable across all zones |
| 170 | `real                        :: dmg` | dmg_fiber value from across for node |

### `fe_nodepointer`

Declaration at line 180: `type fe_nodepointer`.

| Line | Member declaration | Source comment |
|---|---|---|
| 181 | `type(fe_node), pointer      :: node` | the node in a nodes collection |

### `fe_element`

Declaration at line 191: `type fe_element`.

| Line | Member declaration | Source comment |
|---|---|---|
| 194 | `integer                             :: label` | the label given to the element for user access |
| 195 | `integer                             :: id` | The id of the element number (order of creation) |
| 196 | `character(Len=6)                    :: etype` | The type of the element |
| 197 | `type(fe_section), pointer           :: section` | The section for this element |
| 198 | `logical                             :: active = .false.` | a flag indicating that this element is active in the model |
| 199 | `logical                             :: excluded` | excluded from failure calculations |
| 200 | `logical                             :: exclude_from_results` | Not documented. |
| 201 | `logical, pointer                    :: ipx(:)` | A flag list indicating whether an integration point has been excluded (true) or not excluded (false) as a failure location |
| 202 | `integer                             :: nint` | number of integration points |
| 203 | `integer                             :: nsd` | number of spatial dimensions |
| 204 | `integer                             :: nen` | number of element nodes |
| 205 | `integer                             :: nver` | number of vertices tetrahedral /bmv/  |
| 206 | `integer                             :: nee` | number of element equations |
| 207 | `integer                             :: nstr` | number of components in stress tensor |
| 208 | `integer                             :: nef` | number of element facets |
| 209 | `integer                             :: nnf` | number of nodes on each facet |
| 210 | `integer, pointer                    :: dof(:)` | global degree of freedom associated with each equation |
| 211 | `integer, pointer                    :: ipid(:)` | global integration point id's -- INSIDE CLSUTER |
| 212 | `integer, pointer                    :: ipidH(:)` | global integration point id's -- in all clusters for History_MIC |
| 213 | `real(8)                             :: radius` | radius? |
| 214 | `real(8)                             :: volume` | total volume of element |
| 215 | `real(8), dimension(9)               :: inertia` | the six inertial products xx, yy, zz, xy, xz, and yz and three integrals of position x, y, and z |
| 218 | `integer, pointer                    :: segments(:)` | id's for attached segments |
| 219 | `integer, pointer                    :: facets(:)` | id's for attached facets |
| 222 | `integer, pointer                    :: nodelabels(:)` | The node labels for this element (user-specified node numbering scheme) |
| 223 | `integer, pointer                    :: inodes(:)` | The node index (internal node numbering scheme) |
| 224 | `type(fe_nodepointer), pointer       :: nodes(:)` | A pointer to the actual nodes of the element |
| 225 | `real(8), pointer                    :: x(:)` | the x-coordinates of the nodes (for direct access) |
| 226 | `real(8), pointer                    :: y(:)` | the y-coordinates of the nodes (for direct access) |
| 227 | `real(8), pointer                    :: z(:)` | the z-coordinates of the nodes (for direct access) |
| 228 | `real(8), pointer                    :: defx(:)` | the x-coordinates of the nodes after deformation (for direct access) |
| 229 | `real(8), pointer                    :: defy(:)` | the y-coordinates of the nodes after deformation (for direct access) |
| 230 | `real(8), pointer                    :: defz(:)` | the z-coordinates of the nodes after deformation (for direct access) |
| 231 | `real(8), dimension(3)               :: mid` | the middle of the element |
| 234 | `real(8), pointer                    :: isop(:,:)` | iso-parametric locations of integration points (nsd,nint) |
| 235 | `real(8), pointer                    :: isoa(:,:)` | iso-parametric locations of the nodes (nsd,nen) |
| 236 | `real(8), pointer                    :: shp(:,:)` | Shape functions at each integration point (nen,nint) |
| 237 | `real(8), pointer                    :: shp_lin(:,:)` | linear Shape functions at each integration point (nver,nint) tetrahedral /bmv/ |
| 238 | `real(8), pointer                    :: shp_inv(:,:)` | Inverse shape functions at each node (used to extrapolate results from ip to nodes) (nen,nint) |
| 239 | `real(8), pointer                    :: shl(:,:,:)` | Derivatives of shape functions wrt isoparamters at each integration point (nsd,nen,nint) |
| 240 | `real(8), pointer                    :: shg(:,:,:)` | Derivatives of shape functions wrt x, y, and z at each integration point (nsd,nen,nint) |
| 241 | `real(8), pointer                    :: bmat(:,:,:)` | The strain-displacement matrix (nstr, nee, nint) -direct |
| 242 | `real(8), pointer                    :: bmat_mat(:,:,:)` | The strain-displacement matrix (nstr, nee, nint) for the material part of the TL formulation |
| 243 | `real(8), pointer                    :: bmat_NL(:,:,:)` | The nonlinear strain-displacement matrix (9, nee, nint) used to create the geometric tangent stiffness matrix |
| 244 | `real(8), pointer                    :: jac(:)` | jacobian at each integration point |
| 245 | `real(8), pointer                    :: gwt(:)` | gauss weights at each integration point |
| 246 | `real(8)                            :: strain_invariant1` | Not documented. |
| 249 | `real(8), pointer                    :: orient(:,:)` | the material orientation matrix for the element |
| 250 | `real(8), pointer                    :: mcsi(:,:,:)` | the material orientations of the elements' integration points, static (initial, input data) (nsd,nsd,nint) |
| 252 | `real(8), pointer                    :: mcsu(:,:,:)` | the material orientations of the elements' integration points, updated by stretch only (nsd,nsd,nint) |
| 253 | `real(8), pointer                    :: mcsr(:,:,:)` | the material orientations of the elements' integration points, updated by rotation only (nsd,nsd,nint) |
| 254 | `real(8), pointer                    :: cmat(:,:,:)` | the material properties matrices, in global coordinates, at the elements' integration points (nstr,nstr,nint) |
| 255 | `real(8), pointer                    :: elstif(:,:)` | the element stiffness matrix |
| 256 | `real(8), pointer                    :: elstif_NL(:)` | the nonlinear internal force K(u) |
| 257 | `real(8)                             :: fiber_volume` | fiber volume for the element added May 9, 2018 /bmv/ |
| 258 | `logical                             :: orient_flag=.false.` | orientation input flag: .false. if defined @ nodes, .true. if defined @ elements added May 9, 2018 /bmv/ |
| 261 | `real(8), pointer                    :: displacements(:)` | the element nodal displacements 12/22/2107 need for verification |
| 262 | `real(8), pointer                    :: du123dx123_int(:,:,:)` | derivative du/dx almost same as Def grad but no 1 on diagonal |
| 263 | `real(8), pointer                    :: deformation_gradient_int(:,:,:)` | the dformation gradient at each integration point |
| 264 | `real(8), pointer                    :: epsi(:,:)` | the strain tensor at each integration point, global coordinates |
| 265 | `real(8), pointer                    :: eps123i(:,:)` | the strain tensor at each integration point, local coordinates |
| 266 | `real(8), pointer                    :: eps(:,:)` | the strain tensor at each node, global coordinates |
| 267 | `real(8), pointer                    :: eps123(:,:)` | the strain tensor at each node, local coordinates |
| 268 | `real(8), pointer                    :: eps_log(:,:)` | the strain [logarithmic?] tensor at each node |
| 269 | `real(8), pointer                    :: epsp(:,:)` | Eps_pl(t=t(n)) & back stresses at t(n) at each integration point, global coordinates |
| 270 | `real(8), pointer                    :: eqvp(:)` | Accumulated plastic strain at each integration point |
| 271 | `real(8), pointer                    :: hist2(:,:)` | 2d history variable |
| 272 | `real(8), pointer                    :: hist1(:)` | 1d history variable |
| 275 | `real(8), pointer                    :: force(:)` | the element forces |
| 276 | `real(8), pointer                    :: sig_int(:,:)` | the stress tensor at each integration point, global coordinates |
| 277 | `real(8), pointer                    :: sig123_int(:,:)` | the stress tensor at each integration point, local coordinates |
| 278 | `real(8), pointer                    :: sig(:,:)` | the stress tensor at each node, global coordinates |
| 279 | `real(8), pointer                    :: sig123(:,:)` | the stress tensor at each node, local coordinates |
| 280 | `real(8), pointer                    :: sig_pk2_int(:,:)` | the PK2 stress tensor at each integration point, global coordinates |
| 281 | `real(8), pointer                    :: sig123_pk2_int(:,:)` | the PK2 stress tensor at each integration point, local coordinates |
| 282 | `real(8), pointer                    :: sig_pk2(:,:)` | the PK2 stress tensor at each node, global coordinates |
| 283 | `real(8), pointer                    :: sig123_pk2(:,:)` | the PK2 stress tensor at each node, local coordinates |
| 286 | `real(8), pointer                    :: stg(:,:)` | the compacted non mechanical stress vector at each integration point, global coordinates |
| 287 | `real(8), pointer                    :: stl(:,:)` | the compacted non mechanical stress vector at each integration point, local coordinates |
| 288 | `real(8), pointer                    :: etg(:,:)` | the compacted non mechacnical strain vector at each integration point, global coordinates |
| 289 | `real(8), pointer                    :: Enm123(:,:)` | the compacted non mechacnical strain vector at each integration point, local coordinates (nstr,nint) |
| 292 | `real(8), pointer                    :: eps_avg(:)` | the volume averaged strain tensor for the element |
| 293 | `real(8), pointer                    :: sig_avg(:)` | the volume averaged stress tensor for the element |
| 296 | `real(8), pointer                    :: dmg(:)` | values of the damage variable at each integration point, updated at every increment |
| 297 | `real(8), pointer                    :: fail_crit(:,:)` | value of the failure criteria (if calculated) at nodes |
| 298 | `real(8), pointer                    :: fail_criti(:,:)` | value of the failure criteria (if calculated) at integration points |
| 299 | `real(8), pointer                    :: fail_norm(:,:,:)` | value of the failure criteria (if calculated) at integration points |
| 300 | `real(8), pointer                    :: dmg_fiber(:)` | history of damage updated at the end of the iteration loop |
| 301 | `real(8), pointer                    :: fiber_histi(:)` | history of damage updated at the end of the iteration loop |
| 304 | `logical                             :: twinned` | A flag indicating whether an element has been twinned |
| 305 | `integer                             :: crack_insertion` | This element got a crack inserted now |
| 306 | `integer                             :: ntwins` | number of twins |
| 307 | `type(fe_etwin), pointer             :: twins` | all the twins of this element |
| 308 | `logical                             :: allow_twins = .true.` | /bmv/ a flag indicating that this element may not twin (can change during simulation, unlike allow_cracks) |
| 309 | `logical                             :: allow_cracks` | a flag indicating that this element may not crack |
| 310 | `logical                             :: cracked = .false.` | a flag to indicate this element has a crack |
| 311 | `logical                             :: adjacent` | a flag to indicate this element is adjacent to a cracked element |
| 312 | `logical                             :: proximal1` | first expansion from adjacent elements |
| 313 | `logical                             :: proximal2` | second expansion from adjacent, expansion from proximal1 |
| 314 | `logical                             :: dofset` | a flag indicating an element's dof have been set |
| 315 | `real(8), dimension(3)               :: n_crk, n_crk_stress` | crack normals /BMV/ |
| 316 | `real(8)                             :: d_crk` | flag 0: do not grow crack, 1: grow crack /BMV/ |
| 318 | `integer                             :: dof_twins` | tottal dof in twins |
| 320 | `real(8), allocatable                :: czm_mic(:,:), mic_load(:)` | Mic cohesive matrix (dof_twins)^2 |
| 321 | `integer, allocatable                :: indx_mic(:)` | gdof index for the czm_mic (dof_twins) |
| 324 | `integer                             :: zt` | total zone in twins |
| 325 | `integer, allocatable                    :: twin_zones(:,:)` | table of the zones of twins |
| 326 | `real(8), allocatable                    :: damg_zones(:,:,:)` | table of the zones of twins |
| 328 | `logical                                 :: bernstein` | 03/02/23 EVI flag for Bernstein shape functions in C3D10 |
| 330 | `real(8), allocatable                    :: lump_mass(:)` | 02/17/24 Lump_mass matrix(vector) |

### `fe_etwin`

Declaration at line 341: `type fe_etwin`.

| Line | Member declaration | Source comment |
|---|---|---|
| 342 | `type(fe_element), pointer               :: parent` | the parent from which the twin inherits its properties |
| 343 | `type(fe_etwin), pointer                 :: next` | the next twin in the sequence |
| 344 | `integer                                 :: nint` | Not documented. |
| 345 | `integer                                 :: nsd` | dof per node |
| 346 | `integer                                 :: nee` | number of dof |
| 347 | `integer                                 :: nver` | number of vertices tetrahedral /bmv/ |
| 348 | `integer                                 :: nen` | number of nodes |
| 349 | `integer                                 :: nstr` | Not documented. |
| 350 | `real(8)                                 :: volume` | total volume of element |
| 351 | `integer, pointer                        :: dof(:)` | twinned degree of freedom numbers |
| 352 | `integer                                 :: zone` | the zone number of the twinned node |
| 353 | `real(8), pointer                        :: hi(:)` | the value of the step function in the integration points |
| 354 | `real(8), pointer                        :: hi_n(:)` | the value of the step function in the nodes - coefficient of s.f. |
| 355 | `real(8), pointer                        :: bmat_mat(:,:,:)` | The strain-displacement matrix (nstr, nee, nint) for the material part of the TL formulation |
| 356 | `real(8), pointer                        :: elstif(:,:)` | the element stiffness matrix (of the twin) |
| 357 | `real(8), pointer                        :: elstif_NL(:)` | the nonlinear internal force K(u) |
| 358 | `real(8), pointer                        :: force(:)` | the associated force vector due to initial strains |
| 359 | `integer, pointer                        :: nodes(:)` | contains the ids of each node may also be the ids of the node twins |
| 360 | `real(8), pointer                        :: stg(:,:)` | the compacted non mechanical stress vector at each integration point, global coordinates |
| 361 | `real(8), pointer                        :: Enm123(:,:)` | the compacted non mechacnical strain vector at each integration point, local coordinates (nstr,nint) |
| 363 | `real(8), pointer                        :: epsi(:,:)` | the element strain in global in the int points (comp, point) (of the twin) |
| 364 | `real(8), pointer                        :: eps123i(:,:)` | the element strain in local in the int points (comp, point) (of the twin) |
| 365 | `real(8), pointer                        :: sig_int(:,:)` | The elem stess in glogbal coord |
| 366 | `real(8), pointer                        :: sig123_int(:,:)` | The elem stress in local coord |
| 367 | `real(8), pointer                        :: sig_pk2_int(:,:)` | the PK2 stress tensor at each integration point |
| 368 | `real(8), pointer                        :: sig123_pk2_int(:,:)` | the PK2 stress tensor at each integration point |
| 371 | `real(8), pointer                        :: eps(:,:)` | the element strain in global in the int points (comp, point) (of the twin) |
| 372 | `real(8), pointer                        :: eps123(:,:)` | the element strain in local in the int points (comp, point) (of the twin) |
| 373 | `real(8), pointer                        :: sig(:,:)` | Not documented. |
| 374 | `real(8), pointer                        :: sig123(:,:)` | Not documented. |
| 375 | `real(8), pointer                        :: sig_pk2(:,:)` | the PK2 stress tensor at each integration point |
| 376 | `real(8), pointer                        :: sig123_pk2(:,:)` | the PK2 stress tensor at each integration point |
| 378 | `real(8), pointer                        :: deformation_gradient_int(:,:,:)` | the dformation gradient at each integration point |
| 379 | `real(8), pointer                        :: du123dx123_int(:,:,:)` | derivative du/dx almost same as Def grad but no 1 on diagonal |
| 380 | `real(8), pointer                        :: cmat(:,:,:)` | the material properties matrices, in global coordinates, at the elements' integration points (nstr,nstr,nint) |
| 381 | `real(8), pointer                        :: dmg(:)` | the fiber damage varible in the twin - experiment |
| 382 | `real(8), pointer                        :: fiber_histi(:)` | fiber failure damage variable history updated in out-50 |
| 384 | `real(8), allocatable                    :: norm_zone(:,:)` | normal vector MIC in the nodes |
| 386 | `integer                                 :: zt,ztmax` | Not documented. |
| 387 | `integer, allocatable                    :: zones(:),zones_n(:,:),fai_for_zones(:)` | Not documented. |
| 388 | `real(8), allocatable                    :: hz_n(:,:)` | the step functions of the zones in the nodes (1...zt, node=1),( ...zt, node=2),....  |
| 389 | `real(8), allocatable                    :: dam_mic(:,:)` | Not documented. |
| 391 | `integer, allocatable                    :: loc_dof(:)` | doof inside the elemen among all twins |
| 392 | `real*8, allocatable                     :: displ(:,:)` | Not documented. |
| 394 | `integer                                 :: order` | order of the twin among twins of this element |
| 396 | `real(8), allocatable                    :: lump_mass(:)` | 02/17/24 Lump_mass matrix(vector) |

### `fe_elset`

Declaration at line 406: `type fe_elset`.

| Line | Member declaration | Source comment |
|---|---|---|
| 407 | `integer                                 :: id` | The id of the element set |
| 408 | `character(len=20)                       :: label` | Not documented. |
| 409 | `type(fe_list)                           :: elements` | The element indices in the set |
| 410 | `type(fe_elset), pointer                 :: next => null()` | The next element set in the linked list |

### `fe_nset`

Declaration at line 420: `type fe_nset`.

| Line | Member declaration | Source comment |
|---|---|---|
| 421 | `integer                                 :: id` | The id of the node set |
| 422 | `character(len=20)                       :: label` | Not documented. |
| 423 | `type(fe_list)                           :: nodes` | The node indices in the set |
| 424 | `type(fe_nset), pointer                  :: next => null()` | the next node set in the list |

### `fe_selection`

Declaration at line 434: `type fe_selection`.

| Line | Member declaration | Source comment |
|---|---|---|
| 435 | `integer                                 :: id` | The id of the selection |
| 436 | `type(fe_list)                           :: members` | The index numbers of the members of the list (nodes or elements) |
| 437 | `integer                                 :: sel_type` | The selection type: 0 = nodes, 1 = elements |
| 438 | `integer                                 :: nlabels` | number of labels to contain |
| 439 | `character(len=20)                       :: labels(10)` | list of set labels |

### `fe_exclusion`

Declaration at line 448: `type fe_exclusion`.

| Line | Member declaration | Source comment |
|---|---|---|
| 449 | `real(8)                                 :: coord_1(3)` | the coordinates of the first point |
| 450 | `real(8)                                 :: coord_2(3)` | the coordinates of the second point |
| 451 | `logical                                 :: inside` | if true, inside region is excluded |
| 453 | `real(8)                                 :: distance` | used for the plane exclusion |
| 454 | `character(len=20)                       :: excl_type` | the type of exclusion |
| 457 | `type(fe_exclusion), pointer             :: next` | the next exclusion in the sequence |

### `fe_group`

Declaration at line 467: `type fe_group`.

| Line | Member declaration | Source comment |
|---|---|---|
| 468 | `integer                                 :: node_count = 0` | number of nodes in this group |
| 469 | `integer                                 :: elem_count = 0` | number of elements in this group |
| 471 | `integer                                 :: active_node_count` | number of active nodes |
| 472 | `integer                                 :: active_elem_count` | number of active elements |
| 474 | `integer                                 :: etwin_count = 0` | number of additional elements due to twinning |
| 475 | `integer                                 :: ntwin_count = 0` | number of additional nodes due to twinning |
| 476 | `integer                                 :: nset_count = 0` | number of node sets in this group |
| 477 | `integer                                 :: elset_count = 0` | number of element sets in this group |
| 478 | `integer                                 :: selection_count = 0` | number of selections |
| 479 | `integer                                 :: section_count` | number of selections |
| 481 | `integer                                 :: ip_count = 0` | number of (active) integration points |
| 483 | `integer                                 :: facet_count = 0` | number of idependent facets |
| 484 | `integer                                 :: segment_count = 0` | number of independent segments |
| 485 | `integer                                 :: surface_count = 0` | number of independent surfaces |
| 487 | `integer                                 :: dof_count = 0` | number of degrees of freedom in the model |
| 488 | `integer                                 :: eq_count = 0` | number of (element) equations in the model |
| 490 | `integer                                 :: dof_inactive = 0` | number of inactive degrees of freedom in the model |
| 491 | `integer,allocatable                     :: inactive_dof_list(:)` | list of inactive dof excluded in in ibn_Bconditions |
| 493 | `integer, pointer                        :: node_lookup(:)` | Lookups for nodes by labels |
| 494 | `integer, pointer                        :: node_labels(:)` | The user-defined node labels |
| 495 | `type(fe_node),pointer                   :: nodes(:)` | The nodes |
| 497 | `integer, pointer                        :: element_lookup(:)` | lookups for elements by label |
| 498 | `integer, pointer                        :: element_labels(:)` | Labels for elements |
| 499 | `type(fe_element), pointer               :: elements(:)` | The elements |
| 501 | `type(fe_elset), pointer                 :: elsets => null()` | The first element set in a list of element sets |
| 502 | `type(fe_nset), pointer                  :: nsets => null()` | The first node set in a list of node sets |
| 504 | `type(fe_selection), pointer             :: selections(:)` | The selections |
| 505 | `type(fe_section), pointer               :: sections(:)` | The sections |
| 508 | `type(fe_segment), pointer               :: segments(:)` | segments |
| 509 | `type(fe_facet), pointer                 :: facets(:)` | facets |
| 510 | `type(fe_surface), pointer               :: surfaces(:)` | surfaces |
| 513 | `type(sparse_matrix_t)                   :: stiff` | the global stiffness matrix |
| 514 | `real(8), pointer                        :: Ku_NL(:)` | the nonlinear internal force vector K(u) |
| 515 | `real(8), pointer                        :: reactions(:)` | the reaction force vector |
| 516 | `real(8), pointer                        :: loads(:)` | the load vector |
| 517 | `real(8), pointer                        :: disps(:)` | the displacements/dof |
| 518 | `real(8), pointer                        :: bcs(:)` | applied boundary conditions |
| 519 | `real(8), pointer                        :: dmg_mic(:)` | damage parameters associated with mic |
| 520 | `real(8), pointer                        :: dmg_delam(:)` | damage parameters associated with delamination |
| 522 | `type(fe_crack), pointer                 :: cracks => null()` | Not documented. |
| 523 | `type(fe_exclusion), pointer             :: exclusion  => null()` | first exclusion in the list of exclusions |
| 525 | `real(8), dimension(3)                   :: xmax` | Not documented. |
| 526 | `real(8), dimension(3)                   :: xmin` | Not documented. |
| 527 | `real(8)                                 :: max_diameter` | the maximum element diameter in the model. |
| 528 | `real(8)                                 :: spacing` | the crack spacing |
| 529 | `integer                                 :: crack_initation` | the crack inititation location options... |
| 532 | `logical                                 :: updated` | a flag indicating whether the group has been updated |
| 533 | `logical                                 :: gamf = .true.` | Not documented. |
| 537 | `real(8)                                 :: ptol` | proximity tolerance |
| 538 | `real(8)                                 :: itol` | inverse tolerance (on parameters) |
| 539 | `real(8)                                 :: ftol` | eliminates very small shape function values |
| 540 | `real(8)                                 :: otol` | proximity tolerance for determining whether a point is inside an element |
| 544 | `real(8)                                 :: volume` | volume of the group |
| 545 | `real(8), dimension(9)                   :: inertia` | partial components of inertial tensor |
| 546 | `real(8), dimension(3)                   :: center` | center of mass |
| 548 | `logical                                 :: bernstein` | 03/02/02023 A flag for Bernstain tetrahedral element |
| 551 | `real(8), pointer                     :: lump_mass(:)` | 02/17/24 Lump_mass matrix(vector) |

### `fe_crack`

Declaration at line 562: `type fe_crack`.

| Line | Member declaration | Source comment |
|---|---|---|
| 563 | `character*3                             ::  crack_type` | a label describing the type of crack (PLN, CYL, ...) |
| 564 | `real(8), dimension(3)                   ::  point = 0` | a point used to position the crack |
| 565 | `real(8), dimension(3)                   ::  normal = 0` | a point defining the direction of teh crack |
| 566 | `real(8)                                 ::  param = 0` | a parameter for the surface (such as the radius) |
| 567 | `type(fe_crack), pointer                 ::  next => NULL()` | the next crack in the linked list |

### `fe_surface`

Declaration at line 576: `type fe_surface`.

| Line | Member declaration | Source comment |
|---|---|---|
| 577 | `integer                                 ::  id` | Not documented. |
| 578 | `type(fe_box)                            ::  facets` | a container for all the facets |
| 579 | `type(fe_box)                            ::  nodes` | a container for all the nodes |

### `fe_edge`

Declaration at line 588: `type fe_edge`.

| Line | Member declaration | Source comment |
|---|---|---|
| 589 | `type(fe_box)                            :: segments` | a container for all the facets |

### `fe_facet`

Declaration at line 598: `type fe_facet`.

| Line | Member declaration | Source comment |
|---|---|---|
| 599 | `integer, dimension(4)                   ::  nodes = 0` | Not documented. |
| 600 | `integer                                 ::  surface = 0` | Not documented. |
| 601 | `type(fe_box)                            ::  segments` | Not documented. |
| 602 | `type(fe_box)                            ::  elements` | Not documented. |

### `fe_segment`

Declaration at line 611: `type fe_segment`.

| Line | Member declaration | Source comment |
|---|---|---|
| 612 | `integer, dimension(2)                   ::  nodes = 0` | Not documented. |
| 613 | `type(fe_box)                            ::  elements` | Not documented. |
| 614 | `type(fe_box)                            ::  facets` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [AllocateGroup](#routine-allocategroup-624) | `fe_types` | 624 |
| [AllocateNode](#routine-allocatenode-707) | `fe_types` | 707 |
| [Allocate_Ntwin](#routine-allocate_ntwin-788) | `fe_types` | 788 |
| [Deallocate_Ntwin](#routine-deallocate_ntwin-821) | `fe_types` | 821 |
| [Allocate_Etwin](#routine-allocate_etwin-844) | `fe_types` | 844 |
| [Deallocate_Etwin](#routine-deallocate_etwin-954) | `fe_types` | 954 |
| [AllocateSelection](#routine-allocateselection-1007) | `fe_types` | 1007 |
| [AllocateExclusion](#routine-allocateexclusion-1025) | `fe_types` | 1025 |
| [AllocateSection](#routine-allocatesection-1045) | `fe_types` | 1045 |
| [fe_CopyGroup](#routine-fe_copygroup-1067) | `fe_types` | 1067 |

<a id="routine-allocategroup-624"></a>
## `AllocateGroup`

Source: `source/libbsam/mod_fe_types.f90:624` through line 699. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine AllocateGroup(group, nnodes, nelems, nsel, nsect)
```

**Purpose (curated from implementation):** Allocate cluster node/element/selection/section storage, fixed label lookups through 999999, and initial result vectors; reset geometry counts and interpolation tolerances. This initializes storage but does not create mesh records or establish connectivity.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group` | `type(fe_group) :: group` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Finite-element group to initialize; pointer components are allocated and counters/defaults are changed. (curated from implementation at the stated source location) |
| `nnodes` | `integer :: nnodes` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Capacity for actual and generated node records; independent of the maximum node label. (curated from implementation at the stated source location) |
| `nelems` | `integer :: nelems` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Capacity for actual and generated element records; independent of the maximum element label. (curated from implementation at the stated source location) |
| `nsel` | `integer :: nsel` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Capacity/declared count of numbered selections, used by selection-to-DOF mapping. (curated from implementation at the stated source location) |
| `nsect` | `integer :: nsect` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Capacity for layered section definitions. (curated from implementation at the stated source location) |

Direct `CALL` targets: `AllocateSelection`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocatenode-707"></a>
## `AllocateNode`

Source: `source/libbsam/mod_fe_types.f90:707` through line 780. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine AllocateNode(node, ndof, nstr, twin)
```

**Purpose (curated from implementation):** Allocate nodal coordinate, DOF, load, displacement, and stress/strain storage and initialize its state. The current implementation allocates field(10) and then nullifies its pointer, so arbitrary field use needs a separate validated allocation path.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `node` | `type(fe_node) :: node` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Node record whose pointer arrays and initial state are created. (curated from implementation at the stated source location) |
| `ndof` | `integer :: ndof` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of nodal translational DOFs; also sizes coordinate, loads, displacement and boundary arrays (normally 3). (curated from implementation at the stated source location) |
| `nstr` | `integer :: nstr` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Number of stress/strain components to allocate (normally 6 for a 3D symmetric tensor). (curated from implementation at the stated source location) |
| `twin` | `logical, optional :: twin` | `not declared` | `scalar / see type` | optional; see declaration | Optional logical copied to local alltwin, default true; this local flag has no subsequent effect in this routine's shown body. (curated from implementation at the stated source location) |

<a id="routine-allocate_ntwin-788"></a>
## `Allocate_Ntwin`

Source: `source/libbsam/mod_fe_types.f90:788` through line 813. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine Allocate_Ntwin(ntwin, node)
```

**Purpose (inferred):** Allocate ntwin (name-based interpretation; inspect implementation for physical meaning).

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ntwin` | `type(fe_ntwin), pointer :: ntwin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `node` | `type(fe_node), target :: node` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-deallocate_ntwin-821"></a>
## `Deallocate_Ntwin`

Source: `source/libbsam/mod_fe_types.f90:821` through line 836. Scope: `fe_types`. Kind: subroutine.

```fortran
recursive subroutine Deallocate_Ntwin(ntwin)
```

**Purpose (source comment):** Remove a node twin from memory

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `ntwin` | `type(fe_ntwin), pointer :: ntwin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Deallocate_Ntwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocate_etwin-844"></a>
## `Allocate_Etwin`

Source: `source/libbsam/mod_fe_types.f90:844` through line 946. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine Allocate_Etwin(etwin, elem)
```

**Purpose (source comment):** Allocate memory for an element twin

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `etwin` | `type(fe_etwin), pointer :: etwin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `elem` | `type(fe_element),target :: elem` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

<a id="routine-deallocate_etwin-954"></a>
## `Deallocate_Etwin`

Source: `source/libbsam/mod_fe_types.f90:954` through line 999. Scope: `fe_types`. Kind: subroutine.

```fortran
recursive subroutine Deallocate_Etwin(etwin)
```

**Purpose (source comment):** Deallocate memory for an element twin

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `etwin` | `type(fe_etwin), pointer :: etwin` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |

Direct `CALL` targets: `Deallocate_Etwin`. These include external/library targets and type-bound methods; function-expression dependencies are not enumerated.

<a id="routine-allocateselection-1007"></a>
## `AllocateSelection`

Source: `source/libbsam/mod_fe_types.f90:1007` through line 1017. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine AllocateSelection(selection)
```

**Purpose (curated from implementation):** Initialize an empty node-based numbered selection: zero its ID, membership count/capacity, named-set count and list sorting flag. It does not populate a selection or assign IDs to named node sets.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `selection` | `type(fe_selection) :: selection` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Selection record reset to its empty initial state. (curated from implementation at the stated source location) |

<a id="routine-allocateexclusion-1025"></a>
## `AllocateExclusion`

Source: `source/libbsam/mod_fe_types.f90:1025` through line 1037. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine AllocateExclusion(exclusion)
```

**Purpose (curated from implementation):** Allocate a linked-list exclusion entry with BOX/INSIDE defaults, zero coordinates/distance and a null next pointer.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `exclusion` | `type(fe_exclusion), pointer :: exclusion` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Pointer receiving a newly allocated exclusion entry; caller owns its lifetime. (curated from implementation at the stated source location) |

<a id="routine-allocatesection-1045"></a>
## `AllocateSection`

Source: `source/libbsam/mod_fe_types.f90:1045` through line 1059. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine AllocateSection(section,nlayers,direction)
```

**Purpose (curated from implementation):** Initialize a layered section and allocate per-layer material IDs and thickness entries; constant flag defaults false. Numerical layer values are assigned later by the section reader.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `section` | `type(fe_section) :: section` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Section record to initialize. (curated from implementation at the stated source location) |
| `nlayers` | `integer :: nlayers` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Positive number of layers, setting the material/thickness array lengths. (curated from implementation at the stated source location) |
| `direction` | `integer :: direction` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Element thickness/stacking direction code stored on the section; current input reader supplies 3. (curated from implementation at the stated source location) |

<a id="routine-fe_copygroup-1067"></a>
## `fe_CopyGroup`

Source: `source/libbsam/mod_fe_types.f90:1067` through line 1071. Scope: `fe_types`. Kind: subroutine.

```fortran
subroutine fe_CopyGroup(group1,group2)
```

**Purpose (curated from implementation):** Assign group2=group1 using intrinsic derived-type assignment. Pointer components retain pointer association to the same targets; this is not an independent deep copy of the mesh.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `group1` | `type(fe_group) :: group1` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Source finite-element group; its associated pointer targets are shared by the copied record. (curated from implementation at the stated source location) |
| `group2` | `type(fe_group) :: group2` | `not declared` | `scalar / see type` | required / not marked OPTIONAL | Destination group record overwritten by assignment. (curated from implementation at the stated source location) |
