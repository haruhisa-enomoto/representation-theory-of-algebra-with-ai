# Rank-three dimension-25 global-dimension-three exclusion

Date: 2026-07-24T23:57:09+09:00
Agent: codex, with exact execution by `rank3_d25_pair_relay`
Status: proved/agent (pair and profile relay reductions);
verified-computationally (exact dimension-25 census)

## Result and scope

Every finite-dimensional split basic algebra `A` over an arbitrary field
with exactly three simple modules, `dim_k A<=25`, and `det C(A)=-1`
satisfies `gldim(A)>3`.

The computation directly covers the loopless strongly connected
dimension-25 case. Claim 118 covers lower dimensions, and the
convex-component reductions in Claims 94 and 96 cover reducible quivers.
This is a bounded-global-dimension result, not an
infinite-global-dimension or nonsplit assertion.

## Exact pair stage

The exact arithmetic stage gives

```text
Cartan weak compositions                              5,852,925
labeled determinant-minus-one Cartans                    39,126
labeled loopless strongly connected pairs             17,704,860
two-sided nonnegative Omega^2 pairs                    5,749,146
pairs with length-three radical capacity               5,213,208
Cartan orbits                                                2,070
pair orbits                                               434,916.
```

The pair-orbit distribution is

```text
964*6 + 433,952*12 = 5,213,208.
```

Claim 116's profile-independent relay partitions the pair orbits as

```text
left Betti capacity                                    398,682
left terminal p=0,1                                     34,739
left zero-Q_3 Q_2-to-Q_1 relay                           1,025
right Betti capacity                                       173
right terminal p=0,1                                       145
right zero-Q_3 Q_2-to-Q_1 relay                            116
not excluded                                                 36.
```

## Complete profile stage

Complete profile enumeration on the 36 surviving pairs gives 1,060 profile
orbits, all of size 12. The old profile screen partitions them as

```text
left Betti capacity                         389
left maximal Loewy length                   211
right maximal Loewy length                    1
not excluded                                459.
```

Those 459 profiles lie on 31 pair orbits. The all-depth terminal relay
excludes every one:

```text
left terminal all-depth failure             370
left zero-Q_3 Q_2-to-Q_1 failure             83
right zero-Q_3 Q_2-to-Q_1 failure             6
survivors                                     0.
```

No presentation enumeration is needed.

## Implementation and verification

- Reproducer:
  [`rank-three-dimension25-gldim3-pair-relay.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension25-gldim3-pair-relay.py)
- Compact machine-readable result:
  `rank-three-dimension25-gldim3-pair-relay.json`
- Reusable pair/profile frontier:
  [`rank_three_frontier.py`](../../lib/cartan_search/rank_three_frontier.py)
- Reusable relays:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: none in mathematical output

The exact discovery run used the same maintained frontier and relay APIs:

```text
/usr/bin/time -v uv run python \
  .research-scratch/cartan-determinant-counterexample/rank3-d25-pair-relay/pilot.py \
  --output \
  .research-scratch/cartan-determinant-counterexample/rank3-d25-pair-relay/pilot.json
```

The tracked reproducer promotes that mathematical body, fixes every exact
census and partition as an assertion, and writes the compact durable output.
It can be rerun with

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension25-gldim3-pair-relay.py \
  --output \
  data/cartan-determinant-counterexample/rank-three-dimension25-gldim3-pair-relay.json
```

The exact run took 125.93 seconds for the pair frontier, 53.22 seconds for
the pair relay, 1.90 seconds for complete targeted profiles, and 0.17
seconds for the final relay. Total internal time was 181.36 seconds;
external wall time was 194.66 seconds, with peak RSS 325,248 KiB.

Before the run, the optimized dimension-24 census and relay partition were
reproduced exactly from the tracked artifact. The dimension-25 run checked
both orbit-size checksums, every status partition, the complete stored
survivor counts, and the empty final survivor set.
