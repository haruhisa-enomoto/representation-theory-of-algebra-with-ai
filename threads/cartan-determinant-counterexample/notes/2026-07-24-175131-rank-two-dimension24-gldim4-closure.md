# Rank-two dimension-24 global-dimension-four closure

Date: 2026-07-24T17:51:31+09:00
Agent: codex, with independent audits by `rank2_g4_theory` and
`rank2_g4_independent_audit`
Status: proved/agent (structural reduction);
verified-computationally (exact profile census)

## Result

Every finite-dimensional split-basic two-simple algebra over an arbitrary
field with dimension `24` and Cartan determinant `-1` has

```text
gldim(A)>4.
```

Claim 94 reduces a hypothetical `gldim<=4` example to global dimension four.
The dimension-free terminal-Loewy and quadratic-shift mechanism from Claim
95 then leaves three possible exclusion statuses. Exact dimension-24
arithmetic gives `13` normalized Cartan-arrow states and `840` necessary
profiles:

```text
equal left/right Loewy lengths       283
same left- and right-long vertex     298
both quadratic bounds fail          259
survivors                              0.
```

The census is field-independent and permits filtered higher relation tails.
The `840` objects are profiles over normalized states, not full profile
orbits: residual opposition accounts for `118` duplicates. The computation
also verifies all `2,474` labeled profiles and all `722` full profile orbits.

The proof, exact 13-row table, conventions, command, machine-readable output,
and independent-audit scope are in
[`rank-two-dimension24-gldim4-profile-filter.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension24-gldim4-profile-filter.md).

## Canonical implications

- The rank-two split-basic arbitrary-field `gldim>4` boundary now holds
  through dimension `24`.
- A rank-two determinant-minus-one counterexample of global dimension at
  most four must have dimension at least `25`.
