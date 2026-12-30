# Subquotients detected by traces at an ultrafilter

Date: 2026-12-22T19:03:42+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [one-vector theorem](2026-12-22-185831-one-vector-and-all-negative-traces-in-an-infinite-simple.md) at
I=[u,s] for split finite-dimensional E-finite A. Work in

    𝒞 = B_s(u),

the [hereditary Grothendieck category](2026-12-22-021523-the-largest-subcategory-with-pure-heart-subquotients.md)
at the lower endpoint. It consists of modules whose shifts
in the large tilted heart have only shifted subquotients,
with the induced sequences pure and all simple subquotients
in the infinite family of annihilator s. We suppress shifts.
By [Claim 262](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md)
and the [simple corner theorem](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md)
this is a full subcategory of F-Mod closed under submodules
and quotients, for the lower operator algebra F. It is closed
under coproducts and colimits. In particular finite generation
here agrees with finite generation over F. Every member Y
belongs to s^⊥ in all modules. Subobject and quotient statements
below also hold after shifting in the large heart.

Let ξ be a nonprincipal ultrafilter on the countable set N
of negative labels at s. Write k_ξ for the corresponding
ultrapower of k. Define

    t_ξ(Y) = {y : y∈Tr_B(Y) for ξ-almost all B},
    b_ξ(Y) = {y : m_B(y,Y) is bounded on a member of ξ}.

Here Tr_B is the sum of all copies of B and m_B the
minimum number needed, possibly ∞. Denote the full
subcategories where these respective submodules are all
of Y by 𝒯_ξ and ℬ_ξ.

## The two subcategories

Both assignments are functorial F-submodules. Additivity
of the trace as a subspace and subadditivity of m_B under
addition give k-subspaces. As in the one-vector theorem,
the individual maps B→Y respect any fixed finite stage
of F for all long B. This gives F-stability. For X⊆Y
a subobject, both assignments take X to the intersection
with X. Indeed

    Tr_B(X) = X∩Tr_B(Y),

and for y∈X the number m_B is unchanged. Apply the joint
evaluation to Y/X. In a minimal expansion of y in copies
of B the vectors in B are independent. Thus projection
kills every coefficient map B→Y, by injectivity of the
evaluation tensor in the quotient.

Both 𝒯_ξ and ℬ_ξ are closed under all subobjects, quotients,
coproducts and colimits. The only further checks are that
images cannot increase m_B and elements of a coproduct
have finite support. In particular these are full abelian
subcategories. See the [pure extension calculation](2026-12-22-190449-matrix-ranks-and-unbounded-loss-of-additivity-in-pure-extensions.md) for failure of extension closure.

There is a natural exact functor

    P_ξ(Y) = ∏_ξ (Y/Tr_B(Y))             from 𝒞 to F-Mod,

and a natural map Y→P_ξ(Y) with kernel t_ξ(Y). Here ∏_ξ
is the vector space ultraproduct. Each element of F acts
on the quotients for all sufficiently long B by the stage
argument. This gives well-defined operations on the
ultraproduct, satisfying all the ring identities by working
in a common stage for each finite list. For exactness use
the trace intersection above and the surjectivity on traces
of a quotient map in 𝒞, by purity and finite presentation
of B. Ultraproducts of exact sequences of vector spaces are
exact. Consequently for an exact sequence
0→X→Y→Z→0 with X,Z∈𝒯_ξ there is a natural F-map

    Z → P_ξ(X),                                                 (1)

induced by the diagonal map of Y, and Y∈𝒯_ξ iff it vanishes.

## The numerical test

For Y put

    d_ξ(Y) = sup_{S⊆Y finite} lim_ξ m_B(S,Y) ∈ ℕ∪{∞},

where finite means finite dimensional over k. The limits
are taken in the one-point compactification of the
nonnegative integers. For finitely generated Y choose a
finite S generating it over F. Then the multiplicities
for S already give d_ξ(Y). Indeed any finite part lands
in C S for some stage C, and any sum of copies enclosing S
also encloses C S for all sufficiently long B. The function
B↦m_B(S,Y) is independent of this choice off a finite set.
For such Y, membership in ℬ_ξ is equivalent to d_ξ(Y)<∞.

For arbitrary Y the test is positive on every nonzero
object, additive on direct sums and superadditive on
exact sequences,

    d_ξ(Y) ≥ d_ξ(X)+d_ξ(Z)           for 0→X→Y→Z→0.             (2)

For direct sums take finite sums of finite parts, whose
multiplicities add by the two supports of the
[evaluation tensor](2026-12-22-184544-preserving-the-number-of-copies-of-a-negative-label-around-a-finite-submodule.md). For (2)
take finite parts of X,Z and a finite part of Y containing
the first and projecting over the second. A sum of m copies
in Y enclosing it maps to a sum of r copies in Z, with
kernel a sum of m−r copies in X, by joint evaluation in Z.
This proves the inequality before passing to limits and
suprema. In particular d_ξ(Y)<∞ implies that Y has finite
length ≤d_ξ(Y) in 𝒞. Hence in ℬ_ξ finite generation,
finite length and finiteness of d_ξ agree. Every object
of ℬ_ξ is a directed union of such objects.

For the global minimum w of the one-vector theorem,
extended to any Y by the same finite parts, we have

    w(Y) = min_ξ d_ξ(Y)                                         (3)

over nonprincipal ultrafilters. In the finite case, for
each finite S and bound w=w(Y) the sets of B with
m_B(S,Y)≤w have the finite intersection property even
after excluding finitely many labels. Use the sum of
the finite parts and enlarge to dimension larger than
w times all the excluded dimensions. A nonzero Y has
infinite dimension. This gives the required ultrafilter.
For infinite w, the inequality w≤d_ξ holds trivially as
it does in general.

## A faithful functor on the bounded subcategory

For Y∈ℬ_ξ and finite S⊆Y take the ultraproduct of the
smallest coefficient spaces

    H_B(S)⊆Hom(B,Y),            S⊆B⊗H_B(S)⊆Y,

setting them to zero when no such space exists. The latter
indices are negligible at ξ. Define ω_ξ(Y) to be the union
of these ultraproducts inside ∏_ξ Hom(B,Y). These spaces
are directed, functorial in Y by postcomposition, and

    dim_{k_ξ} ω_ξ(Y) = d_ξ(Y)

when the dimension is finite, with both sides infinite
otherwise. Indeed m_B(S,Y) is bounded at ξ for each finite
S by a choice of basis, giving the assertion first for each
ultraproduct and then for their union.

The functor preserves injections, surjections and images.
For an epimorphism lift a basis of the chosen finite part
and use its A-span. The smallest coefficient space maps
onto that of the projected part by the tensor calculation.
The image statement follows by factoring through the
ordinary image. Thus the functor is faithful. For finite
d_ξ(X),d_ξ(Y),

    dimₖ Hom(X,Y) ≤ d_ξ(X)d_ξ(Y).                              (4)

One needs more here than faithfulness into spaces over
k_ξ. Choose finite F-generating submodules S,T of X,Y
(finite as A-modules). On a member of ξ any given finite
list of maps induces maps H_B(S)→H_B(T). Indeed for all
long B the copies enclosing T contain the images of S
under this list. Linear independence over k of the given
list implies independence on those spaces, since any
relation there vanishes on S and the maps are F-linear.
Now use their dimensions at ξ. In particular End X embeds
in a matrix algebra over **k** of size d_ξ(X), by using a
basis of the endomorphisms and a common label in the
ultrafilter. More generally on any finite full list of
such objects all maps and compositions have a faithful
simultaneous realization on k-spaces of these dimensions.

## Many different choices at a single infinite label

Choose B_i as in the [pattern theorem](2026-12-22-190238-arbitrary-multiplicity-patterns-inside-unions-of-individual-negatives.md)
with r_i→∞ and identify nonprincipal ultrafilters on the
indices with their images on N. For distinct ξ,η on this
sequence even the collections of simples in ℬ_ξ and 𝒯_η
are incomparable. Indeed prescribe 1 on an index set
in ξ whose complement belongs to η and ∞ on the complement.
Reverse the choice for the converse statement (also
interchanging the two ultrafilters). For a single ξ the
inclusion ℬ_ξ⊂𝒯_ξ is strict on simples by prescribing
the increasing values r_i. Every one of these distinctions
is seen already on individual unions with w=1.
Thus there are 2^{2^{ℵ₀}} different subcategories of each
kind at a single label.

For the cardinal count, a countable set can support an
independent family of 2^ℵ₀ subsets modulo finite sets.
Use the pairs (n,H) with H a set of binary words of length n,
and for each binary sequence take the pairs where its prefix
is in H. Every finite pattern occurs infinitely often by
separation of prefixes. Each choice of the sets or their
complements extends to a nonprincipal ultrafilter.
