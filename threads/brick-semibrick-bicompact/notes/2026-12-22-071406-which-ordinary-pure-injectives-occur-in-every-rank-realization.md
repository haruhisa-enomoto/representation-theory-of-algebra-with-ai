# Which ordinary pure-injectives occur in every rank realization

Date: 2026-12-22T07:14:06+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k, κ=|k|^{ℵ₀},
and I=[u,s] maximal among the torsion intervals avoiding
functorially finite points. Put

    ℰ(I) = {Y∈Mod A : Hom_A(s,Y)=0=Ext¹_A(u^⊥,Y)}
    ℬ = pp(ℰ(I))ᵒᵖ,        ℋ = Ind ℬ,

using finite sources in both tests. Recall from the
[ordinary test calculation](2026-12-22-064804-ordinary-coherent-tests-on-a-simple-quotient-of-a-tilted-heart.md) that ℬ is a small
tilted heart modulo the Serre subcategory for a maximal
interval of the same kind over a quotient algebra. We use
the sizes λ on ℬ, i.e. nonnegative additive real functions.
By the [realization theorem](2026-12-22-071321-simultaneous-realization-and-ordinary-modules-over-every-field.md) every nonzero λ
is the dimension function of coherent tests on a module Y_λ
in ℰ(I) with a commuting action of the completed dyadic matrix
algebra R, finite projective over R. Henceforth ignore that
action. Associate to Y_λ the representing object E_λ of ℋ
for its exact contravariant functor on ℬ.

## The conclusions

* The **ordinary A-module** Y_λ is uniquely determined up to
  isomorphism by λ, and is pure-injective. It even depends
  only on the zero set of λ* on finitely generated objects
  of ℋ, where

      λ*(U) = inf{ λ(X) : X∈ℬ, X↠U }.

  Isomorphism is equivalent to equality of those zero sets.
  Direct summand comparison is equivalent to reverse inclusion.
  In particular there are only finitely many possible ordinary
  modules up to isomorphism.
* All these nonzero realizations have a **common superdecomposable
  summand**, isomorphic to each nonzero summand of itself.
  They also have **κ common pairwise nonisomorphic
  indecomposable summands**. The envelope in ℋ of a direct
  sum of κ copies of any of the corresponding injectives
  still splits off E_λ. In contrast, **no** E_λ contains
  a simple subobject. Thus the κ types are all different
  from the κ types obtained from envelopes of simples.
  The socle assertion refers to ℋ, not the socle over A.
* The exact criterion for the envelope of a finitely generated
  U to split off E_λ is

      λ*(V)>0   for every nonzero finitely generated V⊆U.       (1)

  The same test works for the envelope of any sum of at most
  κ such U. For any pair λ,μ one has

      Y_{λ+μ} ≅ Y_λ ⊕ Y_μ.

  In particular one such module contains all of them as
  summands.
* The localizing subcategory of ℋ given by objects with no
  maps into E_λ contains all simple objects. **Its quotient
  is nonzero and has no simple objects at all.** Its injective
  cogenerator given by E_λ has both kinds of summands above.

No existence of an E-finite brick-infinite algebra is assumed
as an established example. The implications apply whenever
such an I occurs.

## Proof

By the [injective representation theorem](2026-12-22-071239-injectives-representing-exact-functors-into-finite-projectives-in-rank.md)
the modules are pure-injective and E_λ is injective.
Its countability requirements hold. There is a countable
detecting list by the [common envelope theorem](2026-12-22-070517-common-small-subobjects-and-one-injective-envelope-for-all-finite-presentations.md).
For two finitely generated objects use Hom as a corner of
End of their sum and the [countable dimension bound](2026-12-22-021825-module-categories-over-the-center-field-on-every-wide-interval.md#a-bound-without-a-purity-assumption-in-the-quotient)
for the large quotient category. Thus (1), the uniqueness
and comparison assertions for E_λ, and the multiplicities
follow from that theorem on injective representations. Every
simple has arbitrarily small finitely presented covers, so has
zero Hom to E_λ.

Every nonzero X∈ℬ satisfies (1) since finitely generated
subobjects are finitely presented by local coherence. Take
its envelope, which is superdecomposable by the common
envelope theorem. The [uniform quotient theorem](2026-12-22-071020-uniform-quotients-preserving-size-and-distinguished-by-a-simple-module.md)
gives the κ distinct uniform examples satisfying (1)
simultaneously for all nonzero sizes. Their injective envelopes
are indecomposable, since uniformity persists under essential
extensions.

On injectives of ℋ, the functor taking J to the ordinary
module of Hom_ℋ(−,J)|_ℬ is fully faithful by restricted
Yoneda and the [relative injective equivalence](2026-12-22-065108-relative-injectives-and-all-definable-subcategories-through-a-torsion-pair.md).
This image is closed under direct summands by idempotent
splitting. Thus isomorphisms, summands, their comparisons
and indecomposability statements pass in both directions.
These summands are pure-injective as summands of the
realizations. To see directly the exclusion of the simple
envelopes in module language, the objects corresponding to
them are pure-injective too. A pure monomorphism of ordinary
modules from such an object into an object of ℰ(I) stays
monic on all coherent tests, hence in ℋ, so splits.
This argument gives relative pure-injectivity. To obtain
absolute pure-injectivity one may use the fact that a
definable subcategory is closed under pure-injective envelopes,
or the injective descriptions of
[Claim 175](2026-12-22-022538-minimal-definable-categories-of-pure-injectives-at-wide-intervals.md).
Here is also a direct verification. Embed the given module
purely in its double k-dual, which is pure-injective by
tensor-Hom adjunction. The double dual belongs to ℰ(I)
since the two finite tests commute with double duality
using finite projective resolutions through the required
degrees. The monomorphism therefore splits.

The size cone is simplicial and finite-dimensional. For
clarity, its dimension is finite by the K₀ description.
The [vector lattice proof](2026-11-28-124002-the-shape-of-real-tf-equivalence-classes.md#finite-dimensional-cones-of-additive-functions)
applies: for two sizes take the infimum over finite
filtrations of the sums of the smaller values on their
factors. This is additive by refinement along any short
exact sequence, hence gives the infimum in the order of
additive functions. Distinct extremal rays are disjoint
there, hence independent, and the normalized section is
compact. Formula (1) in the injective representation theorem
is additive in λ. The zero set for a sum therefore depends
only on the extremal rays used. This proves finiteness
and the sum assertion, also immediate for the latter by
taking direct sums of realizations.

Finally E_λ is an injective cogenerator in the stated
localization, via the fully faithful section. Indeed the
kernel consists of objects having no maps to this injective,
hence is localizing. The injective lies in the section
image and detects every nonzero object of the quotient.
For a simple object there take a nonzero map into E_λ
and an epimorphism onto the simple from the image of a
finitely presented object X. Such an epimorphism exists
since those images generate. Applying arbitrarily fine
filtrations of X gives epimorphisms to the simple from
images of objects of arbitrarily small λ-size. The nonzero
map into E_λ generates a nonzero cyclic right R-module
embedding into Hom_ℋ(X,E_λ), since precomposition with
each cover is monic. Its image there is finite projective
of positive dimension by regularity. But the same module
embeds in the test for every one of the smaller covers,
which is impossible. All summands survive by full
faithfulness on the injectives in the section.
