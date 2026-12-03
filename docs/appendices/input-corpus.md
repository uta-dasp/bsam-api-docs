# Local input corpus and provenance

Inventory date: **2026-12-03**. This appendix records the BSAM input files reviewed as evidence for this documentation. The source parser remains the authority for current accepted syntax. File presence, historical output artifacts, and names such as `Elast` or `ND` do not establish numerical verification.

## Search scope

The inventory recursively inspected `bsam20/examples`, `bsam20/regression_tests`, `bsam20/debugging`, and `projects`, plus the adjacent `D:/Partha/input` and `D:/Partha/Zhenjia` folders. It read all discovered `.in`, `.inp`, and `.ele` files in those roots, hashed their bytes, and scanned top-level block names and `*` keywords. It did not scan unrelated operating-system folders, model weights, node dependencies, or personal account directories. Automated-run/agent fixtures are outside this engineering-example inventory; they are not presented as BSAM product APIs.

The `.ele` extension is included because BSAM FE includes use such files. `.dat` output meshes/results are not treated as input decks merely because they are textual. The adjacent `input` directory was empty; `Zhenjia` contained wrapper development files but no matching input decks. No full project decks, copyrighted manuals, or pre-existing result files were copied into the documentation repository.

| Root relative to `D:/Partha` | Input files | Bytes | Extensions |
|---|---:|---:|---|
| `BSAM/bsam20/examples` | 19 | 160,157,387 | .in: 19 |
| `BSAM/bsam20/regression_tests` | 20 | 10,501,671 | .in: 20 |
| `BSAM/bsam20/debugging` | 1 | 27,842,072 | .in: 1 |
| `BSAM/projects` | 13 | 82,168,473 | .ele: 1, .in: 12 |
| `input` | 0 | 0 | none |
| `Zhenjia` | 0 | 0 | none |

Total: **53 input/mesh files**, **280,669,603 bytes**. Of these, 52 are deck files and 1 are companion meshes.

## Observed top-level block coverage

Counts below mean the number of files containing a line whose first token matched the block name. This is a lexical inventory, not a parsed model/activation count. Historical headers, quoted examples or inactive text can still match.

| Block token | Files |
|---|---:|
| `SOLVER` | 52 |
| `BOUNDARY` | 52 |
| `INPUT` | 52 |
| `FAILURE` | 52 |
| `CONSTITUTIVE` | 52 |
| `CRACK` | 42 |
| `MATERIAL` | 39 |
| `APPROXIMATION` | 37 |
| `PROCESS` | 37 |
| `STRUCTURE` | 37 |
| `OUTPUT` | 37 |
| `CLUSTERS` | 15 |
| `MATERIALS` | 13 |
| `USER` | 7 |
| `TABLES` | 1 |
| `STATISTICAL` | 1 |
| `MOISTURE` | 1 |

## Observed subsection and FE command coverage

Each count is the number of files containing the command at least once, with comma/equals arguments stripped and case normalized. Numeric mesh data and comments beginning with `**` are ignored. Command aliases may still appear separately.

| Command / subsection | Files |
|---|---:|
| `*boundary condition` | 12 |
| `*boundary conditions` | 3 |
| `*cdm` | 11 |
| `*connections` | 14 |
| `*constitutive` | 15 |
| `*convergence` | 52 |
| `*crack` | 27 |
| `*crack region` | 21 |
| `*cwv3` | 1 |
| `*dimension` | 40 |
| `*dimensions` | 13 |
| `*element` | 53 |
| `*elset` | 53 |
| `*end` | 14 |
| `*exclusion` | 1 |
| `*fiber` | 2 |
| `*fiber 1.0e-08` | 7 |
| `*fiber 1.d-5` | 1 |
| `*fiber 1.d-8` | 10 |
| `*full_field` | 12 |
| `*g-control` | 21 |
| `*idefinite` | 1 |
| `*indefinite` | 50 |
| `*loadincrem` | 19 |
| `*loading sequence` | 15 |
| `*max	225` | 7 |
| `*max	25` | 2 |
| `*max	336` | 2 |
| `*max	4` | 5 |
| `*max	500` | 2 |
| `*max_crack_angle` | 1 |
| `*max_length 3` | 1 |
| `*maxiterations` | 37 |
| `*mic` | 42 |
| `*min	1` | 18 |
| `*mintime 0` | 1 |
| `*name` | 15 |
| `*node` | 53 |
| `*normal` | 13 |
| `*normal 0 1 0` | 10 |
| `*normal 1 0 0` | 10 |
| `*nset` | 53 |
| `*opt_zone` | 11 |
| `*orientation` | 53 |
| `*output` | 15 |
| `*paris law` | 1 |
| `*paris law m` | 40 |
| `*s-n exponent` | 40 |
| `*selection` | 52 |
| `*status` | 15 |
| `*stop` | 52 |
| `*surface` | 1 |
| `*tension` | 7 |
| `*type` | 15 |
| `*variable` | 26 |

## Per-file identity

Paths are relative to the original `D:/Partha/BSAM` workspace except the adjacent search roots mentioned above. They are provenance labels, not links expected to resolve after uploading this standalone documentation repository. SHA-256 identifies the exact input bytes reviewed. Hashes do not certify solver compatibility.

| Original file | Bytes | SHA-256 | Observed blocks |
|---|---:|---|---|
| `bsam20/examples/OCT2C.in` | 2,012,949 | `7ed713a4b1ab1eab0d1adb54350d4afb1939f40f3cec051103442b136311e1d6` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT2C_short.in` | 2,012,992 | `4416449602ffc2a7d9a1eec1e861c46e1342b16737b53709952ef314411aaaa2` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT2CND.in` | 2,012,355 | `ad3b5b6e9809c64581ea73ce68defb8042650e052b1e489bdf877bad1a7a744f` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT2F.in` | 9,204,490 | `6cb742077af895e212bb2fd338f871b91e51c055f27fc5c5257b8f1bacf74980` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT2FND.in` | 9,203,895 | `1e58b0894670affa9bd4c280710b37d29684d7d05cce21a6eb72c3f39f8003d9` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT2M.in` | 4,488,972 | `52d71561ee99f96f36685f380be1c90fadef58dfd5db916d9c93b4fff53d1843` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT2MND.in` | 4,488,376 | `7b53424fc1208abf069087b9ef2737b8c927f7d1dbf55b4f2fee60b6ddb34a05` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4BC.in` | 4,056,338 | `8668fcdda984cff5984452f8634a8964072dd5d09268c31779d89a36ac86baae` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4BCND.in` | 4,055,266 | `d5e28473c2d2200856cf5c6dfd4d2eeed9a8af77416c47d8a77fb48021d58eb9` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4BF.in` | 18,576,263 | `46d029f926d345a7000eca06630cbc265d4e72d76699ca9425d8f27919be2485` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4BFND.in` | 18,575,187 | `52d15f6d92d331eecdf3fbe3cb3ab64dbe9a69b06c7cae8a1c8b257f986ed6ad` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4BM.in` | 9,052,338 | `7a1c8c32d554d4a8ae242fedd5dfe7aa7d071a63acd49423aef3aaaefa354799` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4BMND.in` | 9,051,272 | `ed24666a6c2a088d60290ad42b1b63a033c590b7d3ae246d5f452ec11d1fcfaf` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4C.in` | 4,056,338 | `fa3c2cc8599f8ea5a526e8aa96f3c2d29fe523495d8b1430d568b34c59f30dee` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4CND.in` | 4,055,276 | `ab38c61e1859ec5b513b348c22ab5eddee576f1b86b39edf8dbf0627e640f19a` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4F.in` | 18,576,263 | `a5d31bb8b3d21b6d5fab7f6ad2d031c88b13b8ecb15010ca98886e67892c2471` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4FND.in` | 18,575,198 | `e318ece97d80646f2cdfa2ffe731ac5fbcede518e365bda6191bd1e43ab38bfc` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4M.in` | 9,052,338 | `03b150c4b1dee005e062b38489bc26d13d23a0e0dfce1a1a9e82675063502742` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/examples/OCT4MND.in` | 9,051,281 | `9a0bcb39707fab24aa75a8757ccf223435558a2ece704a2f4ef7b16c9076bff4` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/B2020.in` | 768,894 | `451381a8d81d072b22b673d1443052c97342be9fb9a1cabe873e6cc0f30b5f0e` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, SOLVER |
| `bsam20/regression_tests/input_files/Basic/Contact.in` | 203,691 | `f586f02b631c36cfd22ad17f93fbeac9a28c687a407c5d0f0eeb83cdab96db19` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STATISTICAL, STRUCTURE, TABLES |
| `bsam20/regression_tests/input_files/Basic/OpenHole_MIC+CDM+Delam.in` | 301,215 | `62d0ad93f27302eeab676363eaefdaf43ae0fdb1066094cd5ca7285f77de2358` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/OpenHole_MIC+CDM+Delam_9.in` | 301,259 | `3bff54d570e7de9ade8da31eb4236e793abbd5baa0fddef7af6a4bb691c4cf33` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/SmallCube_CDM+Delam.in` | 16,646 | `65fdb813a41ed9abb267011ff0d0eb05bdca8fda9825810f7e886b81ababdec9` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/SmallCube_CDM.in` | 16,642 | `41bbe3517baca02f9c4b8eacd66a041a45ab22dfa4e05065e4a23fa499079096` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/SmallCube_Delam.in` | 8,336 | `0211b2becd5374ae1916780ef00ca8026dbe950455c3759d38a5c6398397367e` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SmallCube_Delam_cluster_solver.in` | 8,380 | `05790b0017270a0c43c6f8e2804adc489050458a35d92bb9006bde5275170714` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SmallCube_Elast.in` | 8,382 | `f37d9a43eb73555bd6979fdcd7a01e0be4db8ce9e1c8e192e2cb2e44f69d3c04` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SmallCube_Elast_2020.in` | 7,312 | `4056a4571029db49cad2a64b82443ed1c1e136df72d03ce56f46a259a7e03933` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, SOLVER |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_5x5_MIC+CDM+Delam.in` | 24,897 | `3ec803ded7a73fa0b6387d575e112fcdc02555443a6ad959422e26f2669543c7` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_5x5_MIC.in` | 9,878 | `003f8f71bfb991be20223be237f2cda66ca7fd8bf8db1214d9f6ed00162e55ec` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_CDM.in` | 215,823 | `893fab9d250ccdfd6453df836cc4f8ec6eb9705ed29944bf2bea3004f1a360e1` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_Comp_Delam.in` | 207,548 | `ae897b3344166729178efbe327bd62d2f48cf6c630652e49960df9a6db04a14f` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_Delam.in` | 207,553 | `814659b3bf150082cc726014a6804608512b8cb633f9fe4ce63c6af88c4425c4` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_Elast.in` | 207,580 | `f1ab7d8c39a60e12334bab49fb0cee7c06bab740029cf984475cd7b3ace7e58a` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_MIC+CDM+Delam.in` | 215,845 | `91c2cd7a041658e5c054fa359efbfc425e53050d63104ee4189c2ef350516fc6` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE, USER |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_MIC+Delam.in` | 104,275 | `9d001169b68f0966b75283e4fd501309584a15e6f2d30e26e6bdf07c2fede0db` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Basic/SquarePanel_MIC.in` | 55,510 | `d223d731a1d29e60635c38b77a8bc9457717a6a007786684b1dca0ffdcefd718` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/regression_tests/input_files/Moisture/moisture-test.in` | 7,612,005 | `a6b9002088beeab2b567e904642dec6577b72a81d31d6b3529c3128638c56e59` | APPROXIMATION, BOUNDARY, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIAL, MOISTURE, OUTPUT, PROCESS, SOLVER, STRUCTURE |
| `bsam20/debugging/OHT_cr.in` | 27,842,072 | `dcdaddf449a1e13d6943eff89138994546ea4dd78e443a8fc8a9bdc566031b80` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/eles/block_hex.ELE` | 20,078 | `b0df195c58ebf6c57d67347caf2d72ed7f0193537b27fc20d7a26e8f085255ef` | FE include |
| `projects/notch_v1/notch_v1.agent-8ply.in` | 1,855,191 | `129416eeda5453ed0a380a8ba9984f956ba9aa9e1a2a4f4f39a622db83ec3349` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1.changed-2.in` | 1,855,191 | `129416eeda5453ed0a380a8ba9984f956ba9aa9e1a2a4f4f39a622db83ec3349` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1.changed.in` | 1,855,191 | `626e06d6a186a344efd64dbc6e7f65f80b2a8db7839758ad62d8fed78fbb7100` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1.in` | 1,855,192 | `b7acaa7efef23d27f9adcd01fe24ad6d2bc2f5ec9cb997aee221cc562db9010d` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_3ply.in` | 2,774,310 | `6daebf19102dffcee149b6260860c16d4b9a616e5e748e7d3e9d9f0b2fda89f7` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_4ply.in` | 3,707,484 | `065ea4a4e8060ba02efa813c0b0876c1000587c5cf4285058e9cf08bacedc88c` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_8ply.in` | 7,411,648 | `0fb9b201f9ad0c30f682a517b651ea3a7250fd96662bdd4b37cb7a7361d257dd` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_8ply1.in` | 7,411,648 | `0fb9b201f9ad0c30f682a517b651ea3a7250fd96662bdd4b37cb7a7361d257dd` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_8ply1_corr.in` | 7,412,060 | `6b490de6f057ca49aa0ffcbe3d73252cd1ab8184c155f290598a6dcb90c05701` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_8ply_new.in` | 7,412,046 | `c0daa263ea9e1092e522fc95b5d1ff544496e4253a20b54b5364fc992404874e` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/notch_v1/notch_v1_8ply_solver_current.in` | 7,411,679 | `9a61928cd7315c551fa78c16b4892fb70424fcb57d4a3ad8cf95c6f8e7bd89f2` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |
| `projects/TriC_v311/TriC_v311.in` | 31,186,755 | `8ef5e12ed6687a0af28bc79bd4c6672b51e7e6a70808e794ec4bdd1fd09e34a1` | BOUNDARY, CLUSTERS, CONSTITUTIVE, CRACK, FAILURE, INPUT, MATERIALS, SOLVER |

## Representative uses

- `SmallCube_Elast_2020.in`: compact modern named `BOUNDARY` subsections with explicit cluster geometry and penalty coupling.
- `SmallCube_Delam_cluster_solver.in`: cluster sparse solver configuration; actual MPI availability is build-dependent.
- `SquarePanel_*`: related panel geometry with separately named and combined damage mechanisms.
- `OpenHole_MIC+CDM+Delam*.in`: combined damage and open-hole model examples.
- `moisture-test.in`: external moisture/diffusion coupling example with neighboring utilities.
- `OCT*.in`: large historical OCT meshes, many with legacy syntax; current compatibility must be checked against source.
- `projects/notch_v1/*.in` and `projects/TriC_v311/TriC_v311.in`: applied project input practice and changed variants; no claim that old result files were produced by these exact bytes.

The new `examples/elastic-cube.in` is a separate synthetic documentation example and is intentionally not counted as pre-existing evidence. Its validation status is described in [Worked examples](../guides/worked-examples.md).
