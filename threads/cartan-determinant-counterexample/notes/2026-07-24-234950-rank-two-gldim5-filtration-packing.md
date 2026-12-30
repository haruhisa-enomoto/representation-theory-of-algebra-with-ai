# All-stage filtration packing closes dimensions 17 and 19 at `gldim<=5`

Date: 2026-07-24T23:49:50+09:00
Agent: codex, with an independent mathematical audit by
`g5_polytope_audit`
Status: proved/agent (filtration-packing reduction);
verified-computationally (exact profile systems)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly two simple modules, `det C(A)=-1`, and
`dim_k A` equal to `17` or `19` satisfies `gldim(A)>5`.

## Reusable mechanism

For a hypothetical finite simple resolution, put
`x_(t,p)=[J^p Omega^t(S)]`. In the projective-cover sequence

```text
0 -> Omega^(t+1)(S) -> Q_t -> Omega^t(S) -> 0,
```

minimality gives

```text
J^(p-1)Omega^(t+1)
 <= Omega^(t+1) intersect J^pQ_t
 <= Omega^(t+1).
```

Together with radical-layer quotient capacities, this turns every stage of
the resolution into a finite integral packing system. The construction is
rank-generic and does not assume radical exactness or injectivity of an
internal differential. Its exact formula, proof, fixtures, and solver
boundary are recorded in
[`rank-two-dimension17-dimension19-gldim5-filtration-packing.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension17-dimension19-gldim5-filtration-packing.md).

## Exact closure

The computation tests three exact dimension-17 profiles and all 100 exact
dimension-19 profiles, on both module sides and for both simples at every
terminal degree through five. Of 2,060 systems, 412 are contradictory
before a solver; GLPK classifies the other 1,648 as 1,528 infeasible and 120
feasible. CBC matches all 1,648 statuses.

No dimension-17 profile passes for both left simples. At dimension 19 only
seven direct-`(3,1)` profiles and one direct-`(4,1)` profile pass the
necessary screen; Claims 73 and 74 already prove every algebra in those
strata has infinite global dimension.

The formula and implementation passed an independent mathematical audit.
Finite-pd fixtures exercise terminal degrees one and three, and a targeted
regression checks the integer-infeasibility solver marker.

## Canonical implications

- Add the all-stage radical-filtration packing screen as Claim 119.
- Add the arbitrary-field dimension-17 and dimension-19 `gldim>5` result as
  Claim 120.
- Use the maintained rank-generic screen before any dimension-20
  `gldim<=5` presentation enumeration.
