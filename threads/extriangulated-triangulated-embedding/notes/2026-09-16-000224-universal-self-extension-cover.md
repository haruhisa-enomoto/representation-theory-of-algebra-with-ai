# A universal exact cover for a one-dimensional self-extension

Date: 2026-09-16T00:02:24+09:00
Agent: Codex

## Outcome

Let k be a field and C a k-linear extriangulated category. Suppose X,P
are objects, P is projective-injective, and there is a conflation

    X --i--> P --p--> X --δ⇢,       E(X,X)=kδ ≠ 0.                 (1)

Then the full subcategory C₀ of finite direct sums of X and P is
extension-closed and algebraic, with the specified induced structure.
If C is idempotent-complete, the full subcategory add(X⊕P), including
direct summands, is likewise extension-closed and algebraic.

No Hom-finiteness, locality of endomorphism rings, or bound on the
number of algebra generators is needed. All categories used are
essentially small after restricting to the indicated generators.
The result is `proved/agent`, using the checked literature ingredients
in Section 6. No novelty is claimed.

Consequently every connected, Hom-finite, idempotent-complete k-linear
Frobenius extriangulated category with two indecomposables X,Q,
projective-injectives add Q, and stable endomorphism ring
End(X)/[Q](X,X)=k is algebraic. This includes every multiplicity-one
case with End(X)/rad End(X)=k, and every such split case with
dim_k End(X)≤3. The general campaign is not resolved.

## 1. Identities forced by the given conflation

Products mean composition, with the rightmost map applied first. Put

    S=End(P), R=End(X), U=C(P,X), V=C(X,P),
    t₀=ip ∈ S, I=pSi ⊆ R.

Projectivity and injectivity of P and Hom–E exactness give

    U=pS,                    V=Si,
    ker(S --p∘--> U)=t₀S,    ker(S --∘i--> V)=St₀.              (2)

For example, the first kernel is iU=ipS. Every endomorphism of X
factoring through a finite sum of P belongs to pSi, so I is a two-sided
ideal of R. The connecting homomorphism R→E(X,X) sends 1 to δ and
has kernel I. Since it is k-linear and E(X,X)=kδ,

    R=k·1 ⊕ I                                                     (3)

as vector spaces, with scalar quotient as a k-algebra. Both actions
on E(X,X) are this scalar action: I factors through P and hence
annihilates E, and scalar identities act by their scalars.

One further kernel identity is essential:

    ker(S→I, s↦psi)=k·1+t₀S+St₀.                                (4)

Indeed, if psi=0, exactness at V gives si=ir for some r∈R. Write
r=λ1+pai by (3). Then (s−λ1−t₀a)i=0, so (2) puts this difference
in St₀. The reverse inclusion follows from pi=0, pt₀=0, t₀i=0.
Also t₀²=0. Neither I nor S is assumed nilpotent or local.

Every extension between objects of C₀ is a matrix over k in its X,X
block; all other blocks vanish. Scalar row and column operations are
induced by endpoint automorphisms. Rank normal form and additivity of
the realization express every extension as a sum of copies of (1)
and split extensions. In particular its middle term is in C₀. This
establishes the extension-closed assertion and describes the entire
specified structure on C₀.

## 2. The free algebra and its cyclic module

Choose a set of k-algebra generators s_λ of S and set

    H=k⟨t,z_λ | λ∈L⟩/(t²),
    π:H→S,       t↦t₀, z_λ↦s_λ,
    J=ker π.

One may take a variable for each member of a vector-space basis of S.
Thus π is surjective without any finite presentation assumption.
The algebra H has the basis of words containing no consecutive tt.
In particular, tH is the span of words beginning in t, and Ht the
span of words ending in t. Left multiplication by t has image and
kernel tH; right multiplication by t has image and kernel Ht.

Use right H-modules and put M=H/tH. There is a short exact sequence

    0 → M --i_H--> H --p_H--> M → 0,                             (5)
    i_H(h mod tH)=th,             p_H(h)=h mod tH.

The word basis proves well-definedness and injectivity of i_H, and
identifies its image with the kernel of p_H. As endomorphisms of the
right regular module, identify h∈H with left multiplication by h.
Thus i_Hp_H=t and p_Hi_H=0.

Maps out of the cyclic module M are determined by the image of its
generator, which must be annihilated on the right by t. The word
basis gives the following complete Hom descriptions:

    End_H(H)=H,
    Hom_H(H,M)={p_Hh : h∈H},       ker(h↦p_Hh)=tH,
    Hom_H(M,H)={hi_H : h∈H},       ker(h↦hi_H)=Ht,
    End_H(M)=k·1_M ⊕ p_HHi_H,
    ker(h↦p_Hhi_H)=k·1+tH+Ht.                                   (6)

For clarity, a basis of M consists of the empty word and all words
beginning in some z_λ. Among these, right multiplication by t kills
exactly the empty word and the words ending in t. Thus the non-scalar
endomorphisms of M have basis the words beginning in a z_λ and
ending in t. They are precisely the images of p_Hhi_H. The only
words h giving zero under this map are the empty word, words beginning
in t, and words ending in t. Distinct remaining words give distinct
words ht. This proves the final two assertions of (6), including
the directness of the scalar summand.

The summand p_HHi_H is an ideal, since

    (p_Hhi_H)(p_Hh'i_H)=p_Hht h'i_H.                              (7)

It is exactly the ideal of endomorphisms of M factoring through
finite sums of H; no radical or nilpotence assertion about it is needed.

Applying Hom_H(-,H) and Hom_H(-,M) to (5), with H projective, gives

    Ext¹_H(M,H)=0,              Ext¹_H(M,M)=k.                    (8)

For the first equality, restriction End(H)→Hom(M,H) is surjective
by (6). For the second, restriction Hom(H,M)→End(M) has image
p_HHi_H, so its cokernel is k. The class of (5) is the image of
1_M in that cokernel, and is therefore a nonzero generator.

## 3. An exact Frobenius category with one extension generator

Let B be the full subcategory of Mod-H whose objects are finite
direct sums of M and H. Here finite direct sums are intended;
closure under arbitrary direct summands is not assumed.

Equations (8), projectivity of H, and scalar rank normal form show
that B is extension-closed in Mod-H. More explicitly, every Ext¹
matrix has only its M,M block possibly nonzero, and invertible scalar
matrices reduce it to copies of (5) and split short exact sequences.
Their middle terms lie in B. Consequently B is a Quillen exact
category with its inherited structure. Its entire Ext¹ bifunctor
is the indicated matrix bifunctor over k.

The object H is both projective and injective in B. Sequence (5)
and split sequences supply enough projectives and injectives. Every
object containing an M summand has a nonzero Ext¹ against M, on
either side, so the projective-injective objects of B are precisely
those isomorphic to finite sums of H. Thus B is Frobenius exact.

These statements do not require H to be finite-dimensional, noetherian,
or coherent. The ambient abelian category is the category of all
right modules, not the category of finite-dimensional modules.

## 4. The full functor and its exact kernel

Define an additive functor F:B→C₀ by M↦X, H↦P and

    h                  ↦ π(h),
    p_Hh               ↦ pπ(h),
    hi_H               ↦ π(h)i,
    λ1_M+p_Hhi_H       ↦ λ1_X+pπ(h)i.                            (9)

Descriptions (2), (4), and (6) show that these assignments are
well-defined. All mixed compositions are respected. Explicitly,
in addition to multiplication in H, the nontrivial generator products
are p_Ha·bi_H=p_Hab i_H and ai_H·p_Hb=atb; their images are
pπ(a)π(b)i and π(a)t₀π(b), respectively. Products involving an
endomorphism of M reduce to these and (7). Scalar terms and finite
matrices cause no further relation. If one wants fixed object
presentations, use the equivalent formal additive matrix category
on M,H throughout.

The functor is full by the surjectivity of π and (2)–(3). Sending
the class of (5) to δ gives a natural isomorphism
Ext¹_B(−,−)≅E_C₀(F−,F−): the endpoint actions in both categories
are scalar quotients, and the other blocks vanish. Rank normal form
then proves preservation of every realization, not just (5).

Let b be the categorical two-sided ideal generated by the maps
j:H→H for all j∈J. We prove

    ker F=b.                                                      (10)

The inclusion b⊆ker F is immediate. For the reverse inclusion it
suffices to consider the four Hom spaces of the generators.

- H,H: the kernel is J by definition.
- H,M: if pπ(h)=0, (2) gives π(h)=t₀a for some a∈S. Choose a
  lift a'∈H. Then j=h−ta'∈J and p_Hh=p_Hj.
- M,H: if π(h)i=0, similarly write π(h)=bt₀ and lift b to b'.
  Then j=h−b't∈J and hi_H=ji_H.
- M,M: suppose λ1_X+pπ(h)i=0. Passing to R/I=k forces λ=0.
  Equation (4) writes π(h)=μ1+t₀a+bt₀. Lift a,b to a',b'∈H.
  Then j=h−μ1−ta'−b't belongs to J. Equation (6) gives
  p_Hhi_H=p_Hji_H, as required.

All four kernels are therefore generated by the selected maps on H.
It follows that (9) induces an equivalence, with the specified
extension bifunctor and realizations,

    B/b ≅ C₀.                                                     (11)

Every generator of b has projective-injective domain and codomain
in the exact category B. Chen's morphism-ideal quotient theorem
therefore makes B/b algebraic. This proves the main assertion.
In particular the construction does not quotient C₀ by its projective
object: all prescribed morphisms through P survive unless their
chosen lift belongs to the precisely calculated kernel.

## 5. Direct summands and the two-object consequence

An essentially small algebraic triangulated category embeds fully
and triangulatedly in the derived category D(A) of a small dg
category A. Indeed, in Keller's theorem cited below choose a small
full set of generators for the given triangulated category (or all
objects of a skeleton) and use part (a). The category D(A) is
idempotent-complete because it has arbitrary coproducts. Its
triangulated subcategory generated by the image and its direct
summands is essentially small and algebraic. Hence an algebraic
realization may always be placed in an idempotent-complete algebraic
target, without imposing idempotent completeness on B or C₀.

Now assume C is idempotent-complete and let C₁=add(X⊕P). Given
A,C'∈C₁ and an extension η∈E(C',A), choose complements A',C''
so that A⊕A', C'⊕C'' belong to C₀. Extend η by zero on the
complementary blocks. Its middle term is B_η⊕A'⊕C'', where B_η
is any middle term of η. Section 1 puts this direct sum in C₀,
so B_η belongs to C₁. Thus C₁ is extension-closed.

The embedding of C₀ extends fully faithfully to C₁ in an
idempotent-complete algebraic target. Biadditivity identifies the
extension groups on direct summands: both sides are the same
idempotent images in the already identified groups for the larger
endpoints. Realizations agree as well. The padded extension is
realized correctly in C₀, and its triangle splits as the triangle
for η plus the two split complementary triangles. Direct summands
of distinguished triangles are distinguished in an idempotent-complete
triangulated category. Thus the extension of the embedding realizes
the specified structure on C₁ and has extension-closed image.

For the two-object consequence, use the minimal projective
conflation constructed in
[the multiplicity note, Section 1](2026-09-15-213606-frobenius-brick-and-multiplicity.md#1-a-minimal-projective-conflation):

    X → Q^m → X,          m≥1.

Its connecting homomorphism gives
E(X,X)≅End(X)/[Q](X,X). Under the stable-corner hypothesis this
is k. Apply the theorem with P=Q^m; since Q is a summand of P,
its direct-summand conclusion covers all of C, for any m.

Sections 4–5 of the same multiplicity note prove that m=1 forces
[Q](X,X)=rad End(X), and that dim End(X)≤3 forces m=1.
Consequently the split-residue cases in both assertions are now
realized, independently of the size or presentation of End(Q).
These corollaries use that prior agent proof, not an assumption that
a stable realization automatically lifts across the projective ideal.

## 6. Literature ingredients and proof audit

The checked quotient inputs are:

- Fang–Gorsky–Palu–Plamondon–Pressland, *Extriangulated ideal
  quotients, with applications to cluster theory and gentle algebras*,
  [arXiv:2308.05524v2](https://arxiv.org/abs/2308.05524v2), local
  `references/items/arxiv/2308.05524v2/source/v2.tex`, lines 636–705,
  theorem `t:extriangulatedQuotient`: quotients by a chosen family
  of injective-to-projective maps inherit the unchanged extension
  bifunctor and images of realizations.
- Xiaofa Chen, *Exact dg categories II: The embedding theorem*,
  [arXiv:2406.11226v1](https://arxiv.org/abs/2406.11226v1), local
  `references/items/arxiv/2406.11226v1/source/Exact_dg_categories_II_Embedding_Theorem.tex`,
  lines 2053–2122, proposition
  `prop:idealquotientinjectiveprojective`: this quotient preserves
  algebraicity. Its proof uses a relative exact structure on the
  morphism category. It has no Hom-finiteness, finite family, or
  idempotent-completeness assumption excluding the category B here.
- Bernhard Keller, *On differential graded categories*,
  [arXiv:math/0601185v5](https://arxiv.org/abs/math/0601185v5), local
  `references/items/arxiv/math-0601185v5/source/arxiv-source.tex`,
  lines 720–727 (coproducts imply idempotent completeness),
  807–815 (algebraic subcategories and derived categories), and
  844–866 (embedding algebraic triangulated categories in dg-derived
  categories). These justify the choice of target in Section 5.

The algebra H and module Hom and Ext calculations have been checked
symbolically using the displayed word basis. No truncated word
calculation, numerical census, or QPA result is being used as proof.
The argument permits an infinite-dimensional exact cover; replacing
it by a finite-dimensional cover is not asserted.

The substantive checks are (4), the scalar summand in End_H(M), and
all four components of (10). Mere surjectivity of a cover would not
suffice: the location of its kernel among projective-injective maps
is the reason the literature quotient theorem applies. The map on
extension groups is checked separately from fullness on Hom spaces.

## Canonical implications

Replace the catalog's vanishing-reverse-composite boundary by the
universal self-extension realization theorem. Its earlier classification
and nilpotent-ideal formulas remain in their historical proof note.
The unquotiented multiplicity-one class is now covered; no nilpotent
lifting conjecture is needed for that class.

Remove the brick and dual-number realization subcases from the
two-object catalog entry, since they are subsumed here. Their finer
classifications and finite-dimensional covers remain in the evidence.
Within the split connected two-object Frobenius class, a counterexample
must now have a nondivision stable endomorphism ring, projective
middle multiplicity at least two, and dim End(X)≥4. Nonsplit residue
fields and larger extension spaces are not covered by this theorem.

The unrestricted realization question is still open. The proof uses
a single scalar extension generator with projective-injective middle;
it does not construct covers for general extriangulated categories
or for arbitrary nonenhanceable triangulated input. No data files
were produced.
