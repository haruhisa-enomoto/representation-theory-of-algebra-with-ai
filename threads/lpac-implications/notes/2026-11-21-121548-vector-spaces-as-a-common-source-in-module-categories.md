# Vector spaces as a common source in module categories

Date: 2026-11-21T12:15:48+09:00
Agent: Codex
Status: proved/agent for the representation-type criterion and the calculation of accessibility ranks below. Independent verification and historical priority for these formulations are pending.

## Problem 14

Adámek and Rosický ask for a large accessible category T admitting a faithful accessible functor to each accessible category K. “Large” means that the isomorphism classes form a proper class. Faithfulness means injectivity on each Hom set. An accessible functor preserves κ-directed colimits for some regular cardinal κ at which its source and target are accessible. A κ-directed poset has an upper bound for each family of fewer than κ indices.

The printed question omits “large” from the target, but the following comment requires it. If small targets are included, the empty category itself rules out T. Even the terminal category would force T to be thin, and an accessible thin category is essentially small. Indeed, a small set of presentable generators distinguishes its objects up to isomorphism by recording which generators have a map to the object. Makkai and Paré's finitely accessible case, proved by Rosický, takes T to be the linear orders and their order embeddings. [LPAC, p. 297](https://doi.org/10.1017/CBO9780511600579.011) · [Rosický, Theorem 3.1](https://tac.mta.ca/tac/volumes/36/10/36-10.pdf)

For large targets of arbitrary accessibility rank, Hirata's AI-generated notebook claims relative independence, with a negative answer in V=L and a positive answer in the presence of an extendible cardinal. It reports that the general arguments are awaiting human verification. The module results below use ZFC. [Hirata, Problem 14 at the inspected revision](https://github.com/kengohirata/LPAC-Open-Problems/blob/1956b6797ce592bca2a19c8272027c94cccec563/No.14/README.md)

If the targets still include all large accessible categories, no nonzero additive category can serve as T. The category of sets and injections is large and finitely accessible. A functor to it takes any idempotent to an idempotent injection, hence to an identity. It therefore identifies zero and the identity on every object of an additive source.

For nonzero module categories over a fixed field k, the category Vectₖ of all vector spaces is a common source. For a nonzero A-module M the functor V ↦ M ⊗ₖ V is faithful, k-linear, exact, and preserves all colimits in Mod A. For every full, isomorphism-closed subcategory C containing the sums of arbitrarily many copies of M, the same functor lands in C. Every colimit of its image diagrams coming from Vectₖ is still computed in Mod A, since the ambient colimit lies in C. More generally any nonzero k-linear additive category with arbitrary coproducts admits the analogous functor, formed from coproducts of one nonzero object. Matrices with finite columns define its action on maps between vector spaces with bases. A nonzero matrix coefficient acts by a nonzero scalar multiple of the identity on the chosen object, so the functor is faithful.

## A characterization of finite representation type

**Theorem 1.** Let A be a finite-dimensional algebra over any field k. The following are equivalent.

1. A has finite representation type.
2. Every large accessible full additive subcategory C of Mod A admits a faithful accessible k-linear functor from Vectₖ which sends k to a finite-dimensional A-module.
3. Every large accessible full additive subcategory C of Mod A contains a nonzero finite-dimensional module.
4. For every large full additive subcategory C of Mod A closed under summands there is an indecomposable finite-dimensional M such that the direct sum of I copies of M belongs to C for every set I.

All subcategories are understood up to isomorphism. The functor in 2 can be taken to be V ↦ M ⊗ₖ V. If A has infinite representation type the modules with no nonzero finite-dimensional direct summand form a large definable subcategory and give a counterexample to 2 and 3.

**Proof in finite representation type.** Let M₁,…,Mᵣ represent the finite-dimensional indecomposables. The Auslander–Ringel–Tachikawa decomposition theorem says every module is a direct sum of such modules. If the multiplicities of all the Mᵢ occurring in C had cardinal bounds, dimensions of objects of C would be bounded. A set of modules would then represent all their isomorphism classes. Thus some Mᵢ has unbounded multiplicities. For each cardinal ν, a sum of ν copies of this Mᵢ splits off an object of C. This gives 4. [Auslander, Corollary 4.8](https://doi.org/10.1080/00927877409412807)

Every accessible category splits idempotents. If it admits λ-directed colimits, take the diagram on the ordinal λ with a fixed object X at every index and an idempotent e as every strict transition. All its colimit maps agree, and the cocone with every leg e induces a splitting of e. A full accessible subcategory of modules therefore contains the ambient summands of its objects up to isomorphism. This shows 4 ⇒ 2 by the tensor functor above. For 2 ⇒ 3, faithfulness and k-linearity imply that F(k) is nonzero.

**The obstruction in infinite representation type.** For every indecomposable finite-dimensional module M choose a left almost split map uₘ from M to a finite-dimensional Eₘ. For a noninjective M use the first map in its almost split sequence. For an injective M use the quotient by its simple essential socle. Indeed, a monomorphism out of an injective module splits, and a nonmonomorphism out of M kills its socle. [Auslander and Reiten, almost split sequences](https://doi.org/10.1080/00927877508822046)

A module X has no summand isomorphic to M if and only if each map M → X factors through uₘ. A split monomorphism cannot factor through uₘ. Conversely, if f from M to X does not factor, then for every finite-dimensional submodule Y containing f(M) the map from M to Y is a split monomorphism, by the defining property of uₘ. This makes f a pure monomorphism: a finite linear system with constants in M solvable in X is solvable in such a Y and one can compose its solution with a retraction. The finite-dimensional module M is pure-injective. Indeed it is the k-dual of its right module dual, and any k-dual of a right module is pure-injective by tensor–Hom adjunction and exactness of vector space duality. Thus f splits.

Let D be the full subcategory of modules passing every one of these factorization tests. There is a set of tests. Both modules in each test are finitely presented, so the tests are preserved by products and filtered colimits. They pass to pure submodules since the desired factorization is a finite system of linear equations with parameters in the submodule. Thus D is definable. It is accessible directly: fix an uncountable regular λ > |A| + ℵ₀. In X in D each subset of size < λ lies in a pure submodule of size < λ, by repeatedly adjoining solutions to finite systems with constants already chosen. These pure submodules form a λ-directed union, lie in D, and are λ-presentable there since they are λ-presentable in Mod A and D is closed under directed colimits. There are only set many small modules up to isomorphism.

If A has infinite representation type choose a countable sequence X₀,X₁,… of pairwise nonisomorphic finite-dimensional indecomposables. The quotient Q of their product by their direct sum is nonzero and lies in D. In fact it is the directed colimit of the tail products under restriction. A map M → Q from a finite-dimensional indecomposable lifts to a tail product by finite presentability. Shorten the tail to omit any term isomorphic to M. Now each coordinate map factors through uₘ because its indecomposable target is different from M. The coordinate factorizations assemble to one for M → Q. This proves Q belongs to D. As D contains all direct sums of copies of Q, it is large. By its description in terms of summands, its sole finite-dimensional object up to isomorphism is zero. This proves the reverse implication from 3 and completes the theorem.

The definable subcategory D also has the classical description by the complement of the isolated finite-dimensional points in the Ziegler spectrum. The construction by tail products gives an explicit object for any chosen sequence of distinct indecomposables. [Prest, *Definability in Module Theory*, section on the Ziegler spectrum](https://personalpages.manchester.ac.uk/staff/mike.prest/IsfahanSchoolRepAlg.pdf)

**Kronecker example.** In Mod k(1 ⇉ 2), let K = k(t). For each K-vector space W take W at both vertices with arrows the identity and multiplication by t. A morphism between such objects is exactly a K-linear map: it commutes with t and hence with multiplication by every nonzero polynomial and its inverse. Their full subcategory is equivalent to Vect over K, is large and finitely accessible, and every nonzero member has infinite k-dimension. There is still a faithful accessible k-linear functor from Vectₖ given by extending scalars to K. Here the image of k is the generic Kronecker module.

## Accessibility ranks in finite representation type

**Theorem 2.** Suppose A has finite representation type. Let C be any full isomorphism-closed additive subcategory of Mod A closed under direct summands. For each finite-dimensional indecomposable M, write θₘ for the least cardinal ν such that the direct sum of ν copies of M lies outside C, when such a ν exists. For every infinite regular λ the following are equivalent.

1. C is λ-accessible.
2. C admits all λ-directed colimits internally.
3. Each defined θₘ is less than λ.

At each such λ, C is closed under λ-directed colimits computed in Mod A. In particular every such C is accessible. C is large precisely when some θₘ is undefined.

**Proof.** For each M, its allowed multiplicities form a downward closed class of cardinals, closed under finite sums. A missing M has θₘ = 1. For a type that occurs, any defined θₘ is infinite. A module belongs to C exactly when the multiplicity of each summand type is allowed. Necessity follows by splitting off the isotypic sums. Sufficiency follows by taking their finite direct sum, since there are finitely many indecomposable types. This also gives the assertion about largeness.

Assume 3. If an ambient λ-directed colimit of objects of C lies outside C, it has a forbidden summand consisting of θₘ copies of some M. This summand is λ-presentable in Mod A because θₘ < λ and M is finitely presented. Its inclusion factors through a stage. Composing the map from that stage into the colimit with projection to the forbidden summand shows that the summand already splits off that stage. This contradicts summand closure. Furthermore every object of C is a λ-directed union of sums of fewer than λ of its given finite-dimensional summands. Such sums lie in C, are λ-presentable there by ambient colimit closure, and constitute a set up to isomorphism. This gives 1 and hence 2.

For the converse fix M and a defined θ = θₘ ≥ λ. For each subset S of θ of size < λ take the sum of S copies of M, with the standard inclusions. This λ-directed diagram is in C. An internal colimit L would yield maps iⱼ from M to L and pⱼ from L to M, indexed by j < θ, with pⱼiⱼ = 1 and pⱼiₗ = 0 for j ≠ l. Indeed the single-coordinate projections at the stages give compatible maps to M, which belongs to C.

To count the multiplicity of M in L, put E = End(M) and Δ = E/rad E. In the right E-module Hom(M,L), quotient by the maps f such that hf belongs to rad E for every h from L to M. The quotient is a right vector space over Δ whose dimension equals the multiplicity of M in any decomposition of L. To see this, fix a decomposition and project the components at the copies of M modulo rad E. Every map from M into the direct sum has finite support. Any composite from M through a different indecomposable back to M is a nonunit and hence belongs to rad E. Conversely the coordinate projection detects each surviving component. Thus the quotient is a direct sum of copies of Δ indexed by the occurrences of M. The pⱼ show that the classes of the iⱼ are linearly independent over Δ. Consequently L has at least θ copies of M as summands, contrary to the choice of θ. This proves 2 ⇒ 3.

**Example.** For A = k × k and any infinite cardinal θ take all pairs of vector spaces (V,W) with dimₖ W < θ. This is a large accessible full subcategory. Its accessibility ranks are exactly the regular λ > θ. The same fully faithful functor V ↦ (V,0) from Vectₖ works for every θ and preserves all colimits of vector spaces.

## Canonical implications

For Problem 14, all nonzero module categories over k receive a faithful k-linear functor from Vectₖ in ZFC. Requiring a finite-dimensional value at k for all large accessible full additive subcategories of Mod A characterizes finite representation type. In finite representation type the multiplicity bounds also determine precisely the accessibility ranks of every summand-closed full additive subcategory.
