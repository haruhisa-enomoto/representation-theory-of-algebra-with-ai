# Categorical equidistribution by exact AR translation

Date: 2026-12-29T15:18:58+09:00
Agent: Codex /root
Status: proved/literature for the He–Pan theorem below. The application and proof reorganization are proved/agent, without independent audit or owner check.

## A shorter proof for the finite-type paper

In the categorical equidistribution draft,
can the translation in §2.2 identify the two quotient categories as
extriangulated categories? Yes. This gives a symmetric proof of Theorem 3.12
with the same bijection. The two operations are dual to one another.
Delete injectives on the deflation side and projectives on the inflation
side. Exact AR translation then identifies the categories in which the
two smaller problems live.

This is a proof option for the draft. The general results are
[relative-program:38](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
and [relative-program:97](../CLAIMS.md#97-ar-translation-is-exact-with-no-common-scalar-action-on-extensions).
Setting 2.1 assumes bilinear extensions, so the [argument for two scalar
actions](2026-12-16-173637-exact-ar-translation-with-two-scalar-actions.md)
is unnecessary here.

## The exact equivalence and its hypotheses

Let C be idempotent complete, Hom-finite and of finite type over a
commutative Artinian ring R, with R-bilinear extension bifunctor E.
Write P and I for its projectives and injectives. Form the following
relative structures **before** taking the ideal quotients.

- On C⁻ = C/[P] use E^P. Keep δ in E(Z,A) if a_*δ = 0 for every
  a from A to a projective.
- On C⁺ = C/[I] use E_I. Keep δ if b^*δ = 0 for every b from an
  injective to Z. This is Definition 3.7 of the draft.

In each case the objects killed become projective-injective. The
relative extension groups descend unchanged and their realizations
are the images of the relative conflations.

Ji-Wei He and Jixing Pan, [*Auslander–Reiten–Serre duality revisited*,
arXiv:2608.29584v1 (2026), Theorem 4.2 and Corollary 4.5](https://arxiv.org/html/2608.29584v1#S4),
give an extriangulated equivalence τ from C⁻ to C⁺ under AR–Serre
duality, weak idempotent completeness, Ext-finiteness and enough
projectives and injectives with both subcategories functorially finite.
In particular the natural isomorphism

    E^P(Z,A) ≅ E_I(τZ,τA)

respects realizations. Theorem 4.2 gives a fully faithful exact functor
under right duality alone. Here τ is already an equivalence, and the
dual statement supplies its exact inverse. See the versioned TeX,
lines 245–251, 269–294, 433–451 and 576–580.

To apply this to the very τ of §2.2, use Lemma 2.5 and choose a
conflation K → P₀ → Z with P₀ projective. Its two defects are

    C⁻(−,Z)    and    E(Z,−).

Indeed maps through projectives lift along P₀ → Z, and the second
identification follows from E(P₀,−) = 0. In particular E(Z,A) is
a quotient of C(K,A), hence has finite length. Applying §2.2's
defect duality followed by Artin duality D to the first defect gives

    C⁺(−,τZ) ≅ D E(Z,−).

This is natural also in Z, since maps of third terms lift to maps
of the chosen conflations and induce the corresponding maps on
both defects. Bilinearity makes τ R-linear by Yoneda. Thus He–Pan
Lemma 3.1 gives the required AR–Serre formula over R. Finally P and I
are functorially finite by finite type and Hom-finiteness, and
idempotent completeness implies weak idempotent completeness.
The same checks apply inside each biclosed hull with its restricted
structure from §3.2.

## Detecting the hull

Write Q for closure under targets of deflations, S for closure under
sources of inflations, and H for biclosed closure. Subcategories are
full additive and closed under isomorphisms and summands. By composition
and direct sums, one deflation or inflation suffices for Q or S.

Recall [H = SQ = QS](2026-12-16-150517-classifying-hulls-by-maps-between-the-boundaries.md).
Given a deflation T → Y and an inflation X → Y, complete the latter
to a conflation X → Y → Z. Apply (ET4)ᵒᵖ to the composable deflations
T → Y → Z. It gives a conflation W → T → Z and a deflation W → X.
Thus SQ ⊆ QS, and duality gives the reverse inclusion. The common
composite is closed both ways and hence is H.

For Q-closed T we get H(T) = S(T). This is all of C exactly when
T contains I. Indeed an inflation from an injective into an object
of T splits, and conversely C has enough injectives. Dually an
S-closed U has full hull exactly when it contains P.

## Deleting injectives and projectives

Let π⁺ denote projection to C⁺. For T containing I, membership in T
is detected by membership in π⁺T since the quotient deletes precisely
the injective indecomposables and preserves the other isoclasses.
We claim

    π⁺ Q(T) = Q in C⁺ applied to π⁺T.

Given a deflation f from T₀ in T to Y, take a right I-approximation
a from I₀ to Y. The row (f,a) from T₀ ⊕ I₀ to Y is a deflation
by (WIC), since its restriction to T₀ is f. Every map from an
injective to Y lifts through this row, so it is an E_I-deflation.
Its image is π⁺f after identifying π⁺I₀ with zero. Conversely every
deflation in C⁺ is isomorphic to the image of a relative deflation.
If its source belongs to π⁺T, the source upstairs belongs to T.
This proves the claim, including when the source downstairs is zero.

Thus deletion gives a bijection from Q-closed families of full hull
to Q-closed families in C⁺. Dually projection π⁻ to C⁻ identifies
S-closed families of full hull with S-closed families in C⁻.
Exactness of τ and its inverse transports these last families
bijectively to the S-closed families in C⁺.

## Recursion and changes to §3

Work inside the common hull B, using its own P, I and τ. The two
deletions subtract the same number d of indecomposable types by the
AR bijection. If d = 0, enough projectives and injectives give
deflations 0 → X and inflations X → 0 for every X, so both families
consist only of B. Otherwise apply induction in B⁺. Starting from T,
take π⁺T, apply the smaller bijection, transport back by τ⁻¹, and
restore the projectives. This is precisely the original recursion.
It fixes B because each operation takes the whole category to the
whole category at the next step. Taking the union over hulls proves
the result. The draft's naturality argument still applies, since on
indecomposable classes τ is determined by almost split extriangles.

For a revision, keep the restriction to biclosed subcategories and
the construction of the relative quotients. The octahedral argument
gives Proposition 3.6 directly, so Lemmas 3.1 and 3.5 can be omitted.
The approximation argument, its dual and He–Pan give Proposition 3.10
without computing the projectives and injectives in Proposition 3.8(2)–(3).
Use the zero-object argument above in the base case of Theorem 3.12.
