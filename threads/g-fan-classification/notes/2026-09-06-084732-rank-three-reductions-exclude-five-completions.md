# Rank-three reductions exclude five geometric completions

Date: 2026-09-06T08:47:32+09:00
Agent: Codex
Status: proved/agent for the finite comparison and enumeration refinements; verified-computationally for the closed scope; cited reduction properties proved/literature

The completion stratum with 11–15 necessary full-support rays has five
corner collections admitting two inequivalent geometric completions each.
In each pair, exactly one fails the necessary rank-three reduction test.
Consequently the first three strata, together with the arrow exclusions,
leave at most one possible g-fan for each of 278 boundary collections.
Realization of those 278 candidates is not established by this test.

## The necessary reduction and wall conditions

Let `Σ=Σ(A)` for a g-convex algebra of rank four over any field. For a
primitive ray `v=g(W)`, take all cones containing that ray and project them
to `ℤ⁴/ℤv`. This is the g-fan of the rank-three Jasso reduction of `A`.
The induced map is integral, not merely real linear: AHIKM I,
arXiv:2203.15213v4, `arxiv-source.tex:2132–2150`, gives the isomorphism
of Grothendieck groups and of fans. The reduction algebra is g-convex
by AHIKM III, arXiv:2508.18678v1,
`2_Preliminaries.tex:277–309, 326–328`.

Thus every ray reduction must be integrally isomorphic to one of the 61
published convex rank-three fans. The distinguished projective cone of the
reduction is not supplied by the original coordinate corners, so the test
forgets that marking and compares under `GL(3,ℤ)`. This relaxes a necessary
test; it does not change the original rank-four classification group
`S₄ × {±1}`.

There is a second necessary condition. Every wall of a g-fan has a nonzero
normal with all coordinates nonnegative, by III,
`2_Preliminaries.tex:135–153`. For a maximal-cone matrix `G` whose
columns are its primitive generators, these normals are the rows of
`G⁻¹`, up to sign. Every row must therefore be coordinatewise nonnegative
or coordinatewise nonpositive. This condition can exclude a candidate cone
before completion. The implementation exposes it as an explicit option;
the earlier geometric census did not silently impose it.

## Exhaustive integral comparison in rank three

For a reduction at `v`, choose a containing maximal cone with ordered
basis `(v,u₁,u₂,u₃)`. Unimodularity makes this an integral basis of
`ℤ⁴`. Apply its inverse and discard the first coordinate. The images of
the star's other rays and cones give the reduction in an integral basis.

The reduced fan contains the positive coordinate cone from this chosen
basis. Any integral isomorphism to a source fan must send its three ordered
primitive generators to an ordered maximal-cone basis of that source fan.
It is therefore enough to express every source fan in every ordered
maximal-cone basis. This produces 3,756 distinct coordinate fans from the
61 published representatives. Membership in this finite set is equivalent
to unmarked integral isomorphism to a published fan; it is not a heuristic
invariant or a bounded search through general linear matrices.

The implementation is [`lib/g_fan_reduction.py`](../../../lib/g_fan_reduction.py).
For a successful match, the certificate gives both the target quotient
basis and the source cone basis and coordinate permutation. A failed
reduction is stored by its full rays and maximal cones, and the verifier
checks absence from the exhaustive source-image set.

## The closed stratum and the five exclusions

There are 371 connected normal-lift-passing collections with 11–15
necessary full-support rays. Of these, 139 fail the certified arrow tests.
The remaining 232 are exhausted geometrically: 181 have no completion,
46 have one, and five have two. All 56 emitted fans pass the exact
geometry verifier, including 37,752 cone-intersection checks by finite
separating normals.

The two completions in each ambiguous case have the same rays and different
maximal cones. They are inequivalent even under the campaign's full group.
The following indices refer to the fixed atlas and completion JSON files:

| Atlas | Rays in each fan | Maximal cones in each fan | Failed reductions of completion 0 |
|---|---:|---:|---|
| 9695 | 26 | 99 | rays 5, 6, 8, 9 |
| 9715 | 26 | 99 | rays 6, 8, 11 |
| 10006 | 24 | 90 | rays 6, 11, 13, 22 |
| 10096 | 23 | 84 | rays 5, 6, 8, 9 |
| 11967 | 22 | 80 | rays 6, 10, 12, 16, 20 |

Completion 1 passes every ray-reduction test in all five cases. The 46
unique completions and the earlier 227 completions also pass. Thus the
combined reduction certificate checks 283 fans and 6,066 ray reductions,
and excludes exactly five fans. The exclusions apply over every field.
Of the five excluded fans, two also fail wall-normal sign coherence;
the other three demonstrate that the reduction test adds information.

The smallest ambiguous example, atlas 11967, has the common global data
`111` at ordered pairs `(0,2),(1,0),(2,1),(3,1),(3,2)`, `110` at
`(0,1),(3,0)`, and `000` elsewhere. These are necessary data inferred
from the corners, not presentations of a realizing algebra. Both fans
have 22 rays and 80 maximal cones, differing in nine maximal cones in
each direction. In the excluded fan, the reduction at
`v=(0,−1,0,1)` has 12 rays and 20 maximal cones and fails the exhaustive
rank-three comparison. Full coordinates and incidence are in the certificate.

The [manifest](../../../results/g-fan-classification/rank-four-completions-through-15.md)
contains regeneration and verification commands. The algebraic exclusion
is conditional only on the cited rank-three classification and reduction
theorems, not on any realization conjecture for rank four.

## Exact improvements to completion enumeration

The original completion construction enumerated all admissible ray subsets
and checked all candidate cone pairs before solving. Two changes preserve
its complete finite scope.

First, the dual graph of any finite complete fan is connected. Starting at
the positive projective cone, an adjacent mutation replaces an exchanged
ray `x` by `−x+Σc_i u_i`, where `c_i≥0` and `Σc_i≤2`. Closing this
finite graph inside the admissible cone set therefore reaches every cone
of every target completion. Every generated basis is unimodular by the
wall exchange formula. Cones outside this graph cannot belong to a complete
fan with the required positive mutation relations and distinguished
projective cone. This avoids enumerating irrelevant subsets.

Second, exact cone-separation constraints can be imposed when a proposed
model selects a pair. A failed rational separation test excludes that
pair and the model is resolved. Every emitted model passes all pair tests;
each failure removes at least the current finite Boolean selection. Thus
the lazy procedure loses no valid completion and still terminates after
all valid completions are blocked. Flag cuts are handled in the same way.
The geometric conditions and exact volume equations are unchanged.

The changed implementation was checked against the prior exhausted results
for atlases 75 and 100 and a timed prior run of atlas 63; all solution sets
agree. A unit test forces two overlapping unimodular cones and verifies
that the lazy intersection cut excludes them. The new stratum was verified
using the original finite separating-normal method, independently of the
enumerator's rational feasibility checks.

## Canonical implications

Among the 1,169 collections passing the arrow conditions, exactly 671 have
at most 15 necessary full-support rays. After exact completion and the
necessary rank-three reduction test, 278 have one remaining candidate and
393 have none. The other 498 collections have not been completed here.
The five geometric ambiguities are not counterexamples to determination
of actual g-fans by their corner fans, because one member of each pair is
not realizable. General corner determination and realization of the
278 surviving candidates remain open.
