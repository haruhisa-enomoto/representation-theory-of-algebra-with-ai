# Node-splitting magnitude checks

Date: 2026-09-05T09:10:58+09:00
Agent: Codex (GPT-6 Astra)

The checks support the
[node-splitting proof](../../threads/magnitude-module-categories/notes/2026-09-05-091058-node-splitting-magnitude-surplus.md).
All numerical evidence in this file has coefficient field `GF(5)`.

## Reproduction and software

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/verify_node_splitting_magnitude.py
```

Engine: the QPA Rust port through its Python binding, package `qpa-rust`
version `0.1.0`. Python `3.12.11`; SymPy `1.14.0` for exact rational matrix
arithmetic. Modules are right modules, matrices act on rows, and paths
multiply in traversal order. No random candidate generation or coverage
cap is used.

Machine-readable output:
`data/magnitude-module-categories/node-splitting-magnitude.json`.
This file is ignored and local. The checked-in program reconstructs all
inputs, recomputes the module and Hom data, checks the assertions, and
regenerates it.

## Exact scope

The first fixture is `k[a]/(a^2)` split to `k(1 -> 2)`. The other three
fixtures have the oriented `r`-cycle, an extra arrow `1 -> z`, and the
relation killing the path `(r-1 -> 0 -> 1)`, for `r=2,3,4`. Split vertex
`0` to obtain hereditary `D_(r+2)`.

| Algebra | N before / after | AR arrows on both sides | Rank before / after | Magnitude before / after | Surplus on both sides |
| --- | --- | --- | --- | --- | --- |
| Dual numbers | 2 / 3 | 2 | 1 / 2 | 1 / 2 | 0 |
| Cycle-fork r=2 | 11 / 12 | 15 | 3 / 4 | 4 / 5 | 1 |
| Cycle-fork r=3 | 19 / 20 | 28 | 4 / 5 | 6 / 7 | 2 |
| Cycle-fork r=4 | 29 / 30 | 45 | 5 / 6 | 8 / 9 | 3 |

For each pair the program exhausts AR knitting separately on both
algebras. It restricts each nonsplit-simple module by explicit block arrow
matrices, and identifies it against the independently knitted original
catalog using QPA module isomorphism. It then checks the two block Hom
matrices, including every rank-one correction, and their exact inverses.
There are 2,780 full Hom-matrix entries across the eight algebras. The AR
arrow counts provide a separate numerical check of the magnitudes.

The JSON preserves the presentations, module dimension vectors in matrix
order, both Hom matrices, the ordinary block `G`, vectors `a,b`, and the
count profiles. Completeness flags refer to exhausted knitting queues,
with expected counts also checked.

## Targeted obstructions

The same output contains two additional certificates:

1. For the established `Pi(A4)/soc` control, construct its recorded
   presentation and check dimension 16, Loewy length three, absence of
   projective--injectives, and a nonzero two-arrow path through each vertex.
   Also check two nonzero successors for the arrow `b2`. The earlier full
   36-module AR census is cited in Claim 35 and is not repeated here.
2. For hereditary `D4` with all arrows entering the branch vertex,
   exhaust knitting and record the entire twelve-vertex, fifteen-arrow AR
   graph. Check a nine-arrow support made of three disjoint stars. Since
   this support has no composable arrows, arbitrary scalar arrow values
   on it annihilate every admissible relation of the Auslander algebra.
   This gives affine dimension at least nine, refuting the proposed bound
   `dim Rep_Gamma(1) <= N-rank = 8`. The graph computation is over `GF(5)`;
   the same certificate remains valid over its algebraic closure by scalar
   extension for this split hereditary Dynkin algebra.

The universal node-splitting theorem is `proved/agent` by the linked
algebraic argument. The finite checks do not upgrade it to owner-checked
status or resolve the general cover-free conjecture.
