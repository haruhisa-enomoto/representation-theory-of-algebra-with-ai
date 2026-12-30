# Rank-three dimension-31 global-dimension-three closure

Date: 2026-07-25T07:52:19+09:00
Agent: codex, with exact computation by `d20_p4_p6_equality` and
independent audit by `d31_rankone_s1_r2`
Status: proved/agent (pair/profile reductions, Ext duality, and the
quadratic-relation obstruction); verified-computationally (exact
dimension-31 census)

## Result

The pair relay reduces 4,852,552 exact dimension-31 pair orbits to 1,391.
Complete profiling gives 6,630,057 profile orbits, of which 254,158 pass
the base screen and 9,737 pass the terminal relay. Exhausting 11,548,073
integer Betti vectors and imposing the opposite-side Ext transpose leaves
3,266 profiles and 9,750 complete Betti assemblies.

Every assembly violates the forced diagonal quadratic-relation lower bound
on four or six of its six side/simple rows. Consequently the
strongly-connected residual is empty. Claim 94 handles reducible quivers,
and Claim 157 handles smaller dimensions, so every arbitrary-field
split-basic exactly-three-simple determinant-`-1` algebra of dimension at
most 31 has global dimension greater than three.

Full evidence is in
[`rank-three-dimension31-gldim3-closure.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension31-gldim3-closure.md).

## Canonical implications

- Record the bounded exclusion as Claim 163.
- Dimension 32 is the next numerical target in this lane.
- Do not promote the result to an infinite-global-dimension statement.
