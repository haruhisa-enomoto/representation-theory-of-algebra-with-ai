# Rank-three dimension-28 global-dimension-three closure

Date: 2026-07-25T04:07:47+09:00
Agent: codex, with the dimension-28 computation and audit by
`d27_terminal_audit`
Status: proved/agent (structural and quadratic-relation reductions);
verified-computationally (exact dimension-28 census)

## Result

The exact pair census has 1,126,440 orbits and leaves 339 after the
profile-independent relay. Complete targeted profiling leaves 23,689 base
survivors and 417 terminal-relay profiles. Exhausting 265,970 integer Betti
vectors and imposing the opposite-side Ext transpose leaves 39 profiles and
137 full Betti assemblies.

These assemblies contain 352 distinct fixed side/simple Betti systems.
Every one violates the necessary diagonal quadratic-relation lower bound
`B_2[i,i] >= sum_m R[i,m]R[m,i]-L_2[i,i]`; GLPK and CBC independently also
find every fixed filtration system infeasible. Hence every split-basic
exactly-three-simple determinant-`-1` algebra of dimension at most 28 over
an arbitrary field has global dimension greater than three.

Full evidence is in
[`rank-three-dimension28-gldim3-closure.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension28-gldim3-closure.md).

## Canonical implications

- Record the exclusion as Claim 145.
- Dimension 29 is the next numerical target in the exactly-three-simple
  `gldim<=3` lane.
