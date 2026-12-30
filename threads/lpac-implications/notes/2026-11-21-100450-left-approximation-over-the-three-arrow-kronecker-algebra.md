# Left approximation of a projective over the three-arrow Kronecker algebra

Date: 2026-11-21T10:04:50+09:00
Agent: Codex
Status: proved/agent. Independent verification and literature priority are pending.

## Problem and theorem

Adámek and Rosický ask whether every full subcategory of a locally presentable category closed under small limits and directed unions is reflective. Their Theorem 6.22 gives an affirmative answer under weak Vopěnka's principle. In a module category, closure under small limits amounts to closure under products (including the empty product) and kernels of morphisms between objects of the full subcategory. A reflection is a left approximation through which every map into the subcategory factors uniquely. [Problem 4, p. 296](https://www.cambridge.org/core/books/abs/locally-presentable-and-accessible-categories/open-problems/2C96E4B704E77DA99C42BEDAB6482CCD)

Hirata's notebook claims a counterexample in a category of set-valued presheaves under V=L with no uncountable strongly inaccessible cardinal. It also claims an affirmative answer for all locally presentable categories under arbitrarily large measurable cardinals. We use the ordinal labels and the marked-object obstruction of the presheaf argument. The vector spaces on words and their realization as Kronecker representations are the additional constructions here. The positive direction of our theorem uses the published Theorem 6.22. [Notebook overview](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.4/README.md) · [Presheaf construction, §§1–6](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.4/nonreflectivity_in_the_first_inaccessible_universe.md)

**Theorem.** Let k be a field. Let Q have three arrows from 1 to 2, and put A=kQ. Work with arbitrary-dimensional representations of Q. Write P for the indecomposable projective at vertex 1, characterized by Hom(P,M) ≅ M(1).

1. Under weak Vopěnka's principle every full, isomorphism-closed subcategory of Mod A closed under products, kernels and directed unions is reflective.
2. Under V=L with no uncountable strongly inaccessible cardinal there is a definable full, isomorphism-closed subcategory C of Mod A with those three closure properties such that P has no left C-approximation.

In particular, for the fixed five-dimensional hereditary algebra over the two-element field, the assertion that P admits a left approximation for every such C is independent of ZFC relative to the consistency of ZFC with weak Vopěnka's principle. The proof also gives a single formula defining C for which the left approximation of P is independent.

## Ordinal labels

For each ordinal ξ choose a color n(ξ) in {0,1,2,3,4} and two sets C⁰(ξ), C¹(ξ) contained in ξ. Under the assumptions of part 2 we can ensure that for ξ<η the label at ξ differs from the label at η restricted to ξ, retaining the color. This is §1 of the presheaf construction.

Indeed, give 0, 1 and ω three private colors and empty sets. Give the remaining ξ of cofinality θ<ξ color 3, the singleton {θ} and the image of an increasing cofinal sequence of order type θ. For a successor, take its predecessor as the cofinal sequence of length one. The first subset distinguishes different cofinalities below the smaller ordinal. For equal cofinalities, the cofinal sequence of the later ordinal cuts the earlier ordinal in a segment of order type less than θ. The remaining ordinals are regular uncountable cardinals. Give such a ξ color 4 and the singleton {ρ}, where ρ is the least infinite cardinal below ξ with 2^ρ ≥ ξ. Such a ρ exists by the assumption on inaccessibles. For each fixed ρ the set of ξ assigned to it has cardinality at most 2^ρ. Inject this set into the power set of ρ and use the value at ξ as its second subset. This distinguishes the labels with the same ρ below their smaller index.

For a uniform definition in ZFC perform these choices in the constructible universe L, using its definable well-order to select the sequences and injections. Give any inaccessible cardinal of L the default label (0,∅,∅). Every ordinal now has a label in every universe. The distinction between initial segments is used only in part 2, where L is the universe and the default case never occurs.

## A full class of spaces with nine linear operators

Consider a vector space V with nine endomorphisms r, c₀,…,c₄, B₀, B₁, H. Morphisms commute with these operators. Define a full class D by the following requirement at every ordinal ξ. For every vector x there must be a unique vector w satisfying

    r(w) = x,                  c_n(ξ)(w) = w,
    Bⱼ Tζ(w) = H Tζ(w)        if ζ ∈ Cʲ(ξ),
    Bⱼ Tζ(w) = 0              if ζ ∉ Cʲ(ξ)       (ζ < ξ, j = 0,1).

Here the color operator in the first line is the one indexed by n(ξ). Denote this solution by Tξ(x). Formally, for each ordinal α require a sequence of functions Tξ through α satisfying the indicated existence and uniqueness clause at each stage. The prefix sequences agree by induction. This condition is a set-theoretic formula in the nine operators and k.

Each Tξ is linear. Inductively the constraints on w are linear, and r maps their common solution subspace bijectively onto V. Also, f Tξ = Tξ f for every morphism f between these objects, by induction and uniqueness in its codomain.

Products satisfy the requirement coordinatewise. A kernel contains Tξ(x) for each of its vectors x by naturality and Tξ(0)=0. Restricting all operations to the kernel thus gives existence there, and uniqueness follows from the containing object, by induction. For a directed union of objects of D along submodule inclusions, first define Tξ(x) using any stage containing x. Naturality makes this well defined and gives a solution. For uniqueness, any competing solution w belongs to a common stage with x. Each earlier Tζ(w) can be computed there. Injectivity of that stage into the union implies that all the equations already hold there. Its uniqueness gives the result. This argument uses directedness only to put two vectors in one stage.

## Modules with arbitrarily many independent images of one vector

Assume the ordinal labels have the initial-segment distinction proved above. Fix an infinite cardinal γ. Form the set of letters

    aξ = (n(ξ), C⁰(ξ) ∩ γ, C¹(ξ) ∩ γ)       (ξ any ordinal).

The letters form a definable subset of {0,…,4} × P(γ)². If ζ<γ its letter differs from the letter of every other index, since the difference at the smaller index survives truncation. Call these letters active, and call ζ the index of the active letter aζ.

Let Vγ be the free vector space on finite words in the letters, including the empty word e. Define r by deleting the first letter and sending e to zero. Let cᵢ project onto the span of nonempty words starting in color i. Both H and Bⱼ vanish on words of length less than two. On a word a b u with first letters a,b and remaining word u, H returns b u if a is active and zero otherwise. Bⱼ returns b u if a is active and its index belongs to the j-th subset of b, and zero otherwise. Extend linearly.

**Lemma.** Vγ belongs to D. On this space Tξ prepends the letter aξ.

Indeed, suppose the description holds through all ζ<ξ. The color condition selects the words with the prescribed initial color. On these words H Tζ is the identity if ζ<γ and is zero otherwise. For ζ<γ the operator Bⱼ Tζ is the diagonal projection onto words whose first letter has the j-th bit at ζ. For other ζ it is zero. Thus the remaining constraints select the span of words whose first letter has precisely the prescribed bits below min(ξ,γ). If ξ<γ, a letter coming from η≠ξ is excluded by restricting to the smaller of ξ and η and comparing the colors and bits there. If ξ≥γ, the color and bits prescribe the whole truncated triple. In either case the space selected has basis exactly the words beginning with aξ. On that subspace deletion is an isomorphism onto Vγ with inverse given by prepending aξ. This proves the lemma, including uniqueness for arbitrary linear combinations.

In particular the vectors Tζ(e) for ζ<γ are linearly independent, being distinct one-letter words. For any V in D, any vector v in V, and any infinite cardinal γ greater than dim V, there is no morphism V → Vγ carrying v to e. Such a morphism would send the γ vectors Tζ(v) to a linearly independent family.

## Realization over the three-arrow Kronecker algebra

Order the nine operators on V as z₀,…,z₈. Let E(V) have vertex spaces V⁹ and arrow maps I,S,Y. Write eᵢv for v in coordinate i, where 0≤i≤8. Define S by eᵢv ↦ eᵢ₊₁v for i<8 and e₈v ↦ 0. Define Y by eᵢv ↦ eᵢ₋₁v for i>0 and

    Y(e₀v) = ∑ⱼ eⱼ zⱼ(v).

A morphism between two encoded representations has the same linear map at the two vertices because it commutes with I. The operators p=Y⁸S⁸ and t=Y(I−p) are the projection onto coordinate zero and the backward shift killing that coordinate, respectively. Hence Sⁱ p tʲ are all the matrix units. A morphism commutes with these expressions, so it is diagonal with a common linear map f on every coordinate. Its commutation with Y on coordinate zero is precisely commutation of f with the nine given operators. Conversely each such f gives a morphism. Thus E is fully faithful.

Let C be the full subcategory of modules isomorphic to E(V) for V in D. This definition is uniform in k. It is closed under products because nine copies commute with arbitrary products. By fullness and the diagonal description it is closed under kernels. Every directed system of inclusions in C transports, after choosing isomorphisms at its set of stages, to a directed system of injections of nine-operator spaces in D. Its colimit is in D by the union argument above, and taking nine copies and forming the three arrow maps commutes with this colimit. Thus C is closed under directed unions in Mod A.

A map P → E(V) amounts to a vector (v₀,…,v₈) at vertex 1. Choose an infinite γ>dim V and consider the map P → E(Vγ) selecting e₀e. Any factorization through the proposed map to E(V) gives a nine-operator morphism V → Vγ taking v₀ to e. The lemma rules this out. This proves part 2.

Part 1 follows directly from Theorem 6.22 because Mod A is locally presentable and the stated product and kernel closures give closure under all small limits. It applies in particular to the C defined above, whose closure proof was independent of any distinction among the ordinal labels. For the consistency of the negative hypothesis relative to ZFC, pass to L in a model of ZFC. If L has a first uncountable strongly inaccessible κ, use its initial segment Lκ, a model of ZFC+V=L with no such cardinal. Otherwise L itself satisfies the hypothesis. This proves the relative independence assertions.

## Canonical implications

LPAC Problem 4 has a relatively independent instance in the module category of the three-arrow Kronecker algebra over F₂, with failure of ordinary left approximation already at its source projective of dimension vector (1,3).
