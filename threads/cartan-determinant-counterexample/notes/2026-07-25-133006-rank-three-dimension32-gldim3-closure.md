# Rank-three dimension-32 global-dimension-three closure

Date: 2026-07-25T13:30:06+09:00
Agent: codex
Status: proved/agent (pair/profile reductions, Ext duality, and the
quadratic-relation obstruction); verified-computationally (exact
dimension-32 census)

## Result

The exact arbitrary-field strongly connected dimension-32 census has
5,014,510 pair orbits. The pair relay leaves 2,580, complete profiling gives
13,776,256 profile orbits, the base screen leaves 338,046, and the terminal
relay leaves 8,791.

Exhausting 25,974,393 integer second-Betti vectors on both module sides gives
109,357 feasible simple-side candidates. The Ext-transpose condition leaves
56 profiles and 121 complete Betti assemblies. Every assembly violates the
forced diagonal quadratic-relation lower bound on all six of its
side/simple rows. There are 453 distinct fixed Betti rows and 726 assembly
row occurrences; no profile remains.

Claim 94 handles reducible quivers and Claim 163 handles smaller dimensions.
Therefore every split basic arbitrary-field algebra with exactly three
simple modules, dimension at most 32, and Cartan determinant `-1` has global
dimension greater than three.

The compact canonical package preserves the pair and merged profile
censuses, all 56 compatible profile keys, all 121 assemblies, their
quadratic failures, a complete terminal recomputation driver, and a
cross-artifact verifier. The deterministic profile shards and the earlier
118 MiB full terminal audit were omitted.

Full evidence is in
[`rank-three-dimension32-gldim3-closure.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension32-gldim3-closure.md).

## Canonical implications

- Record the bounded exclusion as Claim 177.
- Advance the arbitrary-field rank-three `gldim<=3` frontier to dimension
  32.
- Dimension 33 is the next numerical target in this lane.
- Do not promote the result to an infinite-global-dimension statement.
