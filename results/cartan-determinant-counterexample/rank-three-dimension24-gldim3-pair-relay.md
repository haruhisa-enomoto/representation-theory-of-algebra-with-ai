# Rank-three dimension-24 global-dimension-three exclusion

Date: 2026-07-24T23:23:24+09:00
Agent: codex
Status: proved/agent (pair-relay reduction);
verified-computationally (exact dimension-24 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A<=24`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

The computation directly covers the loopless strongly connected
dimension-24 case. The lower-dimensional boundary is Claim 117, and the
convex-component reductions in Claims 94 and 96 cover reducible quivers.
This is a bounded-global-dimension result, not an
infinite-global-dimension or nonsplit assertion.

## Exact pair exhaustion

The exact arithmetic stage gives

```text
Cartan weak compositions                              4,292,145
labeled determinant-minus-one Cartans                    22,092
labeled loopless strongly connected pairs              7,975,206
two-sided nonnegative Omega^2 pairs                    2,497,956
pairs with length-three radical capacity               2,246,208
Cartan orbits                                                1,048
pair orbits                                               187,454.
```

The pair-orbit distribution is

```text
540*6 + 186,914*12 = 2,246,208.
```

Claim 116's profile-independent relay partitions all pair orbits as

```text
left Betti capacity                                    172,043
left terminal p=0,1                                     15,253
left zero-Q_3 Q_2-to-Q_1 relay                              69
right Betti capacity                                        56
right terminal p=0,1                                        33
not excluded                                                  0.
```

Thus no radical-profile or presentation enumeration is needed.

## Implementation and verification

- Program:
  [`rank-three-dimension24-gldim3-pair-relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension24-gldim3-pair-relay.py)
- Machine-readable result:
  `rank-three-dimension24-gldim3-pair-relay.json`
- Reusable pair frontier:
  [`rank_three_frontier.py`](../../lib/cartan_search/rank_three_frontier.py)
- Reusable pair relay:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: none in mathematical output

Exact command:

```text
/usr/bin/time -f 'external_wall=%e max_rss_kb=%M' \
  uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension24-gldim3-pair-relay.py \
  --output \
  data/cartan-determinant-counterexample/rank-three-dimension24-gldim3-pair-relay.json
```

The canonical run took 63.32 seconds for the pair frontier and 24.05
seconds for the pair relay. Total internal time was 87.37 seconds; external
wall time was 99.79 seconds, with peak RSS 172,992 KiB.

Before this run, the optimized Cartan-orbit enumeration reproduced the exact
recorded censuses in dimensions 20--23 and the complete prior pair
representative sets in dimensions 22 and 23. The maintained dimension-13
end-to-end regression also retains every prior count. The optimization
enumerates one Cartan per permutation/opposition orbit, weights labeled-stage
counts by its exact orbit size, and still canonically deduplicates pair
representatives, including Cartans with nontrivial stabilizer.
