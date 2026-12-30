# Rank-three dimension-30 global-dimension-three closure

Date: 2026-07-25T05:48:21+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality`
Status: proved/agent (pair/profile reductions, Ext duality, and the quadratic
relation obstruction); verified-computationally (exact dimension-30 census)

## Result

The exact pair census has 2,101,433 orbits and leaves 989 after the
profile-independent relay. Complete profiling gives 1,827,227 profile
orbits, of which 110,603 pass the base screen and 2,468 pass the terminal
relay. Exhausting 3,234,074 integer Betti vectors and imposing the
opposite-side Ext transpose leaves 132 profiles and 374 complete Betti
assemblies.

These assemblies contain 1,276 distinct fixed side/simple systems. Every
assembly violates the necessary diagonal quadratic-relation lower bound
`B_2[i,i] >= sum_m R[i,m]R[m,i]-L_2[i,i]`; GLPK and CBC also find every
fixed filtration system infeasible. Hence every split-basic
exactly-three-simple determinant-`-1` algebra of dimension at most 30 over
an arbitrary field has global dimension greater than three.

Full evidence is in
[`rank-three-dimension30-gldim3-closure.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension30-gldim3-closure.md).

## Canonical implications

- Record the exclusion as Claim 157.
- Dimension 31 is the next numerical target in the exactly-three-simple
  `gldim<=3` lane.
