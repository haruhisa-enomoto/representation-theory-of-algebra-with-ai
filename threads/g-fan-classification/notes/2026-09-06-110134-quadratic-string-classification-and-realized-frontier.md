# Quadratic string classification and the realized rank-four list

Date: 2026-09-06T11:01:34.624070+09:00
Agent: Codex
Status: proved/agent, using the specified verified computations

Over every field, the representation-finite quadratic string algebras of
rank four have exactly 333 convex g-fan classes: 268 connected and 65
decomposable. Explicit further string presentations raise the realized
connected count to 281. With the 88 decomposable classes, there are at
least 369 and at most 395 convex rank-four g-fan classes in the campaign
scope. Exactly 26 connected candidates remain unresolved in this record.

## Exhausting the representation-finite quadratic family

A representation-finite string quiver has no parallel arrows, including
two loops at a vertex: alternating two parallel arrows with inverses
gives arbitrarily long reduced strings. Its vertices have at most two
incoming and two outgoing arrows. For every arrow, at most one successor
and at most one predecessor may have nonzero product. These conditions
are precisely the local restrictions enumerated for the quadratic
monomial family; unlike gentle algebras, two zero successors or
predecessors are permitted.

Modulo vertex permutations and reversal, the enumeration has 248 quivers
and 22,959 local quadratic presentations. The signed-arrow automaton
recognizes exactly the reduced strings. It is acyclic precisely when
there are finitely many strings; in that case the direct-arrow part is
also acyclic, so the ideal is admissible. Its path count, divided by two
for inversion and augmented by the four trivial strings, counts every
indecomposable module. The string classification excludes bands in this
acyclic case. Conversely every representation-finite member of this
family has an acyclic automaton and is included. There are exactly 2,971
such presentation orbits.

Every presentation is computed over GF(5) in QPA with an uncapped AR
closure, checked against that independent string count. There are 1,403
convex and 1,568 nonconvex presentations. Full fan deduplication gives
333 classes, of which 268 are connected. The four strata partition the
entire presentation set; they are not length or AR-search caps. Verification
certifies complete convex fans or explicit nonconvexity as detailed in the
[family manifest](../../../results/g-fan-classification/rank-four-finite-quadratic-string.md).
The [field-transfer proof](2026-09-06-095734-field-independence-of-all-string-g-fans.md)
extends the entire integral g-fan, and hence each convexity decision, to
every field. This proves the family classification at the stated scope.

## Further explicit realizations

The [additional-presentation manifest](../../../results/g-fan-classification/rank-four-additional-string-realizations.md)
contains forty quadratic string algebras that are representation-infinite,
as checked by their signed-arrow automata, and the cyclic Nakayama algebra
with four vertices and all paths of length four zero. Each is supplied
with QPA-verified string-module witnesses for every ray of its candidate
fan. Compatibility and exact orthant volumes certify the entire fan.
Thirteen of these 41 distinct connected fans are absent from the complete
representation-finite quadratic family. Thus 281 connected candidates
are now realized over every field, and all 88 products remain realized.

The exact unresolved atlas indices are
`100, 158, 175, 263, 266, 268, 271, 274, 275, 337, 390, 455, 654, 928,
973, 1296, 1315, 1370, 5720, 9695, 9715, 10096, 11857, 11858, 12307, 12330`.
They are coordinates in the necessary corner atlas, not a claim that any
of them is nonrealizable. The full matching output, with coordinate
symmetries and realizing presentations, is
`data/g-fan-classification/rank-four-realization-matches.json`.

## Exact string search and prefix pruning

The finite realization bound is proved in the
[fixed-presentation note](2026-09-06-102327-finite-string-realization-certificates.md).
The maintained finder `lib/string_fan_realization_qpa.py` enumerates all
strings within that bound, computes their tops, first syzygies, g-vectors,
and τ-rigidity in QPA, and keeps every eligible module option for each ray.
A finite compatibility search assigns modules to rays. A positive output
is checked by the complete-fan verifier. A negative output exhausts all
assignments for the fixed presentation and supplied targets only.

The optional prefix pruning is complete for these targets. In a standard
string representation, the top has a basis given by word positions not
hit by an arrow matrix. Appending a letter at the right endpoint can
change membership of old positions in that top only at the current
endpoint. Later appended letters affect new positions. Thus, if t is the
QPA-computed top dimension vector of a prefix ending at vertex j, every
extension has top dimension vector at least `max(t−e_j,0)` componentwise.
A τ-rigid target module with g-vector v has top `v⁺` by disjointness of
its minimal projective presentation terms. If the lower bound is not at
most any target `v⁺`, no extension can be a target witness, and the branch
can be discarded. The algorithm still tests the prefix itself.

Tests compare pruned and unpruned searches on a representation-infinite
rank-two string example, both for its actual eight-cone fan and for an
incorrect complete six-cone fan. The latter is rejected after exhaustion.
Other tests cover the finite A₂ case, standard word matrices, actual-cone
coverage, and admissibility versus representation finiteness. All module
operations remain in QPA; only words and input matrices are generated in
Python.

## Canonical implications

The full classification is reduced to realizing or excluding the 26
remaining connected candidates. The completed representation-finite
quadratic classification and the explicit infinite-type realizations
supply a lower bound of 369 classes over every field. Higher monomial
relations and further algebraic obstructions remain in scope.
