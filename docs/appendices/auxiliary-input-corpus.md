# Auxiliary input corpus: generated and retained decks

[Documentation home](../../README.md) | [Primary engineering input corpus](input-corpus.md) | [Machine-readable auxiliary inventory](auxiliary-input-inventory.json)

Snapshot date: **2026-12-03**. This appendix supplements the primary example/project inventory with retained solver decks and generated fixtures from four explicitly bounded workspace roots. These files are evidence about text that exists locally. Their presence is not independent verification that a deck parses, solves, or yields correct engineering results. No agent API is documented here.

## Search and hashing method

The scan included `.in`, `.inp`, and `.ele` files under `runs`, `.bsam-agent`, `bsam agent`, and `bsam-agent-audit-2026-11-04`, relative to the original BSAM workspace. Hidden and ignored files were explicitly included. Folders named `node_modules`, `.venv`, `venv`, `models`, `model-cache`, `.git`, and `__pycache__` were excluded. It did not scan unrelated user-account folders, operating-system directories, or model/dependency content. All 1,392 discovered files were readable; there were zero read failures.

Each file was read as a binary stream to compute SHA-256 of its exact bytes and to scan each text line locally. File contents were not copied into this documentation repository. The JSON records relative provenance paths, sizes, hashes, line counts, broad fixture/artifact context, recognized block tokens, and normalized command tokens. Those paths are provenance labels rather than links expected to resolve after upload. UTF-8 was used for lexical scanning with replacement for undecodable bytes; hashes use raw bytes and are unaffected by decoding. Windows long-path handling was used for nested test artifacts.

The enumeration was equivalent to this bounded command, followed by streaming hash/lexical processing:

```powershell
rg --files --hidden --no-ignore runs .bsam-agent "bsam agent" bsam-agent-audit-2026-11-04 `
  -g "*.in" -g "*.inp" -g "*.ele" `
  -g "!**/node_modules/**" -g "!**/.venv/**" -g "!**/venv/**" `
  -g "!**/models/**" -g "!**/model-cache/**" -g "!**/.git/**" -g "!**/__pycache__/**"
```

Without `--hidden --no-ignore`, only 25 files were returned: most retained fixtures live under ignored generated-artifact directories. The larger count below therefore reflects the requested accessible auxiliary input scope. A case-insensitive extension re-enumeration returned the same 1,392 paths.

## Counts and duplicate relationships

| Auxiliary root | Files | Bytes | Distinct SHA-256 contents within root | Extensions |
|---|---:|---:|---:|---|
| `runs` | 0 | 0 | 0 | none |
| `.bsam-agent` | 3 | 3,712,075 | 2 | .in: 3 |
| `bsam agent` | 1,379 | 68,665,168 | 36 | .in: 1,375, .ele: 4 |
| `bsam-agent-audit-2026-11-04` | 10 | 5,286 | 10 | .ele: 2, .in: 8 |

Across roots: **1,392 files**, **72,382,529 bytes**, and **38 distinct byte contents**. The remaining **1,354 files** repeat a hash already encountered in this auxiliary scan. Per-root unique counts are not additive because roots share fixture copies.

Three auxiliary hashes also occur in the primary inventory. This adds **35 distinct byte contents** to the primary corpus. The primary 53 files contain 51 distinct hashes; the combined bounded scan therefore covers **1,445 files, 353,052,132 bytes, and 86 distinct byte contents**. Distinct hashes still do not mean distinct independent engineering models: a renamed or slightly modified derivative has another hash even when it shares essentially the same mesh and setup.

One 514-byte control fixture occurs **1,207 times**. Two approximately 31 MB TriC artifacts account for most distinct-content bytes. These facts make raw file counts a poor measure of independent syntax or numerical coverage.

## Top-level block-token coverage

Counts mean files containing a noncomment line whose first token matches a recognized BSAM block token. Lines beginning `**`, `#`, or `!` were skipped. This is lexical coverage, not a complete parse or proof that a block is active. "Unique contents" counts each SHA-256 once.

| Token | Files | Unique contents |
|---|---:|---:|
| `BOUNDARY` | 1,371 | 31 |
| `CLUSTERS` | 1,364 | 30 |
| `CONSTITUTIVE` | 1,363 | 29 |
| `CRACK` | 10 | 6 |
| `FAILURE` | 56 | 19 |
| `INPUT` | 1,377 | 32 |
| `MATERIALS` | 1,364 | 30 |
| `SOLVER` | 1,280 | 23 |
| `STATISTICAL` | 17 | 2 |
| `TABLES` | 17 | 2 |
| `UFUNCTIONS` | 17 | 2 |

**UFUNCTIONS** is the only recognized top-level token found here that was absent from the primary engineering-file inventory. It occurs in two distinct fixture contents, repeated across 17 files. `TABLES` and `STATISTICAL` similarly appear in those two small named-data fixture contents; their repeated copies add no independent solver verification.

The scan recognizes the initial token `STATISTICAL`; it does not conflate that prefix with validation of the full closing marker `END STATISTICAL DISTRIBUTIONS`. `INPUT` without a complete model, malformed decks, and rejection-test files are retained in the metadata because they match the extension-based search.

## Command and subsection coverage

Command counts normalize case, take the prefix before comma/equals options, collapse whitespace, and drop trailing numeric arguments. Comments beginning `**` are excluded. For example, `*NORMAL 0 1 0` and `*normal 1 0 0` both count as `*normal`. This normalization is more aggressive than the primary appendix, whose listed spellings can retain numeric suffixes. Compare the named commands and their actual parser branches rather than directly subtracting those tables.

| Command/subsection | Files | Unique contents |
|---|---:|---:|
| `*boundary` | 2 | 2 |
| `*boundary condition` | 1,278 | 21 |
| `*bounds` | 1 | 1 |
| `*cdm` | 5 | 3 |
| `*clusters` | 47 | 12 |
| `*connections` | 5 | 3 |
| `*constitutive` | 56 | 19 |
| `*convergence` | 1,308 | 22 |
| `*dimensions` | 122 | 23 |
| `*element` | 130 | 27 |
| `*elset` | 122 | 23 |
| `*end` | 25 | 8 |
| `*exclusion` | 2 | 2 |
| `*fiber` | 2 | 2 |
| `*full_field` | 7 | 5 |
| `*g-control` | 1,223 | 3 |
| `*geo_nl` | 1,223 | 3 |
| `*heading` | 3 | 1 |
| `*indefinite` | 7 | 5 |
| `*load` | 2 | 2 |
| `*loading sequence` | 1,277 | 20 |
| `*max_crack_angle` | 2 | 2 |
| `*max_length` | 2 | 2 |
| `*mic` | 7 | 5 |
| `*name` | 1,363 | 29 |
| `*node` | 131 | 28 |
| `*normal` | 10 | 6 |
| `*nset` | 125 | 26 |
| `*orientation` | 115 | 17 |
| `*output` | 1,265 | 9 |
| `*paris law m` | 2 | 2 |
| `*s-n exponent` | 2 | 2 |
| `*section` | 63 | 3 |
| `*selection` | 52 | 15 |
| `*solver` | 1,272 | 17 |
| `*status` | 1,277 | 20 |
| `*stop` | 1,363 | 29 |
| `*surface` | 3 | 1 |
| `*type` | 1,370 | 30 |

No command is promoted to supported syntax solely because it occurs in a fixture. In particular, headings, partial decks, rejection cases, and stale copied syntax may be present. Consult the source parser reference for accepted spellings, required arguments, supported contexts, and compatibility limits.

## Additional useful syntax evidence

| Evidence label in local workspace | What it adds | Evidence limit |
|---|---|---|
| `bsam agent/tests/fixtures/representative_named_data.in` and `autonomous_named_data.in` | Named `UFUNCTIONS`, `TABLES`, and `STATISTICAL` blocks; type-999 references such as `ufunc_name`, `table_name`, and `stat_name_initial` | Small fixtures with incomplete mechanical models; zero constitutive selector and short geometry shells do not establish a solved model |
| `bsam agent/tests/fixtures/unseen_composed_source.in` | Two-cell C3D8 connectivity, named node/element sets, element-set orientation, and `*SECTION, ELSET=..., LAYERS=...` | Construction/inspection fixture; section behavior comes from the active parser, not file presence |
| `bsam agent/tests/fixtures/abaqus_style_mesh.ele` | `NSET,GENERATE`, element-based surface notation, and orientation input in a companion mesh | Companion data is not a standalone solver deck |
| `bsam agent/tests/fixtures/representative_controls.in` | Named PARDISO controls, `*GEO_NL`, G-control, loading sequence, convergence, solver selection, and boundary-local output | Many generated copies repeat this same small control fixture; no numerical confidence multiplier |
| `bsam agent/tests/fixtures/runtime_vtk_output.in` | Boundary-local data-file/VTK format request and full cube-style mechanical associations | Filename and retained outputs are not re-run verification by this corpus scan |
| `bsam agent/artifacts/probes/generated-profile*.in` | Evolution of generated PARDISO/cluster/boundary/load records, including mesh `*BOUNDARY` and `*LOAD` commands | Generation revisions can be partial or superseded; compare exact hash and active source |
| `.bsam-agent` candidates and notch/TriC retained artifacts | Derived variants of available working decks and copied source models | Closely related model content; three hashes repeat primary-corpus inputs |

Source cross-checks establish the following useful relationships:

- `UFUNCTIONS` bodies are collected by `UFUNCTION_INI` and parsed by `class_ufunction` (`ufunction_ini.f90:27-64`; `ufunction.f90:46-99`). Definition names are split into simple tokens; this explains fixture names such as `user-function-curve` resolving to `curve`.
- `*SECTION` requires an existing element set and a positive `LAYERS` count (`mod_fe_input.f90:1015-1063`). Its occurrence in a composed fixture supports an example of that source path; it does not validate layer properties by itself.
- Mesh `*BOUNDARY` and `*LOAD` dispatch to separate readers (`mod_fe_input.f90:520-565`). They are distinct from the top-level BOUNDARY analysis collection.
- Boundary geometry flags such as `GEO_NL` are explicitly searched in the control line (`ibn_ini.f90:147-174`). A lexical `*GEO_NL` count cannot show whether a later solve actually enabled geometric nonlinearity.
- `temp` and `moisture` are explicit table-axis mappings; a fixture label `temperature` can fall through to positional defaults (`table.f90:228-242`). Do not turn a convenient fixture label into an additional documented alias.

See [functions and tables](../reference/functions-and-tables.md), [materials](../reference/materials.md), [mesh commands](../reference/geometry-and-clusters.md), and [boundary conditions and loading](../reference/solver-controls.md) for actual contracts.

## Distinct-content identities

The table lists one compact evidence label per exact hash. `artifact:<digest-prefix>/<basename>` abbreviates generated paths; the JSON preserves every original relative path and all duplicate memberships. "Primary overlap" identifies hashes present in the primary appendix. SHA-256 is an identity check, not a compatibility or validity certificate.

| Representative label | Bytes | Copies in auxiliary roots | Primary overlap | SHA-256 |
|---|---:|---:|---|---|
| `artifact:020d7f365217/coupon.in` | 16 | 3 | no | `020d7f365217ea6f530dea4952f8ddb618bc59587b42c22fdad0c387d893d6fa` |
| `artifact:0278e2fa44c6/coupon.in` | 1,113 | 1 | no | `0278e2fa44c6e3970fa5a833be8438f6326902fac2c868b6e5840ae6e3dc466b` |
| `artifact:064b9994713d/coupon.in` | 1,142 | 1 | no | `064b9994713d0a10dc443557c314dbe40614f439088afbdc22ce3c153bf91592` |
| `bsam agent/notch_v1.changed.in` | 1,855,192 | 2 | no | `0ef1d8d583c56026279af70fc7c2b48070d8bf56cdfcda0627932b1e998f4592` |
| `artifact:129416eeda54/candidate-0001.in` | 1,855,191 | 2 | yes | `129416eeda5453ed0a380a8ba9984f956ba9aa9e1a2a4f4f39a622db83ec3349` |
| `artifact:137c717cbf13/broken.in` | 50 | 7 | no | `137c717cbf1354650497c4cd8cf236bc7f67a4215dbfc6c342ff4263e84ad951` |
| `bsam agent/tests/fixtures/representative_controls.in` | 514 | 1,207 | no | `208252497a81b98b6662be0f7c888cedb02cd17cfaebab8f0531eb81f4582bc1` |
| `bsam agent/tests/fixtures/autonomous_named_data.in` | 519 | 3 | no | `25003fb8dd4ad2b8daac10ee3043dbc10d0484d9a8ebac376e136ce2a3043cde` |
| `artifact:314674ecb400/model.changed.in` | 514 | 12 | no | `314674ecb400df02c4d812805cff1282fb44fc6afeb76ebff932626e87caa4da` |
| `artifact:34d74b206a47/coupon.in` | 1,083 | 2 | no | `34d74b206a478fd57988215c62107530b68f6e9514dfa4a239b98e81e153d8d4` |
| `artifact:3a283653339a/named.in` | 514 | 14 | no | `3a283653339a02a34fb482b79072e2b2f56126bbcf499fac45c57116aa09cc64` |
| `bsam agent/artifacts/probes/generated-profile-0.88.in` | 950 | 1 | no | `41a3a97b1bef1eae47837348344fc6c168068b2f90b327e910aab5cc66ea689f` |
| `bsam agent/artifacts/probes/generated-profile.in` | 948 | 1 | no | `4b111b7dba8d15f3fc5068db77ffb9a1841e3010afe5d318595f0833191eab07` |
| `artifact:4c1cad4b51ae/coupon.in` | 1,693 | 1 | no | `4c1cad4b51ae8bf845c1a9aff13760b13bcff1707debb4098f60d83b7c3bba42` |
| `bsam agent/tests/fixtures/structured_copy_source.in` | 460 | 30 | no | `4f676f4ee40f9cae7077a8691eaf0785d3a59cce81f7975572643da9f71bb7d5` |
| `bsam agent/tests/fixtures/conversational_cracks.in` | 417 | 3 | no | `5b8f0d3ef9e9e2fd634144ec98425b6c25df36fddb21fa999133fad0c4078a4d` |
| `artifact:69832a8cc3b4/model.in` | 18 | 6 | no | `69832a8cc3b4728d54cc21e00703f1ac73ea2ff7048c31eedfa878369eab31a7` |
| `artifact:70c4dcbed2b3/model.changed.in` | 514 | 4 | no | `70c4dcbed2b39208b995d0bbf370edd7921f704e150d7db8904071e30efe3cbd` |
| `bsam agent/artifacts/probes/generated-profile-0.88-v3.in` | 1,265 | 1 | no | `72c33d42994189b45ad1e9c929b25333875f04470bc4ddb811f34bfc3b641203` |
| `bsam agent/artifacts/probes/generated-profile-0.88-v2.in` | 1,265 | 1 | no | `769ea1b1cb73a431c56994eff6378e96fdf1c393b2b75db1b2385a2c076bee2f` |
| `artifact:77bf8fddd42e/renamed.in` | 31,186,760 | 1 | no | `77bf8fddd42e87e8e09cef0917c215648a154dc6be2529c7991c34a4258fda72` |
| `bsam agent/tests/fixtures/runtime_vtk_output.in` | 1,140 | 35 | no | `8670d5610e62f4e726d2f81cbc56056d2288a899d1961e7893a350d06b77942d` |
| `bsam agent/artifacts/probes/generated-profile-0.91-v5.in` | 1,328 | 1 | no | `87510a60e6222dfa03786fa416a28ab8c5df5b0d63e5748c8fc82892d1385fda` |
| `artifact:8ef5e12ed668/model.in` | 31,186,755 | 1 | yes | `8ef5e12ed6687a0af28bc79bd4c6672b51e7e6a70808e794ec4bdd1fd09e34a1` |
| `bsam agent/tests/fixtures/abaqus_style_mesh.ele` | 346 | 3 | no | `8f6e15b766cc454d43a437c2a09bc4f0ccb38829f077211a93d20025807959c1` |
| `artifact:af724b997932/coupon.in` | 1,173 | 1 | no | `af724b9979320bb7a124881857a21579113203020f04456f71a1a446f61f496e` |
| `artifact:b2e7e17d8b32/coupon.in` | 1,197 | 1 | no | `b2e7e17d8b322ad26f031e1911b9a75c00a5a7a5ab6a87ed147ee6bd16150e31` |
| `artifact:b42ff3d7784c/model.in` | 303 | 1 | no | `b42ff3d7784c7642acdca993692dd02f8f1ffd7f38ae887ecc81d4e1d4c33488` |
| `artifact:b7acaa7efef2/notch_v1.in` | 1,855,192 | 1 | yes | `b7acaa7efef23d27f9adcd01fe24ad6d2bc2f5ec9cb997aee221cc562db9010d` |
| `artifact:b7dc4ce3fc10/coupon.in` | 1,029 | 1 | no | `b7dc4ce3fc10760a66ca7367049ed93ee695deeee2b28f45283976698d8d3124` |
| `bsam agent/tests/fixtures/semantic_two_cluster.in` | 515 | 3 | no | `bfe5c46f8c4336489003ace2fe084eb633b309166cdbefa0b488250be67b4fa7` |
| `bsam agent/artifacts/probes/generated-profile-0.88-v4.in` | 1,328 | 1 | no | `cb64cb7efd80b5a354b412870d2b74ea3cef627ed84b458318f2362203ead1a4` |
| `artifact:d528a6a9da6e/invalid.in` | 8 | 4 | no | `d528a6a9da6ea5e2e17f195afb563d107899a8a092b3c22681e0c2fc894a1b8f` |
| `artifact:dcda0510a60c/obsolete.in` | 10 | 1 | no | `dcda0510a60c477c08f15ab58c940b2235fc06cec8cbe86a211c2f984dd9b6e3` |
| `artifact:f459142fe5e6/coupon.in` | 1,098 | 1 | no | `f459142fe5e6ac876c6c9ab0a3b6286f1a0d115a6194859938ebfb09e947f469` |
| `artifact:f506ffe17d8d/coupon.in` | 1,898 | 1 | no | `f506ffe17d8df528a896fbe553d02fb3b95d0701747b2a8b531d513b766c2fa0` |
| `bsam agent/tests/fixtures/unseen_composed_source.in` | 560 | 30 | no | `f8307d8125efae7ca21323b78119e728361e09cddfe8afc3c2f61879d94806dc` |
| `bsam agent/tests/fixtures/abaqus_style_mesh_no_surface.ele` | 301 | 3 | no | `fddb4814188c2f62bc56796e0c7b20e4011bbb2cb326bdff16d85977a73edd1d` |

This inventory records accessible solver-oriented files within the declared roots at the snapshot date. It does not assert that the whole computer has no additional BSAM files, that each artifact was authored independently, or that generated/rejection fixtures are valid engineering inputs. The primary and auxiliary appendices together separate engineering-example evidence from retained development artifacts without changing either source corpus.
