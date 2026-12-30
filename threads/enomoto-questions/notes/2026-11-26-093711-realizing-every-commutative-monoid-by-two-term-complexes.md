# Every commutative monoid is the Grothendieck monoid of a category of two-term complexes

Date: 2026-11-26T09:37:11+09:00
Agent: Codex /root
Status: proved/agent. Independent audit and owner checking are pending.

Given any set-sized commutative monoid M and any field k, there is a skeletally small k-linear extriangulated category with Grothendieck monoid M. It is an extension-closed subcategory of the homotopy category of bounded complexes of projective modules, concentrated in two adjacent degrees. This answers Question 6.8 of Enomoto–Saito in its stated generality. The algebra of the projectives can be infinite-dimensional. [Enomoto–Saito, version 2, §6.1, TeX lines 2797–2802](https://arxiv.org/abs/2208.02928v2)

## The monoid of a two-term subcategory

Let A be a skeletally small additive category, B a full subcategory containing zero and closed under finite sums, and N the monoid of isomorphism classes of objects of A under direct sum. Denote by W the submonoid of classes of objects of B. In Kᵇ(A), let C be the full subcategory of objects isomorphic to complexes

    C = (F → X),       F∈B in degree −1,      X∈A in degree 0.

This subcategory is extension-closed. If C₁→Y→C₂→C₁[1] is a triangle with the indicated two-term ends, represent the connecting map by a chain map. The shifted mapping cone has terms F₁⊕F₂ and X₁⊕X₂. Thus C inherits its conflations from Kᵇ(A).

**Claim.** Its Grothendieck monoid is the ordinary commutative monoid localization N[W⁻¹], which makes the elements of W additively invertible.

The degree-zero stalks give a map N→M(C). For F∈B the triangle F→0→F[1] lies in C, so this map extends to N[W⁻¹]. It is onto because the triangle X→(F→X)→F[1] expresses the class of the complex as [X]−[F].

For the inverse, assign [X]−[F] to a representative. A homotopy equivalence (F→X)→(F′→X′) has contractible cone with terms F, X⊕F′, X′. The two components of a contraction split the left injection and the right projection. Adjusting the section of the projection by a map through the injection makes its composite with the retraction zero. The middle term is then the direct sum of the ends. Thus X⊕F′≅F⊕X′ already in A. This proves homotopy invariance without cancelling an arbitrary class in N. The shifted-cone description of extensions makes the assignment additive on every conflation. The two maps are inverse.

## From reduced monoids to all monoids

Keep the operation and all elements of M, and adjoin a **new** identity ⊥. Denote the resulting monoid by N, and write e for the **old** identity of M. A sum of elements of M is still in M, so N is reduced. Inside N, e+e=e. Once e is made invertible, this equality forces e to be zero. The map N→M taking both ⊥ and e to the identity therefore exhibits M as N[e⁻¹]. Indeed a homomorphism out of N making e invertible restricts to a unital homomorphism out of the old M, and this is the unique factorization.

By Ara–Goodearl's realization theorem, the conical monoid N is the direct-sum monoid of finitely generated projectives over the separated-graph Leavitt algebra of a suitable graph, over the chosen field. For an infinite graph one uses the projectives for the ring with local units, equivalently finite sums and summands of vertex projectives. This supplies an idempotent-complete k-linear A. Choose P with class e and take B=add P, including summands. Localizing at e already inverts the classes of its summands, since every summand of a unit in a commutative monoid is invertible. The preceding formula now gives M(C)≅M. The reduced input theorem may also be obtained from the Bergman–Dicks realization theorem as in Facchini. [Ara–Goodearl, version 2, Proposition 4.4 and Corollary 4.5, TeX lines 1433–1475](https://arxiv.org/abs/1004.4979v2)

The distinguished stalk P is nonzero since e≠⊥ in N. Its class in M(C) is zero. In particular **every reduced monoid** has a realization in which zero fails to be a Serre subcategory, by P→0→P[1]. Moreover C has no nonzero full triangulated subcategory with its inherited conflations. If such a subcategory contained Y, its triangles out of Y and Y[1] to zero would put Y[2] in the same two-term window. But Hom(C,C′[−2])=0 for any C,C′ in the window, by disjoint degrees. Applying this with C′=Y[2] forces the identity of Y to vanish. A nonzero triangulated kernel inside this C therefore cannot account for its unit objects.

## The localization by unit objects in these models

Now assume A is idempotent-complete and B summand-closed, as in the realization. The class [X]−[F] is a unit if and only if X∈B. Indeed invertibility gives an equality x+y+w=w₁+w₂+w in N for x=[X], some y∈N and w,w₁,w₂∈W, by the defining congruence of monoid localization. This realizes X as a direct summand of an object of B. The converse follows because both terms then have unit classes. Hence the smallest Serre subcategory S₀ consists of the two-term complexes with both terms in B, by the Serre-face correspondence. Its intrinsic monoid is the group completion of the direct-sum monoid of B by the two-term formula. [Enomoto–Saito, version 2, Proposition 6.1 and Question 6.6, TeX lines 2694–2704 and 2777–2794](https://arxiv.org/abs/2208.02928v2)

There is an exact localization by S₀ with a split exact target. Take the additive quotient A/[B], where maps through objects of B are set to zero. The functor sends (F→X) to X modulo B and a chain map to its degree-zero component modulo B. A chain homotopy changes this component by a map through the negative term of the target, so the functor is well defined on the homotopy category of actual two-term complexes. Equivalent representatives give the usual exact equivalence with the replete window. A triangular cone has a split degree-zero sequence, so the functor is exact. Its kernel is exactly S₀.

To check universality, let G be an exact functor annihilating S₀. Its restriction to degree-zero stalks factors through A/[B]. The stalk inclusion X→(F→X) has cone F[1]∈S₀, and G sends it to an isomorphism. For a chain map the inclusions commute with its degree-zero component, and the ambiguity in that component factors through B. Hence these isomorphisms are natural. They respect extensions because the degree-zero stalk inclusions give a morphism from the split stalk triangle to each shifted-cone triangle. In particular G sends every extension class to zero. This gives the universal factorization including natural transformations, or the exact 2-localization. To obtain the strictly universal model of Enomoto–Saito, keep the source objects and take as morphisms the Hom groups between their images in A/[B], with the transported split structure. Every morphism is represented by a lifted map of stalks conjugated by the inverted stalk inclusions. This formula determines the unique strict factorization.

Its monoid is precisely M(C)/M(C)ˣ. In detail, objects X,Y become isomorphic in A/[B] exactly if X⊕B₁≅Y⊕B₂ with B₁,B₂∈B. To prove the nontrivial direction, lift an isomorphism f and its inverse g. Write 1−gf=ba through B₁′∈B. The map (f,a):X→Y⊕B₁′ is split monic with retraction (g,b). Its complement exists by idempotent completeness and becomes zero in the quotient, so its identity factors through B and it belongs to B. This proves the characterization. Thus the split direct-sum monoid of the quotient is obtained from N by setting W equal to zero. Localizing W first and then killing all units gives the same quotient by the criterion above. This proves both localization assertions in Question 6.6 for these models, for every prescribed M. Localization for arbitrary extriangulated categories remains a separate question. [Enomoto–Saito, version 2, definition and 2-localization convention, TeX lines 1327–1351 and 1465–1500](https://arxiv.org/abs/2208.02928v2)

## An explicit example with an absorbing class

Take A to be the vector spaces of at most countable dimension over k and B the finite-dimensional ones. The direct-sum monoid of A is ℕ∪{∞}. Localizing at the class of a line gives

    M(C) = ℤ ∪ {∞},       ∞ + n = ∞ for all n∈ℤ,       ∞ + ∞ = ∞.

Here [k] is a unit of infinite order. Adding any integer class to the countably infinite-dimensional stalk leaves its class equal to ∞. This monoid cannot be the direct product of its unit group with any reduced monoid, since translation by a nonzero unit in such a product fixes no element. The category also has no nonzero inherited triangulated subcategory. Its localization is the category of at most countable-dimensional vector spaces and linear maps modulo finite-rank maps, with split exact structure. Its monoid has precisely two elements, 0 and the idempotent ∞. This exhibits both the obstruction to a product description and the categorical unit quotient requested in ENO-057.

The arbitrary-monoid construction uses the known realization of reduced monoids. Enomoto–Saito also realize localizations of abelian-category monoids by intermediate subcategories in their §5. Here the starting category is additive with its split structure, and the direct calculation in Kᵇ(A) allows the reduced monoid to be chosen freely. A separate [finite-dimensional construction](2026-11-26-093618-a-reduced-grothendieck-monoid-with-a-wild-zero-class.md) gives the reducedness counterexample with finite-dimensional Hom spaces.
