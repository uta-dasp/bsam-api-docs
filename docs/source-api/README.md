# BSAM source API catalogue

[Documentation home](../../README.md) · [Input API](../reference/input-format.md) · [Evidence and limitations](../appendices/evidence-and-scope.md)

This catalogue records procedure definitions in the BSAM-owned source tree and the BSAM-specific SHEFF interface, including Fortran routines, C++ methods and header implementations. Generic SHEFF libraries and vendored third-party libraries are dependencies rather than BSAM API and are excluded. Files under `deprecated/` and test directories remain visible with explicit build classifications. A definition in an active source file is not evidence that every branch is reachable from the executable. Fortran preprocessor branches are scanned together; C++ compiler-specific syntax can produce recovery notes.

Each entry provides its exact signature, declared dummy-argument types, shape, intent, optional status, source-comment purpose when present, and direct Fortran subroutine dependencies. An absent INTENT is reported as absent. Undocumented physical meanings remain unresolved. C++ header prototypes appear separately from definitions.

| File | Build classification | Definitions | Arguments |
|---|---|---|
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/typessheff.h](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--typessheff-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/utilsheff.cpp](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--utilsheff-cpp.md) | BSAM-specific SHEFF interoperability source | 2 | 4 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff.f90](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapfsheff-f90.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_connection.f90](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapfsheff_connection-f90.md) | BSAM-specific SHEFF interoperability source | 4 | 25 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_license.f90](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapfsheff_license-f90.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_output.f90](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapfsheff_output-f90.md) | BSAM-specific SHEFF interoperability source | 6 | 24 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_solvers.f90](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapfsheff_solvers-f90.md) | BSAM-specific SHEFF interoperability source | 2 | 20 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff.cpp](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff-cpp.md) | BSAM-specific SHEFF interoperability source | 1 | 1 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.cpp](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_connection-cpp.md) | BSAM-specific SHEFF interoperability source | 6 | 32 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_connection.h](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_connection-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_license.cpp](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_license-cpp.md) | BSAM-specific SHEFF interoperability source | 1 | 1 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_license.h](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_license-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.cpp](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_output-cpp.md) | BSAM-specific SHEFF interoperability source | 18 | 82 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_output.h](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_output-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.cpp](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_solvers-cpp.md) | BSAM-specific SHEFF interoperability source | 4 | 39 |
| [sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapsheff_solvers.h](sheff_modules--first_party--bsam_sheff_interface--fortran_wrappers--wrapsheff_solvers-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Connection.h](sheff_modules--first_party--bsam_sheff_interface--include--bsam_sheff_interface--connection-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Defines.h](sheff_modules--first_party--bsam_sheff_interface--include--bsam_sheff_interface--defines-h.md) | BSAM-specific SHEFF interoperability source | 2 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/License.h](sheff_modules--first_party--bsam_sheff_interface--include--bsam_sheff_interface--license-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Output.h](sheff_modules--first_party--bsam_sheff_interface--include--bsam_sheff_interface--output-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/include/bsam_sheff_interface/Solvers.h](sheff_modules--first_party--bsam_sheff_interface--include--bsam_sheff_interface--solvers-h.md) | BSAM-specific SHEFF interoperability source | 0 | 0 |
| [sheff_modules/first_party/bsam_sheff_interface/source/Connection.cpp](sheff_modules--first_party--bsam_sheff_interface--source--connection-cpp.md) | BSAM-specific SHEFF interoperability source | 10 | 35 |
| [sheff_modules/first_party/bsam_sheff_interface/source/License.cpp](sheff_modules--first_party--bsam_sheff_interface--source--license-cpp.md) | BSAM-specific SHEFF interoperability source | 1 | 1 |
| [sheff_modules/first_party/bsam_sheff_interface/source/Output.cpp](sheff_modules--first_party--bsam_sheff_interface--source--output-cpp.md) | BSAM-specific SHEFF interoperability source | 19 | 60 |
| [sheff_modules/first_party/bsam_sheff_interface/source/Solvers.cpp](sheff_modules--first_party--bsam_sheff_interface--source--solvers-cpp.md) | BSAM-specific SHEFF interoperability source | 6 | 45 |
| [source/bsam/mainf1.f90](bsam--mainf1-f90.md) | active solver/library source | 1 | 0 |
| [source/crack_library/include/Entity.h](crack_library--include--entity-h.md) | active solver/library source | 8 | 0 |
| [source/crack_library/include/stdmfc.h](crack_library--include--stdmfc-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library/include/unix_ctpa.h](crack_library--include--unix_ctpa-h.md) | active solver/library source | 30 | 27 |
| [source/crack_library/include/utility.h](crack_library--include--utility-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library/source/CPreCrack.cpp](crack_library--source--cprecrack-cpp.md) | active solver/library source | 13 | 51 |
| [source/crack_library/source/Entity.cpp](crack_library--source--entity-cpp.md) | active solver/library source | 61 | 74 |
| [source/crack_library/test_CCrack/test_CCrack.f90](crack_library--test_ccrack--test_ccrack-f90.md) | test/support source | 1 | 0 |
| [source/crack_library/test_CCrack/test_ctpa.cc](crack_library--test_ccrack--test_ctpa-cc.md) | test/support source | 21 | 14 |
| [source/crack_library_reduced_spacing/include/Crack.h](crack_library_reduced_spacing--include--crack-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library_reduced_spacing/include/CStepConvert.h](crack_library_reduced_spacing--include--cstepconvert-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library_reduced_spacing/include/Entity.h](crack_library_reduced_spacing--include--entity-h.md) | active solver/library source | 12 | 0 |
| [source/crack_library_reduced_spacing/include/stdmfc.h](crack_library_reduced_spacing--include--stdmfc-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library_reduced_spacing/include/unix_ctpa.h](crack_library_reduced_spacing--include--unix_ctpa-h.md) | active solver/library source | 30 | 27 |
| [source/crack_library_reduced_spacing/include/utility.h](crack_library_reduced_spacing--include--utility-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library_reduced_spacing/source/CPreCrack.cpp](crack_library_reduced_spacing--source--cprecrack-cpp.md) | active solver/library source | 13 | 73 |
| [source/crack_library_reduced_spacing/source/Crack.cpp](crack_library_reduced_spacing--source--crack-cpp.md) | active solver/library source | 49 | 98 |
| [source/crack_library_reduced_spacing/source/CStepConvert.cpp](crack_library_reduced_spacing--source--cstepconvert-cpp.md) | active solver/library source | 15 | 35 |
| [source/crack_library_reduced_spacing/source/Entity.cpp](crack_library_reduced_spacing--source--entity-cpp.md) | active solver/library source | 11 | 18 |
| [source/crack_library_reduced_spacing/test/crack_spacing_unit_test.f90](crack_library_reduced_spacing--test--crack_spacing_unit_test-f90.md) | active solver/library source | 1 | 0 |
| [source/crack_library_tet/include/EntityTet.h](crack_library_tet--include--entitytet-h.md) | active solver/library source | 8 | 0 |
| [source/crack_library_tet/include/stdmfcTet.h](crack_library_tet--include--stdmfctet-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library_tet/include/unix_ctpaTet.h](crack_library_tet--include--unix_ctpatet-h.md) | active solver/library source | 30 | 27 |
| [source/crack_library_tet/include/utilityTet.h](crack_library_tet--include--utilitytet-h.md) | active solver/library source | 0 | 0 |
| [source/crack_library_tet/source/CPreCrackTet.cpp](crack_library_tet--source--cprecracktet-cpp.md) | active solver/library source | 13 | 51 |
| [source/crack_library_tet/source/EntityTet.cpp](crack_library_tet--source--entitytet-cpp.md) | active solver/library source | 62 | 78 |
| [source/crack_library_tet/test_CCrack_tet/test_CCrack.f90](crack_library_tet--test_ccrack_tet--test_ccrack-f90.md) | test/support source | 1 | 0 |
| [source/crack_library_tet/test_CCrack_tet/test_ctpa.cc](crack_library_tet--test_ccrack_tet--test_ctpa-cc.md) | test/support source | 21 | 14 |
| [source/libbsam/cdm_var_update.f90](libbsam--cdm_var_update-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/cfv_vvl.f90](libbsam--cfv_vvl-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/clusterD.f90](libbsam--clusterd-f90.md) | active solver/library source | 8 | 20 |
| [source/libbsam/Cohesive_davila.f90](libbsam--cohesive_davila-f90.md) | active solver/library source | 2 | 34 |
| [source/libbsam/con_elem.f90](libbsam--con_elem-f90.md) | active solver/library source | 2 | 11 |
| [source/libbsam/con_fai.f90](libbsam--con_fai-f90.md) | active solver/library source | 1 | 12 |
| [source/libbsam/con_ide.f90](libbsam--con_ide-f90.md) | active solver/library source | 1 | 4 |
| [source/libbsam/con_ini.f90](libbsam--con_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/con_stat.f90](libbsam--con_stat-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/connect_m2.f90](libbsam--connect_m2-f90.md) | active solver/library source | 2 | 4 |
| [source/libbsam/connect_m2_VTMS.f90](libbsam--connect_m2_vtms-f90.md) | active solver/library source | 2 | 6 |
| [source/libbsam/connect_nodal.f90](libbsam--connect_nodal-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/connection_search_setup.f90](libbsam--connection_search_setup-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/contact_surf.f90](libbsam--contact_surf-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/crk_ini.f90](libbsam--crk_ini-f90.md) | active solver/library source | 2 | 5 |
| [source/libbsam/crk_mic_insertion.f90](libbsam--crk_mic_insertion-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/crk_restart.f90](libbsam--crk_restart-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/dbrent.f90](libbsam--dbrent-f90.md) | active solver/library source | 2 | 15 |
| [source/libbsam/deprecated/coldot.f](libbsam--deprecated--coldot-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/con_dam.f](libbsam--deprecated--con_dam-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 11 |
| [source/libbsam/deprecated/con_interface.f](libbsam--deprecated--con_interface-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/con_mrk.f](libbsam--deprecated--con_mrk-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/crk_CPO.f](libbsam--deprecated--crk_cpo-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 11 |
| [source/libbsam/deprecated/decsol.f](libbsam--deprecated--decsol-f.md) | legacy: excluded by top-level libbsam CMake glob | 3 | 19 |
| [source/libbsam/deprecated/dis_crs.f](libbsam--deprecated--dis_crs-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/dis_ini.f](libbsam--deprecated--dis_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/dis_merge.f](libbsam--deprecated--dis_merge-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/discret.f](libbsam--deprecated--discret-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/dlm_crt.f](libbsam--deprecated--dlm_crt-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 10 |
| [source/libbsam/deprecated/dlm_ini.f](libbsam--deprecated--dlm_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/dlnsolve.f](libbsam--deprecated--dlnsolve-f.md) | legacy: excluded by top-level libbsam CMake glob | 5 | 31 |
| [source/libbsam/deprecated/dss_sym_D.f90](libbsam--deprecated--dss_sym_d-f90.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/fai_ddm.f](libbsam--deprecated--fai_ddm-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/fai_dgd.f](libbsam--deprecated--fai_dgd-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/Fiber-failure-CVG-implement.f](libbsam--deprecated--fiber-failure-cvg-implement-f.md) | legacy: excluded by top-level libbsam CMake glob | 4 | 26 |
| [source/libbsam/deprecated/geo_100s.f](libbsam--deprecated--geo_100s-f.md) | legacy: excluded by top-level libbsam CMake glob | 6 | 6 |
| [source/libbsam/deprecated/geo_200s.f](libbsam--deprecated--geo_200s-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_270s.f](libbsam--deprecated--geo_270s-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_30s.f](libbsam--deprecated--geo_30s-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_370s.f](libbsam--deprecated--geo_370s-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_500.f](libbsam--deprecated--geo_500-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_600.f](libbsam--deprecated--geo_600-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 6 |
| [source/libbsam/deprecated/geo_700.f](libbsam--deprecated--geo_700-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 6 |
| [source/libbsam/deprecated/geo_70s.f](libbsam--deprecated--geo_70s-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_800.f](libbsam--deprecated--geo_800-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_8000.f](libbsam--deprecated--geo_8000-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_800_ini.f](libbsam--deprecated--geo_800_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_80s.f](libbsam--deprecated--geo_80s-f.md) | legacy: excluded by top-level libbsam CMake glob | 4 | 4 |
| [source/libbsam/deprecated/geo_90s.f](libbsam--deprecated--geo_90s-f.md) | legacy: excluded by top-level libbsam CMake glob | 3 | 3 |
| [source/libbsam/deprecated/geo_dir.f](libbsam--deprecated--geo_dir-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 2 |
| [source/libbsam/deprecated/geo_ext_new.f](libbsam--deprecated--geo_ext_new-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_ini.f](libbsam--deprecated--geo_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/geo_inv.f](libbsam--deprecated--geo_inv-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 0 |
| [source/libbsam/deprecated/geo_pol.f](libbsam--deprecated--geo_pol-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/geo_rev_CUBE.f](libbsam--deprecated--geo_rev_cube-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 2 |
| [source/libbsam/deprecated/geo_srf.f](libbsam--deprecated--geo_srf-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 2 |
| [source/libbsam/deprecated/iap_crack.f](libbsam--deprecated--iap_crack-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/iap_edg.f](libbsam--deprecated--iap_edg-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/iap_fun.f](libbsam--deprecated--iap_fun-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/iap_funx.f](libbsam--deprecated--iap_funx-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/iap_mat.f](libbsam--deprecated--iap_mat-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/iap_nod.f](libbsam--deprecated--iap_nod-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/iap_sle.f](libbsam--deprecated--iap_sle-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/iap_vec11.f](libbsam--deprecated--iap_vec11-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/iap_vec12.f](libbsam--deprecated--iap_vec12-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/ibn_bcm.f](libbsam--deprecated--ibn_bcm-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 17 |
| [source/libbsam/deprecated/ibn_con.f](libbsam--deprecated--ibn_con-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/ibn_crst.f](libbsam--deprecated--ibn_crst-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/ibn_fnm_contact1.f](libbsam--deprecated--ibn_fnm_contact1-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 9 |
| [source/libbsam/deprecated/ibn_fnm_Gcluster.f](libbsam--deprecated--ibn_fnm_gcluster-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/ibn_loa.f](libbsam--deprecated--ibn_loa-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/ibn_pen_fatigue_cycles.f](libbsam--deprecated--ibn_pen_fatigue_cycles-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/ibn_penalty_connection.f](libbsam--deprecated--ibn_penalty_connection-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/ibn_rc1.f](libbsam--deprecated--ibn_rc1-f.md) | legacy: excluded by top-level libbsam CMake glob | 4 | 12 |
| [source/libbsam/deprecated/invrse.f](libbsam--deprecated--invrse-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/lam_gen.f](libbsam--deprecated--lam_gen-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/lam_ini.f](libbsam--deprecated--lam_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/lsr_cpo.f](libbsam--deprecated--lsr_cpo-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 8 |
| [source/libbsam/deprecated/lsr_crint.f](libbsam--deprecated--lsr_crint-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/lsr_crOUT.f](libbsam--deprecated--lsr_crout-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/lsr_crOUTcon.f](libbsam--deprecated--lsr_croutcon-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/lsr_dam2.f](libbsam--deprecated--lsr_dam2-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 10 |
| [source/libbsam/deprecated/lsr_dcm.f](libbsam--deprecated--lsr_dcm-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/lsr_dir.f](libbsam--deprecated--lsr_dir-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 2 |
| [source/libbsam/deprecated/lsr_embed.f](libbsam--deprecated--lsr_embed-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/lsr_emOUTcon.f](libbsam--deprecated--lsr_emoutcon-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/lsr_Gcluster.f](libbsam--deprecated--lsr_gcluster-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 11 |
| [source/libbsam/deprecated/lsr_Gcrack.f](libbsam--deprecated--lsr_gcrack-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/lsr_mat.f](libbsam--deprecated--lsr_mat-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/lsr_msh.f](libbsam--deprecated--lsr_msh-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/lsr_out.f](libbsam--deprecated--lsr_out-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 12 |
| [source/libbsam/deprecated/lsr_out_T2.f](libbsam--deprecated--lsr_out_t2-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 10 |
| [source/libbsam/deprecated/lsr_out_T3c.f](libbsam--deprecated--lsr_out_t3c-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 9 |
| [source/libbsam/deprecated/lsr_pat.f](libbsam--deprecated--lsr_pat-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/lsr_ppo.f](libbsam--deprecated--lsr_ppo-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/lsr_rcc2_coord.f](libbsam--deprecated--lsr_rcc2_coord-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/lsr_rcc2_NL_adh.f](libbsam--deprecated--lsr_rcc2_nl_adh-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 13 |
| [source/libbsam/deprecated/lsr_rcc2_T2.f](libbsam--deprecated--lsr_rcc2_t2-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 13 |
| [source/libbsam/deprecated/lsr_rcc2_T3c.f](libbsam--deprecated--lsr_rcc2_t3c-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 13 |
| [source/libbsam/deprecated/lsr_rcc2_T3v.f](libbsam--deprecated--lsr_rcc2_t3v-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 13 |
| [source/libbsam/deprecated/lsr_rccx.f](libbsam--deprecated--lsr_rccx-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 13 |
| [source/libbsam/deprecated/lsr_rev.f](libbsam--deprecated--lsr_rev-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/lsr_trk.f](libbsam--deprecated--lsr_trk-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/lsr_trk_cr.f](libbsam--deprecated--lsr_trk_cr-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/lsr_vol.f](libbsam--deprecated--lsr_vol-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/mat_fai.f](libbsam--deprecated--mat_fai-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 8 |
| [source/libbsam/deprecated/mat_stf.f90](libbsam--deprecated--mat_stf-f90.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/mat_strng.f](libbsam--deprecated--mat_strng-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/mdl_fcc.f](libbsam--deprecated--mdl_fcc-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 8 |
| [source/libbsam/deprecated/mdl_fccx.f](libbsam--deprecated--mdl_fccx-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 11 |
| [source/libbsam/deprecated/mdl_nod.f](libbsam--deprecated--mdl_nod-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/mnbrak.f](libbsam--deprecated--mnbrak-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 13 |
| [source/libbsam/deprecated/objfunc.f](libbsam--deprecated--objfunc-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/objfunc_dot.f](libbsam--deprecated--objfunc_dot-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/out_crk_sik.f](libbsam--deprecated--out_crk_sik-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/out_out.f](libbsam--deprecated--out_out-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/out_special.f](libbsam--deprecated--out_special-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/out_vtk.f90](libbsam--deprecated--out_vtk-f90.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/oxd_Constitutive.f](libbsam--deprecated--oxd_constitutive-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/oxd_CPO.f](libbsam--deprecated--oxd_cpo-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/oxd_file.f](libbsam--deprecated--oxd_file-f.md) | legacy: excluded by top-level libbsam CMake glob | 2 | 8 |
| [source/libbsam/deprecated/prc_cnt.f](libbsam--deprecated--prc_cnt-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/prc_cyk.f](libbsam--deprecated--prc_cyk-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 2 |
| [source/libbsam/deprecated/prc_dam.f](libbsam--deprecated--prc_dam-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/prc_ini.f](libbsam--deprecated--prc_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/prc_msh.f](libbsam--deprecated--prc_msh-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 8 |
| [source/libbsam/deprecated/s00funct.f](libbsam--deprecated--s00funct-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/set_dir.f](libbsam--deprecated--set_dir-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/set_fcc_Gcluster.f](libbsam--deprecated--set_fcc_gcluster-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 10 |
| [source/libbsam/deprecated/set_fccx.f](libbsam--deprecated--set_fccx-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 12 |
| [source/libbsam/deprecated/set_mfn.f](libbsam--deprecated--set_mfn-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/set_msh.f](libbsam--deprecated--set_msh-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/sf_dine.f](libbsam--deprecated--sf_dine-f.md) | legacy: excluded by top-level libbsam CMake glob | 14 | 69 |
| [source/libbsam/deprecated/sf_order.f](libbsam--deprecated--sf_order-f.md) | legacy: excluded by top-level libbsam CMake glob | 8 | 59 |
| [source/libbsam/deprecated/spl_bas.f](libbsam--deprecated--spl_bas-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/spl_bas_gen.f](libbsam--deprecated--spl_bas_gen-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 5 |
| [source/libbsam/deprecated/spl_basx.f](libbsam--deprecated--spl_basx-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/spl_basx_gen.f](libbsam--deprecated--spl_basx_gen-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/spl_extension.f](libbsam--deprecated--spl_extension-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/spl_ide.f](libbsam--deprecated--spl_ide-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 6 |
| [source/libbsam/deprecated/spl_in5n.f](libbsam--deprecated--spl_in5n-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 11 |
| [source/libbsam/deprecated/spl_ini.f](libbsam--deprecated--spl_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/spl_lexpan.f](libbsam--deprecated--spl_lexpan-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/spl_nod.f](libbsam--deprecated--spl_nod-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/spl_support.f](libbsam--deprecated--spl_support-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/spl_val_ini.f](libbsam--deprecated--spl_val_ini-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/spl_val_point.f](libbsam--deprecated--spl_val_point-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/spl_valn.f](libbsam--deprecated--spl_valn-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 8 |
| [source/libbsam/deprecated/spl_values.f](libbsam--deprecated--spl_values-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 8 |
| [source/libbsam/deprecated/str_cluster_side.f](libbsam--deprecated--str_cluster_side-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/str_dly.f](libbsam--deprecated--str_dly-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 1 |
| [source/libbsam/deprecated/str_embed.f](libbsam--deprecated--str_embed-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/str_evl.f](libbsam--deprecated--str_evl-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 4 |
| [source/libbsam/deprecated/str_evl2.f](libbsam--deprecated--str_evl2-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 3 |
| [source/libbsam/deprecated/str_fcc_contact.f](libbsam--deprecated--str_fcc_contact-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 11 |
| [source/libbsam/deprecated/str_msh.f](libbsam--deprecated--str_msh-f.md) | legacy: excluded by top-level libbsam CMake glob | 1 | 7 |
| [source/libbsam/deprecated/Unit_box.f](libbsam--deprecated--unit_box-f.md) | legacy: excluded by top-level libbsam CMake glob | 3 | 6 |
| [source/libbsam/fai_crt.f90](libbsam--fai_crt-f90.md) | active solver/library source | 5 | 65 |
| [source/libbsam/fai_ini.f90](libbsam--fai_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/Gamma.f90](libbsam--gamma-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/gloarr_m.f90](libbsam--gloarr_m-f90.md) | active solver/library source | 0 | 0 |
| [source/libbsam/gnu_specific/gnu_ifport.f90](libbsam--gnu_specific--gnu_ifport-f90.md) | conditional compiler compatibility source | 2 | 5 |
| [source/libbsam/iap_ini.f90](libbsam--iap_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/iap_matrix.f90](libbsam--iap_matrix-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/iap_mic_pointers.f90](libbsam--iap_mic_pointers-f90.md) | active solver/library source | 1 | 6 |
| [source/libbsam/ibn_Bconditions.f90](libbsam--ibn_bconditions-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/ibn_connections.f90](libbsam--ibn_connections-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/ibn_dis.f90](libbsam--ibn_dis-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/ibn_dof_setup.f90](libbsam--ibn_dof_setup-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/ibn_fnm_NL.f90](libbsam--ibn_fnm_nl-f90.md) | active solver/library source | 1 | 4 |
| [source/libbsam/ibn_ini.f90](libbsam--ibn_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/ibn_ini_tools.f90](libbsam--ibn_ini_tools-f90.md) | active solver/library source | 5 | 15 |
| [source/libbsam/ibn_iter_stop.f90](libbsam--ibn_iter_stop-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/ibn_load.f90](libbsam--ibn_load-f90.md) | active solver/library source | 3 | 13 |
| [source/libbsam/ibn_load_icrement.f90](libbsam--ibn_load_icrement-f90.md) | active solver/library source | 1 | 7 |
| [source/libbsam/ibn_MIC_fatigue.f90](libbsam--ibn_mic_fatigue-f90.md) | active solver/library source | 1 | 5 |
| [source/libbsam/ibn_MIC_fatigue_2D.f90](libbsam--ibn_mic_fatigue_2d-f90.md) | active solver/library source | 1 | 5 |
| [source/libbsam/ibn_MIC_out.f90](libbsam--ibn_mic_out-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/ibn_mic_pointers.f90](libbsam--ibn_mic_pointers-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/ibn_mkrg.f90](libbsam--ibn_mkrg-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/ibn_mkrs.f90](libbsam--ibn_mkrs-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/ibn_nonlinear.f90](libbsam--ibn_nonlinear-f90.md) | active solver/library source | 1 | 16 |
| [source/libbsam/ibn_outputs.f90](libbsam--ibn_outputs-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/ibn_pen_fatigue.f90](libbsam--ibn_pen_fatigue-f90.md) | active solver/library source | 1 | 5 |
| [source/libbsam/ibn_pen_fatigue_2D.f90](libbsam--ibn_pen_fatigue_2d-f90.md) | active solver/library source | 1 | 5 |
| [source/libbsam/ibn_pen_hist_out.f90](libbsam--ibn_pen_hist_out-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/ibn_penalty_interface.f90](libbsam--ibn_penalty_interface-f90.md) | active solver/library source | 4 | 16 |
| [source/libbsam/ibn_penalty_MIC.f90](libbsam--ibn_penalty_mic-f90.md) | active solver/library source | 2 | 10 |
| [source/libbsam/ibn_rc1.f90](libbsam--ibn_rc1-f90.md) | active solver/library source | 4 | 18 |
| [source/libbsam/ibn_transform.f90](libbsam--ibn_transform-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/inp_begin.f90](libbsam--inp_begin-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/inp_block.f90](libbsam--inp_block-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/inp_end.f90](libbsam--inp_end-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/inp_ini.f90](libbsam--inp_ini-f90.md) | active solver/library source | 1 | 0 |
| [source/libbsam/inp_star.f90](libbsam--inp_star-f90.md) | active solver/library source | 1 | 2 |
| [source/libbsam/input_m.f90](libbsam--input_m-f90.md) | active solver/library source | 0 | 0 |
| [source/libbsam/interface_material.f90](libbsam--interface_material-f90.md) | active solver/library source | 14 | 40 |
| [source/libbsam/LaRC03_UVARM_v1.f90](libbsam--larc03_uvarm_v1-f90.md) | active solver/library source | 6 | 36 |
| [source/libbsam/LaRC_3D-CGD.f90](libbsam--larc_3d-cgd-f90.md) | active solver/library source | 2 | 37 |
| [source/libbsam/license.f90](libbsam--license-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/mat_fai.f90](libbsam--mat_fai-f90.md) | active solver/library source | 1 | 12 |
| [source/libbsam/mat_ini.f90](libbsam--mat_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/mat_stiffness.f90](libbsam--mat_stiffness-f90.md) | active solver/library source | 8 | 61 |
| [source/libbsam/mat_strng.f90](libbsam--mat_strng-f90.md) | active solver/library source | 1 | 6 |
| [source/libbsam/material.f90](libbsam--material-f90.md) | active solver/library source | 24 | 79 |
| [source/libbsam/material_param.f90](libbsam--material_param-f90.md) | active solver/library source | 8 | 44 |
| [source/libbsam/matinv.f90](libbsam--matinv-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/minvrt.f90](libbsam--minvrt-f90.md) | active solver/library source | 2 | 7 |
| [source/libbsam/mises.f90](libbsam--mises-f90.md) | active solver/library source | 1 | 6 |
| [source/libbsam/mod_fe_collection.f90](libbsam--mod_fe_collection-f90.md) | active solver/library source | 3 | 9 |
| [source/libbsam/mod_fe_elem_c3d10.f90](libbsam--mod_fe_elem_c3d10-f90.md) | active solver/library source | 48 | 205 |
| [source/libbsam/mod_fe_elem_c3d4.f90](libbsam--mod_fe_elem_c3d4-f90.md) | active solver/library source | 48 | 205 |
| [source/libbsam/mod_fe_elem_c3d8.f90](libbsam--mod_fe_elem_c3d8-f90.md) | active solver/library source | 41 | 183 |
| [source/libbsam/mod_fe_elem_lc3d8.f90](libbsam--mod_fe_elem_lc3d8-f90.md) | active solver/library source | 30 | 113 |
| [source/libbsam/mod_fe_elem_x3d8.f90](libbsam--mod_fe_elem_x3d8-f90.md) | active solver/library source | 29 | 127 |
| [source/libbsam/mod_fe_elem_y3d8.f90](libbsam--mod_fe_elem_y3d8-f90.md) | active solver/library source | 41 | 194 |
| [source/libbsam/mod_fe_element_library.f90](libbsam--mod_fe_element_library-f90.md) | active solver/library source | 24 | 111 |
| [source/libbsam/mod_fe_input.f90](libbsam--mod_fe_input-f90.md) | active solver/library source | 60 | 261 |
| [source/libbsam/mod_fe_matrix_operations.f90](libbsam--mod_fe_matrix_operations-f90.md) | active solver/library source | 11 | 79 |
| [source/libbsam/mod_fe_module.f90](libbsam--mod_fe_module-f90.md) | active solver/library source | 27 | 115 |
| [source/libbsam/mod_fe_output.f90](libbsam--mod_fe_output-f90.md) | active solver/library source | 1 | 5 |
| [source/libbsam/mod_fe_solver.f90](libbsam--mod_fe_solver-f90.md) | active solver/library source | 2 | 1 |
| [source/libbsam/mod_fe_topology.f90](libbsam--mod_fe_topology-f90.md) | active solver/library source | 3 | 9 |
| [source/libbsam/mod_fe_twins.f90](libbsam--mod_fe_twins-f90.md) | active solver/library source | 21 | 72 |
| [source/libbsam/mod_fe_types.f90](libbsam--mod_fe_types-f90.md) | active solver/library source | 10 | 22 |
| [source/libbsam/mod_fe_utilities.f90](libbsam--mod_fe_utilities-f90.md) | active solver/library source | 21 | 55 |
| [source/libbsam/module3.f90](libbsam--module3-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/module4.f90](libbsam--module4-f90.md) | active solver/library source | 0 | 0 |
| [source/libbsam/module_alloc.f90](libbsam--module_alloc-f90.md) | active solver/library source | 24 | 66 |
| [source/libbsam/moisture.f90](libbsam--moisture-f90.md) | active solver/library source | 6 | 7 |
| [source/libbsam/mpi_util.f90](libbsam--mpi_util-f90.md) | active solver/library source | 18 | 20 |
| [source/libbsam/nrutil.f90](libbsam--nrutil-f90.md) | active solver/library source | 18 | 39 |
| [source/libbsam/out_datafile.f90](libbsam--out_datafile-f90.md) | active solver/library source | 1 | 6 |
| [source/libbsam/out_sheff.f90](libbsam--out_sheff-f90.md) | active solver/library source | 1 | 6 |
| [source/libbsam/pardisoD.f90](libbsam--pardisod-f90.md) | active solver/library source | 1 | 9 |
| [source/libbsam/pligcoe_bsam.f90](libbsam--pligcoe_bsam-f90.md) | active solver/library source | 36 | 249 |
| [source/libbsam/sf_matri.f90](libbsam--sf_matri-f90.md) | active solver/library source | 14 | 87 |
| [source/libbsam/solve_ini.f90](libbsam--solve_ini-f90.md) | active solver/library source | 4 | 7 |
| [source/libbsam/solvers.f90](libbsam--solvers-f90.md) | active solver/library source | 2 | 12 |
| [source/libbsam/spline_fit_m.f90](libbsam--spline_fit_m-f90.md) | active solver/library source | 3 | 11 |
| [source/libbsam/sprmat.f90](libbsam--sprmat-f90.md) | active solver/library source | 23 | 82 |
| [source/libbsam/stat_dist_ini.f90](libbsam--stat_dist_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/statistical_dist.f90](libbsam--statistical_dist-f90.md) | active solver/library source | 7 | 14 |
| [source/libbsam/string.f90](libbsam--string-f90.md) | active solver/library source | 109 | 215 |
| [source/libbsam/stringmod.f90](libbsam--stringmod-f90.md) | active solver/library source | 42 | 97 |
| [source/libbsam/sveltmem.f90](libbsam--sveltmem-f90.md) | active solver/library source | 0 | 0 |
| [source/libbsam/sys.f90](libbsam--sys-f90.md) | active solver/library source | 13 | 18 |
| [source/libbsam/table.f90](libbsam--table-f90.md) | active solver/library source | 4 | 8 |
| [source/libbsam/table_ini.f90](libbsam--table_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/timing.f90](libbsam--timing-f90.md) | active solver/library source | 4 | 7 |
| [source/libbsam/transformation_matrices.f90](libbsam--transformation_matrices-f90.md) | active solver/library source | 1 | 3 |
| [source/libbsam/Trimult_1.f90](libbsam--trimult_1-f90.md) | active solver/library source | 1 | 15 |
| [source/libbsam/ufunction.f90](libbsam--ufunction-f90.md) | active solver/library source | 7 | 28 |
| [source/libbsam/ufunction_ini.f90](libbsam--ufunction_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/usf_ini.f90](libbsam--usf_ini-f90.md) | active solver/library source | 1 | 1 |
| [source/libbsam/usf_val.f90](libbsam--usf_val-f90.md) | active solver/library source | 2 | 8 |
| [source/libbsam/varnam.f90](libbsam--varnam-f90.md) | active solver/library source | 1 | 0 |
| [source/license_generator/main.cpp](license_generator--main-cpp.md) | license administration utility | 2 | 1 |
| [source/unit_tests/libbsam/test_cluster_solver.f90](unit_tests--libbsam--test_cluster_solver-f90.md) | test/support source | 2 | 0 |
| [source/unit_tests/libbsam/test_material.f90](unit_tests--libbsam--test_material-f90.md) | test/support source | 1 | 0 |
| [source/unit_tests/libbsam/test_mpi_util.f90](unit_tests--libbsam--test_mpi_util-f90.md) | test/support source | 1 | 0 |
| [source/unit_tests/libbsam/test_stat_table.f90](unit_tests--libbsam--test_stat_table-f90.md) | test/support source | 1 | 0 |
| [source/unit_tests/libbsam/test_string_class.f90](unit_tests--libbsam--test_string_class-f90.md) | test/support source | 1 | 0 |
| [source/unit_tests/libbsam/test_stringmod.f90](unit_tests--libbsam--test_stringmod-f90.md) | test/support source | 1 | 0 |
| [source/unit_tests/libbsam/test_sys.f90](unit_tests--libbsam--test_sys-f90.md) | test/support source | 1 | 0 |
