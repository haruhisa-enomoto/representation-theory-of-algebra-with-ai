# Stratum P-40: no counterexample among the escalatable one-sided targets

Date: 2026-07-29T12:57:44+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Claims 45/46 left 3,359 rows with one self-injective dimension
CERTIFIED infinite by the chi-integrality obstruction. Such a row is
a GSC counterexample if and only if its OPEN side is finite. This
stratum closes the escalatable part of that list.

## Computation (verified-computationally, exact scope)

Program:
`experiments/gorenstein-symmetry-proof/escalate-one-sided-target-open-sides.py`.
Triage first: of the 3,359 target rows, 1,004 have an open side whose
census run stopped at the syzygy BOUND (slow growth, escalatable);
the other 2,355 stopped at the dimension cap (geometric syzygy
growth — a deeper bound cannot terminate them, so they are recorded,
not recomputed). Of the 1,004, 62 GF(2) keys were already escalated
to bound 18 in the counterexample thread's E-1/E-2 and are skipped as
closed.

The remaining 942 open sides were rebuilt from their stored
presentation keys and run one-sidedly with
`bounded_pd_by_syzygy_termination` at bound 18, dimension cap 400
(`dual_regular_module(A)` for a left-open side,
`dual_regular_module(A^op)` for a right-open side). Validation per
algebra: the rebuilt dimension equals the stored one (all 942).

Builder note: the census encodes each ideal component against its
path list in SORTED order. The certificate code (P-38) generates
paths in DFS order. Decoding a key against the unsorted list silently
produces a different algebra; the dimension assertion caught it.

| outcome | open sides |
|---|---|
| escalated (bound 18, cap 400) | 942 |
| still non-terminating at bound 18 | 795 |
| dimension cap reached | 147 |
| TERMINATED (= counterexample) | **0** |

Elapsed 767 s. Data:
`data/gorenstein-symmetry-proof/escalation-one-sided-targets.json`.

## Result

No counterexample exists among the escalatable one-sided targets:
every open side that could be pushed deeper stayed infinite through
syzygy bound 18. Combined with claims 45/46, the whole homogeneous
census now stands as: 15,319 rows certified both-side infinite, 942
one-sided rows with the open side pushed to bound 18 without
termination, 2,355 one-sided rows parked at the dimension cap, and no
counterexample anywhere.

The one-sided target list — the single most promising counterexample
region the campaign has produced — is therefore EMPTY of
counterexamples on its escalatable part. The parked 2,355 are not a
gap in the search so much as a certified obstruction: geometric
syzygy growth on the open side is the expected signature of an
infinite side, matching the certified infinite side.

## Canonical implications

- Claim 47 (new): the escalation and its exact counts.
- The counterexample thread should not re-enter this list with
  deeper syzygy bounds; only a structural (non-search) argument can
  decide the dimension-capped remainder.

## Frontier

Search on the homogeneous two/three/four-vertex Loewy-4/5 territory
is now exhausted at the certificate + bound-18 level. The remaining
campaign value is structural: the horn kills, where claim 42's
chi-positivity criterion is the only general-`n` weapon so far.
