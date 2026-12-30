# Residual linkage packet census (v1)

- Date: 2026-07-12
- Agent: codex (`linkage_motifs` campaign route)
- Durable verifier: `experiments/wide-sperner/residual_linkage_packet_census.py`
- Reproduction: `bash tools/uv-run python experiments/wide-sperner/residual_linkage_packet_census.py`
- Source certificates: `data/wide-sperner/n4_scd_flow_census_v1.json`,
  `data/wide-sperner/n5_scd_exact_cover_census_v1.json`
- Algebra/module data: owner's Kotlin FD-applet only
- Scope: all existing 654 four-simple and 183 five-simple applet-certified
  representation-finite quadratic-monomial string cases. This is the whole
  existing corpus, not an exhaustive family of representation-finite algebras.

## Full/T1-stuck rank-one sources

The stored linkage paths contain exactly the number of distinct third core
fibers forced by Filter-Top Rigidity:

| rank | full sources | third fibers per path | min T2 = 0 | min T2 = 1 | min T2 >= 2 |
|---:|---:|---:|---:|---:|---:|
| 4 | 549 | 1 | 43 | 506 | 0 |
| 5 | 64 | 2 | 3 | 61 | 0 |

The last three columns minimize over all individual saturated paths from the
source to a positive-deviation symmetric-rank target; they ignore collisions.
Thus the precise surviving local conjecture suggested by this corpus is a
single-subdivision path, not a one-bridge-fiber path.

## Genuine rank-two stuck cores at n=5

All 1,714 rank-two T1-stuck cores have the following baseline-free local
escape:

- 1,390 have a direct transverse cover to a positive-deviation rank-three
  core: 402 T1 and 988 T2;
- the remaining 324 have a one-theft zigzag
  `C^- < X > Y < Z^+`, where `Y < X` is a same-core Boolean T1 edge.
  The transverse motifs are T2--T1 in 307 cases and T2--T2 in 17.

For 314 theft packets the twice-deviation sequence is `[-1,0,0,1]`; for 10
it is `[-1,-1,-1,1]`. There are zero failures. This is evidence for a local
depth-two packet lemma only; distinct sources may demand the same vertices.

## Collision cost

For reproducibility, fix inside every P1 fiber the insertion-ordered NetworkX
maximum matching between ranks 2 and 3. Give these baseline edges cost 0 and
every other rank-2--3 cover cost 1. Minimize total cost over perfect matchings.
The comparison lower bound is the sum of the individually shortest residual
augmenting-path forward-edge depths.

- The frozen Boolean baseline cannot be completed without recutting in
  181/183 cases.
- Minimum total cost strictly exceeds the sum of individual minima in
  121/183 cases, with aggregate excess 454.

The earlier v1 draft also reported the depth distribution of one arbitrary
minimum-cost matching. That statistic is withdrawn: the hash-verified raw v1
and v2 runs selected different tied optima while agreeing on every retained
minimum cost, excess, local motif distribution, and fixed local witness. This
correction was made offline from those raw outputs, without a fresh applet
rerun.

This is a sharp obstruction to greedily assembling individually shortest
packets, not an obstruction to the full linkage. The overlap is conceptually
the same kind of multi-demand phenomenon isolated in
`2026-07-12-0028-codex-linear-window-four-path.md`: a frozen mutation-window
lock first occurs at five demands and has the `K_4`-minus-an-edge shape (more
generally, a bicyclic incidence component). This census does **not** identify
that exact lock: mutation-window candidate cycles were not part of the stored
certificate data.

The smallest strict-cost witness is case 17537 (114 wides,
Whitney `[1,13,43,43,13,1]`): residual demand 5, individual lower bound 9,
minimum total cost 10.

## Run provenance

The paired JSON records the exact two fresh owner-applet scratch commands,
wall times, and SHA-256 hashes of their full 19MB/13MB raw outputs. The durable
verifier is a cleaned consolidation of that driver. It was syntax-checked but
not rerun after promotion because the local execution-approval quota was
exhausted; this limitation is recorded explicitly rather than silently
presenting the promoted path as the executed command.
