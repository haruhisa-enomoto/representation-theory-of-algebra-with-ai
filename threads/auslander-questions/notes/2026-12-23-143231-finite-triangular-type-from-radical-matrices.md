# Finite triangular type from radical matrices over one additive generator

Date: 2026-12-23T14:32:31+09:00
Agent: Codex
Status: proved/agent in full Artin scope

Let A be a nonzero representation-finite Artin algebra over a commutative
Artinian ring O. Let M be the direct sum of one of each indecomposable
finite left A-module, or any finite additive generator. Use
E = End_A M, n = length_O A, e = length_O E. The following answers
[AUS-015](../status/AUS-015.md) by a bounded criterion on the additive
category of the given A. It applies in particular to nonsplit algebras
and mixed characteristic.

Use the integers N and s of the [uniform Artin bound](../../brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md) and set

    h = N(3n),        m = (h+1) e s(e,h).

For an m by m matrix R over rad E form the solution algebra

    Z(R) = {(a,b) ∈ Mat_m(E)² : bR = Ra}.

**Criterion.** T₂(A) has finite representation type if and only if for
every such R each z in rad Z(R) satisfies z^h = 0. It is equivalent to
require (rad Z(R))^h = 0 for all R. The same test characterizes finite
type of the Auslander algebra E.

The sizes use A and its finite additive category alone. One can bound
even e solely in n for the basic generator by the uniform bound and
length Hom ≤ product of lengths. The integers are large. This test gives
a fixed matrix size and exponent without needing a covering or a
classification of indecomposable morphisms. It is not a short list of
forbidden quivers.

## Proof

The category of left T₂(A)-modules is the category of maps of finite
left A-modules. Under Hom_A(M,−), the latter becomes the category of
maps between finite projective right E-modules. Taking cokernels is
full and dense by projective lifting. Each such map is isomorphic to
a direct sum of a minimal presentation, an identity map and a map
from a projective to zero. Indeed first split off a projective cover
of the cokernel in the target, lifting its complementary summand into
the source, and next retain a projective cover of the kernel. Minimal
presentations are additive and unique up to isomorphism. Thus finite type
of the two categories agrees, as in Auslander's theorem preceding the
question. The finite collection of identity and zero-target types does
not affect this equivalence.

In finite type Z(R) is the endomorphism ring of R:M^m→M^m in the
morphism category. The base length of T₂(A) is 3n, so its categorical
radical power h vanishes. This gives the stronger necessary condition.

In infinite type use the right-module version of the bounded search
over E at **the specified h**, which is allowed to be any positive
integer. Obtain h radical maps with nonzero composite between modules
of lengths at most s(e,h). Let X be their direct sum. Its endomorphism
u consisting of the successive maps in the first off-diagonal is
radical with u^h ≠ 0. In a minimal projective presentation of X the
target and source are summands of E^m. Indeed the cover is a summand
of a free module of rank ≤ (h+1)s(e,h), and its kernel has length at
most m. The minimal presentation map has image in the radical of the
target. Extend it by zeros on projective complements in two copies of
E^m. This gives R ∈ Mat_m(rad E). Its cokernel is X plus a projective
summand. Extend u by zero.

The canonical map Z(R) → End_E(coker R) is surjective and carries the
radical onto the radical. Lift the extended u to the radical of Z(R).
The resulting single element has h-th power nonzero. This proves both
equivalences, without a bound on nilpotence of general linear combinations
in a nil algebra.

## Reading the condition and earlier results

It suffices to check multiplication in generated two-sided ideals to
test the radicals: use the same [finite linear certificates](../../brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-detecting-infinite-type-by-one-bounded-presentation.md)
for E and Z(R). In particular over finite rings the matrix test uses
finite lists. Over fields it gives explicit bounded matrix conditions.
The shorter search using almost split successors in the uniform proof
also applies over T₂(A).

Auslander's retyped [AUS-F093](../CORPUS.md#aus-f093), p. 70 (d),
asks for this characterization for arbitrary Artin algebras. The
[1976 Auslander–Reiten paper](https://doi.org/10.1112/jlms/s2-12.3.371)
gives earlier special cases. For algebraically closed fields the
[Leszczyński–Skowroński classification](2026-09-12-183312-triangular-finite-type-is-classified-over-algebraically-closed-fields.md)
already gives the sharper covering-theoretic answer. This proof adds
the full Artin scope. No new result is claimed for that earlier field
classification.

The 2026-12-23 forward search on the 1976 paper returned 32 Semantic
Scholar and 30 OpenAlex records. The title lookup for the lecture notes
matched the Auslander record on OpenAlex (11 citing records) but a
different work by Oppermann on Semantic Scholar. The latter is not a
completed forward check of the notes. No priority claim.
