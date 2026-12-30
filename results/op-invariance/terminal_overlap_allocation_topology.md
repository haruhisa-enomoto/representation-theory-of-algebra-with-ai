# Terminal overlap allocation and anchor topology

Date: 2026-07-15T14:29:09+09:00

Command: `uv run python experiments/op-invariance/terminal_overlap_allocation_topology.py`

Scope: existing exact terminal controls only; no new algebra census.

## Fixed-face outcome

A cubical cell `[S;D]` lies in the upper wall face `P=1` exactly when `P` is fixed in `S`. If `P` is a direction in `D`, only its upper codimension-one face is wall-owned. The two routes to a codimension-two all-upper face carry opposite cubical incidence signs; after branch replacement their equal-augmentation order maps are homotopic by the existing cubical contraction.

## First certified multi-wall vertex

The first such vertex in the Nakayama-certified branching controls is loop mask `927`, meeting `nu(P0)=3` and `nu(P1)=4`. Vertexwise owner choices have augmentations `3` and `0`, so they are not homotopic as augmented maps. The full eight-term source current is instead the single cube `[911;4,5,6]`: only `P0` is fixed, while `P1,P2` are directions. Thus its normalized primary owner is unique.

For `P0`, two radical branches collide with directions and become normalized degeneracies; the third produces exactly `[1008;1,2,10]` with coefficient one. The source and target cubes both have `(beta_0,beta_1)=(1,0)`, and the loop has no reserved anchors.

## Anchor comparison and next-cell screen

After reserving lollipop anchors `122/123`, the minimal actual complement is two disjoint filled squares. Its Betti pair is `(2,0)`, and the terminal current has augmentation zero on both components, so both relative `H_0` and `H_1` gates pass.

Across both shores of all seven exact terminal-SCC controls, no maximal alternating terminal cell is fixed in two projective wall coordinates. Apparent multi-wall vertices already occur in inward `A3` (mask `27`), but it lies in the square `[19;3,5]`, with wall `4` fixed and walls `3,5` varying. Hence the current exact screen contains no genuine multi-fixed cell on which primary owner allocation remains unresolved.

## Exact limitation

This proves the normalized-cell ownership and face-incidence rule, and it resolves the apparent loop overlap. It does not prove that every actual terminal current admits such a one-fixed-wall cubulation. A maximal terminal cell with two wall coordinates fixed in its base remains the first genuine allocation test; none occurs in the existing seven-control screen.

## Source integrity

- `data/op-invariance/terminal_actual_boundary_residue_obstruction.json`: `ae0c9c6c0ecf9ebfccc5517933ff8003c615e02300dd7e21df35f0a4f738265b`
- `data/op-invariance/terminal_wall_charge_scc_probe.json`: `015dbc4839d741c0bf1d8234903f34766cb8b05afcd13ab163ebf6f3fe533066`
- `data/op-invariance/terminal_nakayama_boundary_relay.json`: `c539e705799c384ffc93435d9bae33647a090e45fba615cde08ef322dbd1f37b`
- `data/op-invariance/terminal_branching_boundary_morse.json`: `7900205f4de24a146ee343f48aa2d08536db353b1b4f64c1ca4ae2ed7b5f4ec0`
