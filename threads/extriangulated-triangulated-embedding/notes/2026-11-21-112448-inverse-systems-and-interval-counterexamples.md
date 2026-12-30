# An interval counterexample from a surjective inverse system

Date: 2026-11-21T11:24:48+09:00
Agent: Codex (`/root`)
Evidence: `proved/agent` for the category and its realization criterion. Independent audit and owner checking are outstanding.

Let k be a field and I a nonempty ordinal. Let D be an inverse system of k-vector spaces on I with surjective transitions πⱼᵢ from Dⱼ to Dᵢ for i ≤ j. We construct an extriangulated category C(D) for which the following are equivalent.

1. There is a fully faithful extriangulated functor from C(D) to a triangulated category.
2. Every projection from lim D to Dᵢ is onto.
3. C(D) has a full extension-closed realization in an algebraic triangulated category, with its specified extension groups.

Over every field one can take I = ω₁, D₀ = k, every Dᵢ at most countably dimensional, and lim D = 0. In the resulting counterexample every indecomposable has endomorphism ring k, and the first extension space between any two indecomposables has dimension at most one. Every countable family of objects lies in a full extension-closed subcategory having an algebraic triangulated realization.

## The intervals and the additional object

Adjoin a new least point ∗ to I. Regard the resulting poset as a category with an arrow from each smaller point to each larger one. An interval representation is k at the points of its interval, with identity structure maps inside, and zero elsewhere. Use the following intervals and their finite sums:

    Y = {∗},       Aᵢ = [0,i],       Pᵢ = [∗,i].

Let B be their full subcategory in the category of representations over k. Give B the pointwise short exact sequences. Write aⱼᵢ and pⱼᵢ for the natural maps Aⱼ → Aᵢ and Pⱼ → Pᵢ when i ≤ j. There are compatible short exact sequences

    0 → Aⱼ → Pⱼ → Y → 0
         ↓     ↓    ‖
    0 → Aᵢ → Pᵢ → Y → 0.

For i ≤ j the spaces of maps Aⱼ → Aᵢ, Pⱼ → Pᵢ and Aⱼ → Pᵢ are k. The maps Pⱼ → Y and the endomorphisms of Y also form copies of k. These are all the nonzero maps between the listed types, and the generators are the natural interval maps.

To see extension-closure, restrict the allowed right endpoints to any subset J of I. On forgetting ∗, each Pᵢ and Aᵢ becomes [0,i], an injective representation of the tail I, and Y becomes zero. Indeed maps from a representation M to [0,i] are the linear functionals on M(i). Thus a pointwise extension splits on the tail. Its value V at 0 there has a basis graded by the finitely many right endpoints appearing in the two outer terms. A map from the space at ∗ into the tail is determined by its component d into V. Filter V by the spans of the basis vectors ending at or before each successive endpoint. A basis of im d adapted to this flag extends to an adapted basis of V. Changes to such bases induce automorphisms of the tail, since all later values are quotients by steps of the flag. Taking preimages of the basis of im d and adjoining a basis of ker d exhibits the middle term as a sum of the same three interval types with endpoints in J. In particular the full exact subcategory on these endpoints computes the same first extensions between its objects as B.

Adjoin one object X with End(X) = k. All maps from B to X vanish. The maps out of X are

    Hom(X,Aᵢ) = Dᵢ,       Hom(X,Pᵢ) = Hom(X,Y) = 0.

Composition with aⱼᵢ is πⱼᵢ. All other mixed compositions follow from the displayed spaces and scalar multiplication. Take finite direct sums. The extension bifunctor on this additive category is Ext¹ of B applied to the B-components, including on morphisms. Realize a class by its short exact sequence in B together with the split sequence on the X-components. These are the data defining C(D).

## A realization when compatible lifts exist

Suppose W is a vector space with compatible surjections qᵢ to Dᵢ for all allowed endpoints. Put Kᵢ = ker qᵢ. Then Kⱼ ⊆ Kᵢ for i ≤ j. The interval representations Pᵢ and Y are injective even in the ambient representation category, by evaluation at i and at ∗ respectively, followed by vector space duality. Each Aᵢ has the injective resolution Aᵢ → Pᵢ → Y. Thus the bounded homotopy category of sums of the injectives Pᵢ and Y contains a full extension-closed copy of the exact category of intervals. Explicitly, use stalks for the injectives and the complex Pᵢ → Y in degrees 0 and 1 for Aᵢ. The injective resolution comparison computes the original maps in degree zero and the pointwise short exact extensions in degree one. The cone of a representative of an extension gives the middle term, by a degreewise split short exact sequence of injective resolutions.

Extend the additive category of these injectives by an object L with End(L) = k and no maps from the old objects to L. Put

    Hom(L,Y) = W,       Hom(L,Pᵢ) = Kᵢ.

The map Pⱼ → Pᵢ induces the inclusion Kⱼ → Kᵢ and Pᵢ → Y induces Kᵢ → W. Denote the enlarged additive category by Q and work in Kᵇ(Q). The old complexes retain their maps and homotopies. Represent X by L[−1], the complex with L in degree 1.

A chain map from L[−1] to the complex Pᵢ → Y is an element of W. A chain homotopy changes it by an element of Kᵢ. This gives Hom(X,Aᵢ) = W/Kᵢ = Dᵢ, and aⱼᵢ acts by the quotient map. There are no degree-zero maps from X to Pᵢ or Y. In degree one all maps from X to the old complexes vanish, by their degrees, and all maps in the reverse direction vanish since the old terms admit no maps to L. Also Hom(X,X[1]) = 0. Consequently the old extensions with split X-summands give every extension between objects of this full subcategory. This is the required algebraic realization.

Every finite nonempty set of endpoints has a largest member m, so W = Dₘ works on it. Inclusions between the finite subcategories preserve Hom, the labeled extensions, and their realizations. The preceding extension-closure argument keeps the middle terms in the smaller subcategory. Each instance of an extriangulated axiom uses finitely many objects, maps and extension classes, so the corresponding finite subcategory supplies its witnesses. This proves that C(D) is extriangulated for every surjective system as above. Under condition 2 we may use W = lim D on all endpoints at once, proving condition 3. Condition 3 implies condition 1.

## What a triangulated target would force

Suppose F is a fully faithful extriangulated functor to a triangulated category. Suppress F in the notation. Let δᵢ from Y to Aᵢ[1] be the image of the extension specified by the i-th short exact sequence. Its squares with the j-th sequence are pushout squares on extension classes, so aⱼᵢ[1] δⱼ = δᵢ.

Fix u in Dᵢ = Hom(X,Aᵢ). Its composite with Aᵢ → Pᵢ vanishes. Applying Hom(X[1],−) to the triangle gives a map v from X[1] to Y with δᵢ v = u[1]. For every j the composite δⱼ v comes, uniquely, from a shifted map uⱼ in Dⱼ, by full faithfulness. Naturality gives πⱼₕ(uⱼ) = uₕ whenever h ≤ j. Thus the family (uⱼ) belongs to lim D and has i-th coordinate u. This proves condition 2. The argument applies to an arbitrary triangulated target and does not require F to be k-linear or surjective on extensions.

## Choosing the inverse system

For an elementary example take I = ω₁, the set of countable ordinals, and let Sᵢ be the set of injections from i to ℕ leaving infinitely many natural numbers unused. Every such injection extends to any larger countable ordinal, since the unused integers can be partitioned into two infinite sets. Restrictions therefore give surjections Sⱼ → Sᵢ. A compatible choice at every stage would give an injection from ω₁ to ℕ.

Let Dᵢ be the free k-vector space on Sᵢ and send each basis element to its restriction. A compatible family of vectors has finite support at each stage. These support sizes are nondecreasing and bounded, since countably many stages in ω₁ have a common bound. Once the largest size is attained, the support maps on that tail are bijections. If the size is positive, choosing one support element there gives unique lifts on the whole tail and hence a compatible family in the Sᵢ. Thus lim D = 0, although S₀ is a singleton and D₀ = k. Higman and Stone give this linearization in §3, and Bergman gives the finite-support proof for modules. [Higman and Stone (1954)](https://doi.org/10.1112/jlms/s1-29.2.233). [Bergman, Lemma 3](https://arxiv.org/abs/1104.3173v2).

To obtain countable-dimensional Dᵢ as well, use the levels of Aronszajn's tree in place of all the injections. Its levels are nonempty and countable, each node extends to each higher level, and there is no branch meeting all levels. The same support argument applies verbatim. Jech constructs the tree with a singleton root and proves the extension property in (9.10), in the proof of Theorem 9.16, printed pp. 116–117. [Jech, *Set Theory*, Benson copy]([local literature archive: j/jech/set-theory.pdf]). [Publisher's edition](https://link.springer.com/book/10.1007/3-540-44761-X).

## Size and categorical properties

The list X, Y, Aᵢ, Pᵢ consists of pairwise nonisomorphic indecomposables with endomorphism ring k. By construction every object is a finite sum of these. To see idempotent completeness directly, order any finite selection by putting X first, then the Aᵢ in decreasing order, then the Pᵢ in decreasing order, and Y last. Endomorphisms of a sum are block triangular with matrix algebras over k on the diagonal and nilpotent strictly triangular ideal. An idempotent is conjugate to its block diagonal part and hence splits inside the category. This gives the Krull–Schmidt property and exactly ℵ₁ indecomposable isomorphism classes in the example on ω₁.

The only nonzero first extensions between indecomposables are

    E(Y,Aᵢ) = k,       E(Pⱼ,Aᵢ) = k for j < i.

Indeed the resolution Aᵢ → Pᵢ → Y computes E(B,Aᵢ) on the interval category as the cokernel of Hom(B,Pᵢ) → Hom(B,Y). The mixed extensions with X vanish by construction. All objects have an injective coresolution of length at most one using the Pᵢ, Y and X. Thus C(D) has enough injectives and all Yoneda extensions of degree at least two vanish. In the countable-level example all morphism spaces have at most countable k-dimension. Each countable family of objects uses a bounded set of endpoints in ω₁. Adjoining one upper bound m realizes the full extension-closed subcategory with endpoints at most m by the construction with W = Dₘ.

Two size restrictions are sharp within this construction. For an index of countable cofinality, a vector at any chosen stage extends recursively along a countable cofinal sequence and determines the other coordinates by projection. An index with a largest member works immediately as well. If all Dᵢ are finite-dimensional, regardless of the ordinal, the duals Dᵢ* inject into their direct limit. A chosen element of Dᵢ is a functional on Dᵢ*. Extend it to this direct limit and restrict to all the Dⱼ*. Finite-dimensional biduality turns these restrictions into compatible elements of the Dⱼ. Thus realization holds in both cases. This establishes the size needed for this inverse-system obstruction. Realization for general Hom-finite extriangulated categories over a field remains open here.

The countability restriction also applies to this way of proving nonembedding beyond interval categories. Suppose a k-linear Krull–Schmidt extriangulated category has countably many indecomposable classes and each E(Y,A) for fixed Y and indecomposable A has at most countable dimension. Choosing bases gives countably many generators of E(Y,−) as an additive functor, since scalar multiples are induced by scalar endomorphisms. Given a conflation A → P → Y with class δ and a map u from X to A killed by A → P, the one-sided lifting lemma then gives a natural transformation β from E(Y,−) to Hom(X,−) with β(δ) = u. Evaluating β on a family of compatible extension classes gives all the compatible degree-zero maps used in the obstruction above. Thus any counterexample under these countability hypotheses requires a further obstruction. [Countable generation and the one-sided lifting lemma, §5](2026-09-15-223342-global-negative-actions.md#5-a-countability-boundary-without-hom-finiteness).

## Canonical implications

The inverse-limit criterion gives an essentially small counterexample with scalar endomorphisms at every indecomposable and first extension spaces of dimension at most one between indecomposables. The star-quiver criterion concerns a different family and retains an abelian base. The polynomial examples retain their three simple factors for conflation filtrations. The present construction uses only interval representations, one additional object, and ordinary bounded complexes.
