# `source/libbsam/module3.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `d7f81bb58a206ce4eb22b4eaa471300dfd6503216ff8d36b431fbaf8fcbb3431`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 34 | `TYPE monitoring_type_t` |
| 47 | `TYPE output_type_t` |
| 107 | `TYPE data_file` |
| 114 | `TYPE sum_of_force` |
| 121 | `TYPE traction_force` |
| 127 | `TYPE volume_average` |
| 135 | `TYPE cfv` |
| 248 | `TYPE solver_parameters_t` |
| 431 | `TYPE input_approx_t` |
| 524 | `TYPE connection_m2` |
| 535 | `TYPE connection_surface` |
| 546 | `TYPE connection_nodal` |
| 553 | `TYPE matrix2d` |
| 558 | `TYPE int_array_1d` |
| 580 | `TYPE input_boundary_t` |
| 688 | `TYPE boundary_condition` |
| 697 | `TYPE loading_static` |
| 702 | `TYPE loading_fatigue` |
| 711 | `TYPE load_change` |
| 720 | `TYPE global_local` |
| 789 | `TYPE input_crack_t` |

## Derived types and data members

Member meanings below are source inline comments where supplied. Allocation, pointer association and default initialization follow the exact declaration.

### `monitoring_type_t`

Declaration at line 34: `TYPE monitoring_type_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 36 | `INTEGER :: type` | Not documented. |
| 37 | `LOGICAL :: status` | Not documented. |
| 38 | `CHARACTER(LEN=4) :: component` | Not documented. |
| 39 | `INTEGER :: direction` | Not documented. |
| 40 | `REAL(8) :: loaddrop, traction` | Not documented. |

### `output_type_t`

Declaration at line 47: `TYPE output_type_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 48 | `INTEGER :: type` | Not documented. |
| 50 | `INTEGER :: micro_out , cwv, Lp_norm, crk11` | Not documented. |
| 51 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 52 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 53 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 54 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 56 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 57 | `CHARACTER(LEN=80) :: fileext` | Not documented. |
| 59 | `TYPE(input_type_t):: superp` | Not documented. |
| 60 | `TYPE(monitoring_type_t):: monitor` | Not documented. |
| 63 | `REAL(8), DIMENSION(:,:), POINTER :: CFV_vvl` | Not documented. |
| 64 | `REAL(8), DIMENSION(:), POINTER :: CFV_max,cFc, Qc,CFC_load,             cFc_c0, Qc_c0,CFC_load_c0,                                               Weibull,Weibull_factor,Weibull_probab` | Not documented. |
| 67 | `INTEGER :: CFV_status` | Not documented. |
| 68 | `REAL(8) :: CFV_vol` | Not documented. |
| 71 | `INTEGER :: cfv_out` | Not documented. |
| 72 | `REAL(8) :: damage, fiber` | Not documented. |
| 78 | `REAL(8) :: FAIMAX_out` | Not documented. |
| 80 | `REAL(8) :: crk_spac` | Not documented. |
| 84 | `LOGICAL :: center_crack` | Not documented. |
| 87 | `INTEGER :: every` | Frequency of (overwritten) intermediate output |
| 88 | `Logical :: intermediate` | Flag to write unique (not overwritten) intermediate output (deleted on converged step) |
| 89 | `LOGICAL :: save_intermediate` | Flag to save intermediate output instead of deleting |

### `data_file`

Declaration at line 107: `TYPE data_file`.

| Line | Member declaration | Source comment |
|---|---|---|
| 108 | `integer,dimension(:),allocatable        :: clusters` | cluster ID list |
| 109 | `integer                                 :: intermediate` | gap for result output; 10 as default; 0 for no intermediate output |
| 110 | `integer                                 :: c_system` | output coordinates; 0 for global, and 1 for material |
| 111 | `character(LEN=80)                       :: format` | tecplot or VTK |

### `sum_of_force`

Declaration at line 114: `TYPE sum_of_force`.

| Line | Member declaration | Source comment |
|---|---|---|
| 115 | `integer                                 :: c_system` | output coordinates; 0 for global, and 1 for material |
| 116 | `integer,dimension(:,:),allocatable      :: node_sets` | node sets need to be output:  1-cluster, 2-nset |
| 117 | `integer                                 :: intermediate` | gap for result output; 10 as default; 0 for no intermediate output |

### `traction_force`

Declaration at line 121: `TYPE traction_force`.

| Line | Member declaration | Source comment |
|---|---|---|
| 122 | `integer,dimension(:,:),allocatable      :: node_sets` | node sets need to be output: 1-cluster, 2-nset |
| 123 | `integer                                 :: c_system` | output coordinates; 0 for global, and 1 for material |
| 124 | `integer                                 :: intermediate` | gap for result output; 10 as default; 0 for no intermediate output |

### `volume_average`

Declaration at line 127: `TYPE volume_average`.

| Line | Member declaration | Source comment |
|---|---|---|
| 128 | `integer,dimension(:,:),allocatable      :: elem_sets` | element sets need to be output |
| 130 | `integer                                 :: c_system` | output coordinates; 0 for global, and 1 for material |
| 131 | `integer                                 :: intermediate` | gap for result output; 10 as default; 0 for no intermediate output |

### `cfv`

Declaration at line 135: `TYPE cfv`.

| Line | Member declaration | Source comment |
|---|---|---|
| 136 | `integer,dimension(:,:),allocatable      :: elem_sets` | element sets need to be output |
| 138 | `integer                                 :: c_system` | output coordinates; 0 for global, and 1 for material |
| 139 | `integer                                 :: intermediate` | gap for result output; 10 as default; 0 for no intermediate output |

### `solver_parameters_t`

Declaration at line 248: `TYPE solver_parameters_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 250 | `TYPE(string) :: solver_type` | Not documented. |
| 251 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 252 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 253 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 254 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 255 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 258 | `TYPE(string) :: sheff_backend` | Not documented. |
| 260 | `TYPE(string) :: sheff_solver` | Not documented. |
| 262 | `TYPE(string) :: sheff_pc` | Not documented. |
| 264 | `REAL(8) :: sheff_rel_tol` | Not documented. |
| 266 | `INTEGER :: sheff_max_iters` | Not documented. |
| 268 | `TYPE(string) :: sheff_petsc_opts` | Not documented. |
| 270 | `TYPE(string) :: sheff_debug_opts` | Not documented. |

### `input_approx_t`

Declaration at line 431: `TYPE input_approx_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 432 | `INTEGER :: type` | Not documented. |
| 434 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | Not documented. |
| 435 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 436 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 437 | `INTEGER, DIMENSION(:), POINTER :: point` | Not documented. |
| 438 | `INTEGER :: crack, old_dof` | Not documented. |
| 439 | `LOGICAL :: Im_envelope` | Not documented. |
| 440 | `logical :: orientations_standardized = .false.` | Not documented. |
| 444 | `LOGICAL :: orient_flag` | Not documented. |
| 446 | `TYPE(sparse_matrix_t) :: matrix` | Not documented. |
| 447 | `TYPE(sparse_matrix_t) :: step_fun, step_fun_con` | Not documented. |
| 448 | `TYPE(sparse_matrix_t) :: p_ter` | Not documented. |
| 450 | `TYPE(sparse_matrix_t) :: crack_delam` | Not documented. |
| 452 | `TYPE(sparse_matrix_t) :: mat_max, transform` | Not documented. |
| 453 | `REAL(8), DIMENSION(:), POINTER :: val_H` | Not documented. |
| 456 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 457 | `INTEGER           :: constitutive_ID` | ZG |
| 475 | `INTEGER, DIMENSION(10):: n_info` | Not documented. |
| 477 | `TYPE(fe_group) :: FE` | Not documented. |
| 480 | `INTEGER :: cracklist(250)` | and getting rig of them |

### `connection_m2`

Declaration at line 524: `TYPE connection_m2`.

| Line | Member declaration | Source comment |
|---|---|---|
| 525 | `integer                               :: type,search` | ZG type of the connection: -2 and -21 |
| 526 | `integer,dimension(:),allocatable      :: material` | ZG material for the connection |
| 527 | `integer,dimension(:),allocatable      :: failure` | ZG failure criteria for the connection |
| 528 | `integer,dimension(:),allocatable      :: constitutive` | ZG constitutive ID for the connection |
| 529 | `integer,dimension(:),allocatable      :: cluster_idm,cluster_ids` | ZG master & slave cluster ID |
| 530 | `integer,dimension(:),allocatable      :: node_set_idm,node_set_ids` | ZG master & slave node set ID |
| 531 | `integer,dimension(:),allocatable      :: sclusters` | ZG slave clusters, listed after last |
| 532 | `real(8)                               :: tolerance` | Not documented. |

### `connection_surface`

Declaration at line 535: `TYPE connection_surface`.

| Line | Member declaration | Source comment |
|---|---|---|
| 536 | `integer                               :: type,search` | ZG type of the connection: -2 and -21 |
| 537 | `integer,dimension(:),allocatable      :: material` | ZG material for the connection |
| 538 | `integer,dimension(:),allocatable      :: failure` | ZG failure criteria for the connection |
| 539 | `integer,dimension(:),allocatable      :: constitutive` | ZG constitutive ID for the connection |
| 540 | `integer,dimension(:),allocatable      :: cluster_idm,cluster_ids` | ZG master & slave cluster ID |
| 541 | `integer,dimension(:),allocatable      :: node_set_idm,node_set_ids` | ZG master & slave node set ID |
| 542 | `real(8)                               :: tolerance` | Not documented. |
| 543 | `type(int_array_1d),allocatable        :: connected_elems_ID_his(:,:)` | ZG |

### `connection_nodal`

Declaration at line 546: `TYPE connection_nodal`.

| Line | Member declaration | Source comment |
|---|---|---|
| 547 | `integer                               :: type` | ZG type of the connection: 888 |
| 548 | `integer                               :: component` | ZG component of the node |
| 549 | `integer,dimension(:),allocatable      :: cluster_idm,cluster_ids` | ZG master & slave cluster ID |
| 550 | `integer,dimension(:),allocatable      :: node_set_idm,node_set_ids` | ZG master & slave node set ID |

### `matrix2d`

Declaration at line 553: `TYPE matrix2d`.

| Line | Member declaration | Source comment |
|---|---|---|
| 554 | `integer                    :: n,m` | Not documented. |
| 555 | `real(8), allocatable       :: a(:,:)` | Not documented. |

### `int_array_1d`

Declaration at line 558: `TYPE int_array_1d`.

| Line | Member declaration | Source comment |
|---|---|---|
| 559 | `integer                    :: n` | Not documented. |
| 560 | `integer, allocatable       :: a(:)` | Not documented. |

### `input_boundary_t`

Declaration at line 580: `TYPE input_boundary_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 581 | `INTEGER :: type, riks, max_itter, tangential, AA` | Not documented. |
| 583 | `LOGICAL :: G_contr, G_update, G_damping, damagelock, Loadlock` | Not documented. |
| 584 | `REAL(8) :: DGmax, t_thr, negative, absolute_converg` | Not documented. |
| 585 | `INTEGER :: G_iter, cdm_step, mintime` | Not documented. |
| 586 | `REAL(8) :: Gmin, Gmax` | Min/max value of damage to exit |
| 587 | `REAL(8) :: ini_dtime, numtimee, re_ratioo, Dtime_minn, min_load_iterr, max_D_timee` | ericlu |
| 588 | `REAL(8) :: fatigue2D3DD` | ericlu |
| 590 | `REAL(8) :: converg, load_incr, diverg` | added to stop solution when diverg*first_residual&lt; residual |
| 593 | `INTEGER, DIMENSION(:), POINTER :: bc60out` | Not documented. |
| 594 | `REAL(8), DIMENSION(:), POINTER :: bc60time, bc60time_value` | ZG ,bc60load |
| 595 | `TYPE(input_type_t) :: spl_coef(10)` | Not documented. |
| 597 | `Integer :: Pmat_zero,Pmat_history,Pmat_constit,Pmat_flag,P_max_mic_elem,P_max_elem` | Not documented. |
| 598 | `LOGICAL :: defcoord` | Not documented. |
| 599 | `LoGICAL, ALLOCATABLE :: penetrate_status(:)` | Not documented. |
| 600 | `integer, dimension(:), allocatable :: P_e, Pm_constitutive` | Not documented. |
| 601 | `INTEGER, DIMENSION(:), POINTER :: P_e_mic,cluster_integ_point` | Not documented. |
| 602 | `real(8), dimension(:), allocatable :: P_moisture,History,His,G_val,G_ratio,             dlm_init_ratio,History_dlm_init_ratio,elem_L_fatigue_correct,RT_old_Delm,             History_fatigue,Lamb_old_Delm,History_fai6,dlm_rate_history,History_RT_true,             dlm_rate_his,delta_damage_Delm` | Not documented. |
| 607 | `REAL(8), DIMENSION(:,:), allocatable :: P_Coord` | Not documented. |
| 608 | `REAL(8), DIMENSION(:), POINTER :: Pmat_z_pointer,Ku_NL, dload,dd,rig,elem_L_mic_correct,                    History_dlm_init_ratio_mic,dlm_init_ratio_mic,G_ratio_delam_MIC,G_ratio_MIC,                G_val_delam_MIC,G_val_MIC,G_ratio_delam, G_val_delam,                 His_fib,HIstory_fib,strength_coefficient,DNOD_MIC_Damage,dnod_delam_his,            His_mic,HIstory_MIC` | Not documented. |
| 616 | `REAL(8), DIMENSION(:,:), POINTER:: P_coord_mic` | Not documented. |
| 617 | `Real(8), allocatable :: rig_cl(:)` | Not documented. |
| 618 | `Real(8), allocatable :: delta0(:)` | Not documented. |
| 619 | `real(8), allocatable :: dnod_pre(:)` | Not documented. |
| 620 | `integer, allocatable :: ADJNCY(:),XADJ(:)` | Not documented. |
| 621 | `INTEGER, DIMENSION(:,:), POINTER :: Component_number` | Not documented. |
| 622 | `type(sparse_matrix_t):: Pmat_MIC,PF_MIC,PP,Pnor,Acc,Pmat` | Not documented. |
| 624 | `REAL(8), DIMENSION(:), POINTER ::lump_mass` | Not documented. |
| 627 | `INTEGER              :: invert` | Not documented. |
| 629 | `INTEGER              :: slv_shedule` | solver shedule id EVI 07/08/2023 |
| 639 | `LOGICAL ::  Geo_nl,                    fiber_rot,                  dlm_normal_rot,              mic_normal_rot` | geometric nonlinearity - this depricates the individual cluster "*nonlinear" parametrs |
| 643 | `CHARACTER(LEN=80) :: name,status` | Not documented. |
| 645 | `integer, allocatable  :: New_dof_map(:)` | simplification instead of transform |
| 646 | `integer               :: bcp_new_dof` | Not documented. |
| 649 | `integer                                 :: run_option` | internal variable: 0 -new run, 1- restart. |
| 651 | `integer::nbound,nconnb,nload,nglfile,noutp` | ZG |
| 652 | `CHARACTER(LEN=80),DIMENSION(:),ALLOCATABLE::gl_name` | ZG |
| 654 | `real(8)                                  :: temperature` | it most commonly the Dalta between cure and test temperature |
| 657 | `character(LEN=80),dimension(:),pointer   :: boundname` | ZG BC names |
| 658 | `TYPE(boundary_condition), allocatable    :: bound_conds(:)` | ZG BC data |
| 660 | `character(LEN=80),dimension(:),pointer   :: loadname` | ZG load names |
| 661 | `integer,allocatable                      :: load_list(:,:)` | ZG load summary list: 1 for static, 2 for regular fatigue, and 3 for block fatigue |
| 662 | `TYPE(loading_static), allocatable        :: load_static(:)` | ZG proportional loading |
| 663 | `TYPE(loading_fatigue),allocatable        :: load_fatigue(:)` | ZG fatigue loading |
| 665 | `character(LEN=80),dimension(:),pointer   :: connname` | ZG connection names |
| 666 | `integer,allocatable                      :: conn_list(:,:)` | ZG connection list: 1 for type, 2 for showup order |
| 667 | `TYPE(connection_m2),pointer              :: conn_m2(:)` | ZG penalty connection data |
| 668 | `TYPE(connection_surface),pointer         :: conn_surf(:)` | ZG penalty connection data |
| 669 | `type(connection_nodal),pointer           :: conn_nodal(:)` | ZG nodal connection data |
| 672 | `integer,allocatable                      :: out_list(:,:)` | output type summary list |
| 673 | `type(data_file),allocatable              :: out_datafile(:)` | tecplot output |
| 674 | `type(sum_of_force),allocatable           :: out_sumforce(:)` | sum of force output |
| 675 | `type(traction_force),allocatable         :: out_avgtrac(:)` | average traction force output |
| 676 | `type(volume_average),allocatable         :: out_volavg(:)` | average volume value |
| 677 | `type(cfv),allocatable                    :: out_cfv(:)` | cfv value |
| 680 | `INTEGER, DIMENSION(:), POINTER          :: mkr` | -pointer to initial dof of each cluster in global arrays |
| 681 | `integer, allocatable                    :: ics(:), Jcs(:)` | boundary condition matrix |
| 682 | `integer                                 :: nuw, nm3` | number of independent dof (equations), total dof. A bit redundant but convenient |
| 683 | `integer,dimension(:),allocatable        :: clusters` | cluster list for each simulation case |
| 684 | `integer,dimension(:),allocatable        :: cluster_loc` | ZG map the cluster number to the location  in mkr array |

### `boundary_condition`

Declaration at line 688: `TYPE boundary_condition`.

| Line | Member declaration | Source comment |
|---|---|---|
| 689 | `integer                                 :: type` | ZG type of the BC |
| 690 | `integer                                 :: component` | ZG component of the BC |
| 691 | `real(8)                                 :: value` | ZG value of the BC |
| 692 | `integer                                 :: cluster_id` | ZG cluster ID |
| 693 | `integer                                 :: node_set_id` | ZG node set ID |
| 694 | `type(global_local),allocatable          :: glocal(:)` | ZG global_local data |

### `loading_static`

Declaration at line 697: `TYPE loading_static`.

| Line | Member declaration | Source comment |
|---|---|---|
| 698 | `REAL(8)                                 :: load_incr` | ZG load increment at each loading step |
| 699 | `TYPE(load_change),pointer          :: change(:) => null()` | ZG specify the different load from the loading period |

### `loading_fatigue`

Declaration at line 702: `TYPE loading_fatigue`.

| Line | Member declaration | Source comment |
|---|---|---|
| 703 | `REAL(8)                                 :: load_incr` | ZG load increment at each loading step |
| 704 | `integer                                 :: maxcycle` | ZG parameter for a fatigue loading |
| 705 | `REAL(8)                                 :: mincycle` | ZG parameter for a fatigue loading |
| 706 | `real(8)                                 :: R` | ZG parameter for a fatigue loading |
| 707 | `TYPE(load_change),pointer           :: change(:) =>null()` | ZG specify the different load from the loading period |
| 708 | `real(8)                                 :: inicycle` | ericlu parameter for reduced_fatigue loading |

### `load_change`

Declaration at line 711: `TYPE load_change`.

| Line | Member declaration | Source comment |
|---|---|---|
| 712 | `integer                                 :: type` | ZG type of the changed load; block for 20 and 21 for fatigue |
| 713 | `REAL(8)                                 :: value` | ZG value of the changed load |
| 714 | `CHARACTER(80)                           :: name` | ZG name of the changed load, refenced back to the *bound block |
| 715 | `integer                                 :: maxcycle` | ZG parameter for a fatigue loading |
| 716 | `REAL(8)                                 :: mincycle` | ZG parameter for a fatigue loading |
| 717 | `real(8)                                 :: R` | ZG parameter for a fatigue loading |

### `global_local`

Declaration at line 720: `TYPE global_local`.

| Line | Member declaration | Source comment |
|---|---|---|
| 721 | `integer                                 :: cluster_id` | ZG cluster ID |
| 723 | `integer                                 :: node_set_id` | ZG node set id in the global local files |
| 724 | `integer                                 :: node_id` | ZG node ID in the global local files |
| 725 | `real(8),dimension(:),pointer            :: coord` | ZG coordinates for the nodes in the global local file |
| 726 | `real(8),dimension(:),pointer            :: displ` | ZG displacements for the nodes in the global local file |
| 727 | `real(8),dimension(:),pointer            :: force` | ZG forces for the nodes in the global local file |

### `input_crack_t`

Declaration at line 789: `TYPE input_crack_t`.

| Line | Member declaration | Source comment |
|---|---|---|
| 790 | `INTEGER :: type` | Not documented. |
| 791 | `INTEGER, DIMENSION(:), POINTER :: param` | Not documented. |
| 792 | `INTEGER, DIMENSION(:,:), POINTER :: attrib` | used for connection |
| 793 | `INTEGER, DIMENSION(:,:), POINTER :: select` | Not documented. |
| 794 | `REAL(8), DIMENSION(:,:), POINTER :: coeff` | Not documented. |
| 795 | `CHARACTER(LEN=80) :: name` | Not documented. |
| 797 | `LOGICAL :: jump` | Not documented. |
| 799 | `INTEGER :: COUNTER` | Not documented. |
| 800 | `REAL(8), DIMENSION(:),POINTER :: normCrack` | global normal to crack if defined in the input file |
| 802 | `real(8) :: normCrackInsertion(3)` | Not documented. |
| 804 | `real(8) :: growththreshold(2),  ext_threshold(2)` | Not documented. |
| 806 | `TYPE(sparse_matrix_t) :: crack_delam` | Not documented. |

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [ibn_boundary_deallocate](#routine-ibn_boundary_deallocate-765) | `boundary_m` | 765 |

<a id="routine-ibn_boundary_deallocate-765"></a>
## `ibn_boundary_deallocate`

Source: `source/libbsam/module3.f90:765` through line 771. Scope: `boundary_m`. Kind: subroutine.

```fortran
subroutine ibn_boundary_deallocate(boundary_id)
```

**Purpose (curated from implementation):** Release allocated initial-jump and penetration-status arrays for one boundary, with allocation checks.

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `boundary_id` | `integer, intent(in) :: boundary_id` | `in` | `scalar / see type` | required / not marked OPTIONAL | Boundary collection ID whose delta 0/penetrate_status arrays are freed. (curated from implementation at the stated source location) |
