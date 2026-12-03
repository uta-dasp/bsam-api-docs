# Connections between clusters

Connections combine the selected clusters into one boundary value problem. Place `*connections` inside the modern `BOUNDARY` problem after the problem type/name and other appropriate controls. This is a boundary subblock; `CONSTITUTIVE` is a separate top-level definition of the physical interface law.

**Evidence:** `bsam20/source/libbsam/ibn_ini.f90`, `IBN_INI:536–943`; `ibn_connections.f90`, `ibn_connections`; `connect_m2.f90`, `connect_m2_sheff`; `connect_m2_VTMS.f90`, `connect_m2_vtms_omp`; `connect_nodal.f90`, `connect_nodal`; `contact_surf.f90`. Manual context: *BSAM2020_Edit_026*, “BOUNDARY / *connections.” Snippets here are input fragments, not runtime-validated complete models.

## Header and reference conventions

A connection starts with a data row containing `type=...` and may have `name=...`. Subsequent data rows belong to that connection until its type-specific termination. The whole subblock ends when the next star command or `END` is encountered.

| Header key | Type/default | Meaning |
|---|---|---|
| `type` | Required token | `-2`, `nodal`, or `surface` selects a supported construction path. `-21` is recognized by input but lacks a corresponding construction case in this snapshot. |
| `name` | String; `connectionN` | Human-readable connection name. |
| `tolerance` | Real; `1e-5` for penalty/surface | Search tolerance passed to the chosen algorithm. SHEFF defines this against element parametric coordinates, so it is dimensionless there; verify the selected path rather than treating it as a universal physical gap length. |
| `search` | `vtms` default for `-2`; explicitly use `sheff` for surface | Selects VTMS/precomputed search or embedded SHEFF geometry search. |
| `component` | `xyz` default for nodal | Translational components to tie, e.g. `x`, `yz`, `xyz`; converted internally to a component code. |

The parser stores at most eight tokens per connection row, corresponding to four key/value pairs, except the special `last=` list. Keep each row within that limit. Header `component` and `tolerance` share an internal temporary variable; use only the field applicable to that connection type.

`mset=cluster_name.node_set_name` and `sset=cluster_name.node_set_name` identify actual node sets, with a period separating the cluster and set. Names must resolve within the clusters participating in the current boundary problem. A cluster can exist globally and still be unavailable when the problem's `*clusters` restriction excludes it. Set resolution is case-insensitive; lowercase cluster names are the safest convention because clusters are stored in lowercase and their lookup is a direct comparison. The current set resolver returns `nset%id`, which is established by `*SELECTION` rather than by merely creating `*NSET`; allocate/match numbered node selections for connected node sets as explained in [geometry and clusters](geometry-and-clusters.md#numbered-selections).

`constitutive=id` is an integer reference to `CONSTITUTIVE`. Legacy `material=id` and `failure=id` fields are also parsed in penalty/surface rows; a constitutive reference is the clearer current interface because it packages the material/failure relationship. See [materials](materials.md) and [failure and cracks](failure-and-cracks.md).

## Penalty/variational interface: `type=-2`

```text
*connections
type=-2,name=ply_interfaces,tolerance=1.e-5,search=sheff
mset=ply1.interface,constitutive=2
mset=ply2.interface,constitutive=2
last=core
```

| Record | Arguments | Role |
|---|---|---|
| Header | `type=-2,name=...,tolerance=...,search=...` | Selects the penalty interface search/construction. |
| Master row, repeated | `mset=cluster.nset,constitutive=id` | Nodes/associated interface source and the law for that master row. |
| Optional paired row form | `mset=cluster.nset,sset=other.nset,constitutive=id` | Provides an explicit slave node set where the chosen construction path supports it. Keep its intended role consistent with the local working input. |
| Required terminal row | `last=cluster1,cluster2,...` or `last=none` | Lists terminal receiver clusters or explicitly supplies no terminal receiver list. |

At least one master/data row is required before `last`. Each terminal entry is a **cluster name**, not `cluster.nset`. The reader searches forward for a row whose first field is `last`; do not omit it or replace it with the next connection's header. Only one terminal list belongs to a penalty connection. `last=none` leaves the terminal-cluster array unallocated and relies on the earlier master/slave construction.

The manual's ordered connection model makes each master connect to eligible master/slave sets below it, plus terminal clusters. Therefore master order can change the interface population; this is not a symmetric unordered list of cluster names. The exact eligible faces, quadrature points, and overlap tolerance come from the selected search implementation. The physical relation uses a penalty/cohesive law and may add interface forces/stiffness between independently discretized submodels; it is not a shared-node merge.

`search=vtms` maps to internal search code 1 and calls `connect_m2_vtms_omp`; `search=sheff` maps to code 2 and calls `connect_m2_sheff`. The old manual states that VTMS provides the search information, whereas SHEFF searches within BSAM. Check that any externally prepared search data matches the current mesh/transforms. This documentation does not distribute VTMS output or validate a particular binary's search-file format.

### Parsed `-21` limitation

The input parser groups `-21` with `-2` and stores it in the connection list. However, `ibn_connections` builds penalty connections only under `CASE(-1,-2)`, and its second loop handles `-3` and `888`. No `-21` construction case appears there. **Accepted syntax is insufficient evidence that `type=-21` produces an interface in this source snapshot.** Do not substitute `-21` for `-2` on the basis of its input branch alone.

## Pairwise nodal tie: `type=nodal`

```text
*connections
type=nodal,name=edge_tie,component=xyz
mset=left.edge
sset=right.edge
```

The header is followed by exactly two side rows. The parser examines the first token of each row for `mset` or `sset`; provide one of each in the shown order. Each row can list multiple hierarchical node-set references, within the row token capacity, e.g. `mset=a.edge,b.edge`. The helper expands the sides into lists of degrees of freedom. The `component` string selects x/y/z components and defaults to all three (internal code `123`).

`connect_nodal` pairs the resulting DOF lists in their stored order and ties them by modifying the global equation constraints. It performs no nearest-neighbor geometric remapping or automatic sorting. Both sides must describe matching node/DOF order, not merely the same physical surface. Its mismatch test stops when both list lengths are nonzero and unequal; empty lists should still be treated as invalid model input even where that condition does not catch them.

This connection is useful for matching meshes and selected displacement continuity. It has no independent cohesive stiffness/damage law, search tolerance, or `last=` row. It does not consume `constitutive=` data. Historical manual prose mentions `nset1`/`nset2`; the inspected modern parser expects `mset`/`sset`.

Sources: `IBN_INI:798–837`; `connect_nodal.f90:1–144`.

## Sliding/contact interface: `type=surface`

```text
*connections
type=surface,name=contact,tolerance=1.e-5,search=sheff
mset=tool.contact,sset=specimen.surface,constitutive=3
```

Each body row contains a primary/master node set and a secondary/slave node set, plus the interface constitutive law. Multiple pair rows are permitted. This connection ends at the next `type=` row or the end of `*connections`; there is no `last=` row. It is stored with internal connection code `-3`.

The manual describes dynamic pairing for sliding and anti-penetration: master nodes are searched against the secondary surface and updated through the contact algorithm. The current parser sets the surface search field to 3 only when `search` begins with `shef`. Supply `search=sheff` explicitly. There is no demonstrated default or VTMS alternative for this path.

The surface reader also recognizes legacy `material=` and `failure=` integer fields. Use the current `constitutive=` relationship and a suitable contact/interface law; assigning a bulk constitutive model to a contact pair does not become physically meaningful simply because its ID resolves.

Sources: `IBN_INI:838–943`; `ibn_connections.f90:68–78`; `contact_surf.f90`.

## Multiple connections and execution order

One `*connections` block may contain several connection headers. Each `type` row starts a new connection, and names default independently to `connectionN`. Penalty definitions require their `last=` terminator before the next header. Nodal definitions consume two rows; surface definitions consume rows through the next header.

Execution order differs from textual order: `ibn_connections` first constructs all supported penalty connections, then loops again for surface contact and nodal ties. The manual says only one volume `-2` connection should be used; the current parser allocates arrays for multiple such records, but that alone does not establish that overlapping volume connections are safe. A conservative model follows the manual's one-volume-connection convention and validates any deliberate extension against construction counts and physics.

## Checks before interpreting results

- Resolve both halves of every `cluster.set` reference, including boundary cluster restrictions.
- Inspect actual interface/search counts, not only the number of parsed connection records.
- For nodal ties, compare ordered side lists and selected components explicitly.
- For penalty and cohesive laws, keep stiffness units consistent with traction per separation and check that search tolerance does not join unintended surfaces. In SHEFF the tolerance is expressed in element parametric coordinates.
- For surface contact, explicitly select SHEFF and verify normal/orientation and sliding behavior in a small model.
- Treat parsed `-21` as an unresolved construction gap in this snapshot.

A model with no built interface may still reach the solver and produce disconnected-body singularities or misleading deformation. Connection verification is part of model interpretation.
