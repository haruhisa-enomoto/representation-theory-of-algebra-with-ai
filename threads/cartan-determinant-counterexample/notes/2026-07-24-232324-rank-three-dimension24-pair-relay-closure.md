# Rank-three dimension 24 closes at the pair level

Date: 2026-07-24T23:23:24+09:00
Agent: codex
Status: proved/agent (pair-relay reduction);
verified-computationally (exact dimension-24 census)

## Result

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A<=24`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

## Exact closure

The dimension-24 pair frontier contains 187,454 orbits representing
2,246,208 labeled loopless strongly connected pairs after the
two-sided second-syzygy and length-three-capacity screens. Claim 116's
powers-zero-and-one relay excludes every orbit:

```text
left Betti capacity                         172,043
left terminal p=0,1                          15,253
left zero-Q_3 relay                              69
right Betti capacity                              56
right terminal p=0,1                              33
survivors                                           0.
```

The exact census, command, implementation, and validation record are in
[`rank-three-dimension24-gldim3-pair-relay.md`](../../../results/cartan-determinant-counterexample/rank-three-dimension24-gldim3-pair-relay.md).

The reusable pair generator was optimized before the run by enumerating only
canonical Cartan matrices under vertex permutations and opposition and
weighting labeled counts by exact Cartan-orbit size. Exact dimensions 20--23
regressions, complete representative-set comparisons in dimensions 22--23,
and the maintained dimension-13 test preserve the previous output.

## Canonical implications

- Add the complete dimension-24 closure as Claim 118.
- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 24.
- Dimension 25 is the next rank-three `gldim<=3` numerical stratum.
