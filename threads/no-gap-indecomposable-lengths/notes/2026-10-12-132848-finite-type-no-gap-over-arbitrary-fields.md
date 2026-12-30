# Representation-finite no-gap over arbitrary fields

Date: 2026-10-12T13:28:48+09:00
Agent: OpenAI assistant in pi (constructing agent)
Status: proved/agent, using the identified literature inputs; no independent audit or owner verification; no novelty claim

## Target and result

The owner requested an attack on no-gap for representation-finite algebras over
perfect fields. This directed investigation resolves that target and, by the
same argument, removes perfectness. It does not start a new full-resolution
campaign on representation-infinite algebras or authorize manuscript editing.

**Theorem.** Let k be any field and A a finite-dimensional representation-finite
k-algebra. If X is a nonsimple indecomposable finite A-module, there are an
indecomposable Y and a simple S such that

    [X] = [Y] + [S]  in K₀(mod A).

Thus l(Y)=l(X)−1. In particular the indecomposable composition lengths form an
initial interval. The equality is stronger than just the equality of lengths:
one composition-factor coordinate is reduced by one.

**Additional conclusion.** If |k|>2 and A is k-linearly modulated-standard,
every nonsimple indecomposable X has an indecomposable submodule or quotient
of length l(X)−1. Consequently all indecomposables are accessible. In particular
this holds over every perfect field of characteristic different from two, by
[multiplicative-basis-conceptual-proof:71](../../multiplicative-basis-conceptual-proof/CLAIMS.md).

The unrestricted theorem is numerical: it does NOT assert a submodule or
quotient of the original X. This distinction is necessary over F₂.

Modules are finite-dimensional left modules. First replace A by a basic
Morita-equivalent algebra; this preserves composition multiplicities and all
conclusions at issue. Multiplication of endomorphisms uses ordinary composition.

## 1. A graded companion, not a standardness assertion

Let C=mod A as an additive category, with categorical radical R, and let
G=gr_R C. There are finitely many indecomposable labels and R is nilpotent,
so the completed associated grading used by Iyama agrees with the ordinary
finite grading. Its degree-zero endomorphisms at X are

    D_X = End_A(X)/rad End_A(X),

and degree-zero Hom between distinct indecomposable labels is zero.

Iyama, *τ-Categories I: Ladders*, Theorem 5.2, says that G is a strict
τ-category with the same objects in the left and right τ-sequences as C.
There is no algebraic-closure, perfectness, splitness, or characteristic
assumption in this theorem.

The function λ(X)=l_A(X) is positive and additive on nonboundary meshes.
At every indecomposable projective the right defect is one, and at every
indecomposable injective the left defect is one. These statements only involve
the objects in the τ-sequences, so the same function works on G. In Iyama's
notation its left positive-defect set is all of I(G).

The algebra Γ=gr_rad End_A(⊕X) is finite-dimensional over k, and G is its
category of finitely generated projectives (up to the harmless opposite
convention). Apply Iyama, *The relationship between homological properties
and representation theoretic realization of artin algebras*, Theorem 3.3,
(5)⇒(6),(3). It follows that G is abelian and is a finite module category.
The projective labels are precisely the original indecomposable projectives
P_i, since these are characterized by τ⁺P_i=0. The identification also follows
from the realization statement preceding that theorem, Section 3.2(2).

Put P=⊕P_i in G and define

    A⁰ = End_G(P)^op,       X⁰ = G(P,X).

Projective evaluation gives a k-linear equivalence G≃mod A⁰. In particular
A⁰ is a finite-dimensional representation-finite k-algebra, and its complete
list of indecomposables is indexed by the original X. The construction is
k-linear: P is a projective generator of the already k-linear abelian category,
and its endomorphism algebra is the displayed finite-dimensional k-algebra.
There is no appeal to a field-compatible choice of an abstract realization.

This is an object and composition-vector correspondence, NOT an equivalence
mod A≃mod A⁰. In particular the inseparable standardness obstruction recorded
earlier does not obstruct this construction.

## 2. Composition multiplicities survive the companion

Let S_i be the top of P_i and put d_i=dim_k End_A(S_i). For any A-module X,
exactness of Hom_A(P_i,−) and evaluation on simples give

    [X:S_i] = dim_k Hom_A(P_i,X) / d_i.

This formula uses k-dimensions only as a way of computing composition
multiplicities; it does not assume that d_i=1. Indeed Hom_A(P_i,S_j) is zero
for i≠j and has k-dimension d_i for i=j.

Taking an associated grading preserves the total k-dimension of each Hom
space. Also the projective vertex division algebra of A⁰ is D_(P_i), the same
as for A, so its top simple S_i⁰ has endomorphism division algebra of dimension
d_i. Projective evaluation consequently gives

    [X⁰:S_i⁰]
      = dim_k G(P_i,X)/d_i
      = dim_k Hom_A(P_i,X)/d_i
      = [X:S_i].

Thus the entire labelled composition vector is preserved. In particular the
simple labels themselves correspond.

The grading on G makes A⁰ nonnegatively graded with semisimple degree zero,
and makes each X⁰ a graded module. Full faithfulness of projective evaluation
and homogeneity of composition give

    Hom_(A⁰)(X⁰,Y⁰)_r = G(X,Y)_r.

These are the ordinary homogeneous module maps of degree r. To verify that
there are no extra homogeneous maps, take any ungraded module map, express
its corresponding morphism of G as the sum of its homogeneous components,
and evaluate each component on P. Evaluation is faithful and each summand
changes the module degree by precisely its categorical degree. It follows that

    Hom_(A⁰)(X⁰,Y⁰)_r = 0 for r<0,
    Hom_(A⁰)(X⁰,Y⁰)_0 = 0 for X≠Y,
    End_(A⁰)(X⁰)_0 = D_X.

The last ring is a division algebra, not necessarily k. No part of the next
argument needs it to be k.

## 3. The finite grading intervals really are representation-directed

We extend the finite-interval argument of
[the earlier algebraically closed proof](../../multiplicative-basis-conceptual-proof/notes/2026-09-09-082355-finite-type-no-gap-through-directed-grading-intervals.md),
Section 2, to division-ring degree-zero endomorphisms.

### Exhaustion of graded indecomposables

Let Z be an indecomposable finite graded A⁰-module. Ungraded, it is a direct
sum of members of the list X⁰, with repetitions permitted. Choose the resulting
splittings f_j:X_j⁰→Z and g_j:Z→X_j⁰, so Σ_j f_j g_j=1_Z.
Every module map has a finite homogeneous decomposition. Taking degree zero,

    1_Z = Σ_(j,r) (f_j)_r (g_j)_(-r).

The ring End_gr(Z) is local: graded Fitting's lemma applies in the finite-length
graded module category. Nonunits form an ideal, so at least one displayed
summand is invertible. This exhibits Z as a graded direct summand of a grading
shift of X_j⁰. Since X_j⁰ is indecomposable even ungraded, the summand is the
whole module. Thus every graded indecomposable is a shift of one X⁰. Conversely
these shifts are indecomposable, since forgetting grading cannot turn a graded
decomposition into anything other than an ungraded decomposition.

In particular, forgetting grading preserves indecomposability for EVERY finite
graded A⁰-module that is indecomposable in the graded category. We do not rely
on a general covering-density theorem here.

### Finite windows and direction

For a finite integer interval I=[p,q], let B_I be the finite grading-cover
algebra of A⁰ with vertices (i,a), a∈I. Its modules are exactly graded A⁰-modules
supported in I. Nonnegative grading makes extension by zero legitimate:
a product whose start and end heights lie in I has every intermediate height
in I. Equivalently one takes the convex interval of the integer cover.

The indecomposables of B_I are exactly those shifts X⁰⟨s⟩ whose supports lie
in I. There are finitely many of them. With (V⟨s⟩)_a=V_(a−s),

    Hom_gr(X⁰⟨s⟩,Y⁰⟨t⟩) = Hom_(A⁰)(X⁰,Y⁰)_(s−t).

A nonzero nonisomorphism between these indecomposables forces s>t: negative
degree is impossible, and in degree zero a nonzero map is either absent or
an invertible element of D_X. Hence no cycle of nonzero nonisomorphisms
exists. B_I is representation-directed, not merely an algebra with an acyclic
ordinary quiver.

Choose I containing the supports of all finitely many normalized X⁰. Then
forgetting the grading defines an exact faithful functor

    F: mod B_I → mod A⁰

which is dense on objects and preserves indecomposability. It sends the simple
at (i,a) to S_i⁰. Consequently F preserves composition length and sends
composition vectors to their sums over the height fibres. This is why no
weights from division algebras spoil the final one-step shortening.

## 4. Dräxler closes the case |k|>2

Dräxler, *On indecomposable modules over directed algebras*, Proc. Amer. Math.
Soc. 112 (1991), 321–327, Theorem 1.2 (p. 322), states:

> For a representation-directed finite-dimensional algebra over a field with
> more than two elements, every nonsimple indecomposable is an extension of
> an indecomposable and a simple module.

This theorem has no splitness hypothesis. The source's dimension vectors
explicitly count composition factors, and its proof uses division algebras at
the vertices. The theorem and field hypothesis were visually checked against
the original p. 322 during this investigation.

Given X over A, lift X⁰ to the chosen interval. Dräxler supplies an exact
sequence with middle term that lift and end terms an indecomposable Y~ and
a simple at some (i,a), in either order. Push down to A⁰. The nonsimple end
term remains indecomposable, and the simple remains S_i⁰. Therefore its
composition vector is that of X⁰ minus e_i. Transport this vector back via
Section 2 to an indecomposable Y over A. This proves the theorem when |k|>2.

No assertion that this exact sequence transports back to A is made. Unless
A itself is standard, Section 1 gave no equivalence of module categories.

## 5. Coprime finite-field extension removes F₂

We use the following elementary lemma, which holds over any finite field.

**Lemma.** Let A be representation-finite over k=F_q. There are arbitrarily
large finite extensions K/k for which extension of scalars induces a bijection

    ind A → ind(A_K)

preserving the labelled composition-factor multiplicities, including the
simple labels.

**Proof.** For each indecomposable X, the finite division ring
D_X=End_A(X)/rad is a finite field F_(q^(d_X)), by Wedderburn's theorem.
Choose m>1 coprime to every d_X; primes exceeding their maximum suffice.
Put K=F_(q^m). Since the extension is separable and k is perfect,

    End_(A_K)(X_K)/rad ≅ K⊗_k D_X ≅ F_(q^(m d_X)),

which is a field. Thus X_K is indecomposable for every X.

Distinct X remain distinct: an isomorphism X_K≅Y_K, restricted to A, would
imply X^m≅Y^m and hence X≅Y by Krull–Schmidt.

Conversely, separability splits induction–restriction for A_K-modules. Every
indecomposable V over A_K is therefore a summand of K⊗_k Res V. Decomposing
Res V into A-indecomposables and using the indecomposability of their scalar
extensions shows that V≅X_K for some X. This proves the bijection and finite
representation type after extension.

If S is simple, S_K is semisimple because rad(A_K)=K⊗rad A, and is
indecomposable by the preceding argument. Hence S_K is simple. Exact scalar
extension sends each composition series to a composition series with the
corresponding simple labels, which proves the multiplicity assertion. ∎

Now take k=F₂ and choose K as in the lemma. It has more than two elements, so
Section 4 applies to A_K. For X_K it gives an indecomposable V and a simple
T with [V]=[X_K]−[T]. Write V=Y_K and T=S_K using the bijection. Preservation
of composition vectors yields [Y]=[X]−[S], as required.

This argument does not descend a chosen injection or surjection. It therefore
does not contradict the F₂ three-subspace counterexample to accessibility.

## 6. Accessibility when actual standardness is available

If A is modulated-standard, the compatible grading can be put on mod A
itself. Then A⁰ may be replaced by A in Sections 2–3. For |k|>2, the exact
sequence supplied by Dräxler pushes down to an exact sequence with middle
term the original X, with indecomposable end terms, one simple. Induction on
length proves accessibility of every indecomposable.

By the earlier constructing-agent standardness theorem this applies to all
representation-finite algebras over perfect fields of characteristic different
from two. It also applies to any separately known standard case in
characteristic two with |k|>2. No all-characteristic accessibility theorem is
asserted here.

## 7. Dependencies, literature check, and boundaries

The no-gap proof uses:

1. Iyama, *τ-Categories I: Ladders*, Algebras and Representation Theory 8
   (2005), Theorem 5.2, printed p. 309, for preservation of the τ-sequences
   under associated grading. Local text:
   `references/derived/text/iyama-tau-categories-i.txt`, lines 1017–1059.
   The theorem was also visually checked on
   `references/derived/pages/iyama-tau-categories-i/tau-categories-I_p13.png`.
2. Iyama, *The relationship between homological properties and representation
   theoretic realization of artin algebras*, arXiv:math0307392v1, Theorem 3.3,
   especially (5)⇒(6),(3), and Section 3.2(2) for projective labels. Local TeX:
   `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 649–699.
   The scope is artin algebras, not only algebras over algebraically closed
   fields. These are realization inputs, not an assumed standardness result.
3. The graded splitting argument in Section 3, extending the older
   algebraically closed construction to division-ring degree zero.
4. Dräxler's Theorem 1.2, DOI `10.1090/S0002-9939-1991-1062830-X`.
   Original: `[local literature archive: di/draexler/on-indecomposable-modules-over-directed-algebras.pdf]`.
   Prepared text: `references/derived/text/draexler-indecomposable-directed.ocr.txt`.
   Visually checked page: `references/derived/pages/on-indecomposable-modules-over-directed-algebras_p2.png`.
5. The finite-field lemma in Section 5, using only Wedderburn's little theorem,
   finite-field tensor products, and separable induction–restriction.

This no-gap proof does not use BGRS standardness, the unipotent descent proof,
or mild representation-infinite covering theory. The accessibility corollary
in Section 6 does use actual standardness.

Forward-citation checks on 2026-10-12 used `tools/reference_citations.py` for
Dräxler's paper and Bongartz's arXiv:0904.4609v2. Both Semantic Scholar and
OpenAlex resolved and fully paginated their available graphs. They returned
five merged records for Dräxler and 28 for Bongartz. The directly relevant
Bongartz surveys already checked here retain the split-field formulation.
Other returned titles concern hereditary cases, Hall algebras, accessibility,
minimal infinite algebras, and related topics; this is not an exhaustive
priority audit. No novelty or literature-wide first-resolution claim is made.
The cached discovery JSON is disposable and not proof evidence.

Nothing here proves no-gap for arbitrary representation-infinite nonsplit
algebras, and nothing here asserts an extension to arbitrary artin algebras
not finite-dimensional over a field. Those remain outside this completed
assignment. No QPA computation, experiment, or data certificate was used.

## Canonical implications

- Strengthen `multiplicative-basis-conceptual-proof:47` to the arbitrary-field
  composition-vector companion and directed interval theorem; it remains the
  primary catalog location for that existing construction.
- Strengthen `multiplicative-basis-conceptual-proof:48`, the existing primary
  finite-type no-gap claim, to all fields. Preserve the earlier audited
  algebraically closed proof as narrower provenance; the new scope is not
  independently audited.
- Strengthen the directed-cover part of Claim 73 there and record the
  perfect-field odd-characteristic accessibility consequence.
- Update this thread's current answer and retire its representation-finite
  counterexample frontier. Preserve the historical computation records and
  precise AR-adjacency obstruction; do not reinterpret them as a proof.
- Move the remaining inline catalog to CLAIMS.md, citing the existing primary
  claims for finite-type no-gap rather than duplicating their statements.
- Mark the former representation-finite search route as mathematically
  excluded in CAMPAIGN.md, preserving its historical approval and broad target.
- No changes to manuscripts, owner-checked statuses, or the scope of the
  broader historical artin-algebra campaign.
