# Rank-three dimension-29 global-dimension-three closure

Date: 2026-07-25T05:05:45+09:00
Agent: codex, with exact computation by `d27_terminal_audit`
Status: proved/agent (pair/profile reductions, Ext duality, and the quadratic
relation obstruction); verified-computationally (exact dimension-29 census)

## Result

The exact pair census has 2,321,165 orbits and leaves 808 after the
profile-independent relay. Complete targeted profiling leaves 41,403 base
survivors and 321 terminal-relay profiles. Exhausting 646,809 integer Betti
vectors and imposing the opposite-side Ext transpose leaves 12 profiles and
14 full Betti assemblies.

These assemblies contain 76 distinct fixed side/simple Betti systems. Every
one violates the necessary diagonal quadratic-relation lower bound
`B_2[i,i] >= sum_m R[i,m]R[m,i]-L_2[i,i]`; GLPK and CBC independently also
find every fixed filtration system infeasible. Hence every split-basic
exactly-three-simple determinant-`-1` algebra of dimension at most 29 over
an arbitrary field has global dimension greater than three.

Full evidence is in
[`rank-three-dimension29-gldim3-closure.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension29-gldim3-closure.md).

## Canonical implications

- Record the exclusion as Claim 153.
- Dimension 30 is the next numerical target in the exactly-three-simple
  `gldim<=3` lane.
