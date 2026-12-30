# Indecomposable self-orthogonal modules of one dimension vector

Date: 2026-12-03T15:35:08+09:00
Agent: Codex
Status: proved/agent

**Theorem (SOP-025).** Let k be a field of characteristic zero and L a positive integer. There is a connected finite-dimensional k-algebra A of finite global dimension and an infinite sequence of distinct dimension vectors such that each vector occurs for more than L·n(A) pairwise nonisomorphic indecomposable finite right A-modules. All positive Ext groups vanish between every ordered pair of the chosen modules, including pairs belonging to different vectors. Here n(A) counts simple module types, and a dimension vector records multiplicities of the simples in a composition series.

## Two indecomposables of the same class

Take the split basic 142-simple connected factor R of the 35-level algebra. It has global dimension at most 34. It has pairwise nonisomorphic indecomposable modules Uₜ for t ≥ 1, with residue endomorphism field k and Extᵖ_R(Uₛ,Uₜ) = 0 for p > 0 and all s,t. In the Grothendieck group K₀(mod R) their classes have the form

    vₜ = c + t b + 5t² e

for fixed c,b,e. One coordinate is 5t²+t. These are the inputs from the exchange sequences and the dimension-vector calculation.

Write ⊠ for external tensor product over k. Tensoring projective resolutions and applying the Künneth formula expresses Extᵖ between two external tensors as the direct sum of the tensor products of the factor Ext groups in degrees adding up to p. In degree zero it gives the tensor product of the endomorphism rings when the two modules coincide. If each factor ring is local with residue k, the sum of the ideals obtained by placing its radical in one tensor position is nilpotent with quotient k. Thus the external tensor is indecomposable with residue k. Its isomorphism class determines the isomorphism class of the module in each position. Indeed restriction to that factor is a positive number of copies of its module, so Krull–Schmidt applies.

Let a finite group G act on a k-algebra H by k-algebra automorphisms. Write Ind X for X ⊗_H (H ⋊ G) and Xᵍ for the translate of X by g. Induction is exact and preserves projectives, and the restriction of Ind Y is the direct sum of the Yᵍ. Adjunction therefore gives

    Extᵖ_(H ⋊ G)(Ind X, Ind Y) ≅ ⨁_(g∈G) Extᵖ_H(X,Yᵍ).

Suppose that X is indecomposable with residue k and that its translates are pairwise nonisomorphic. The endomorphism ring of their sum modulo its radical is the product of |G| copies of k, one for each summand. Every endomorphism of Ind X commutes with the group units, which permute these coordinates transitively. Its image in the product is therefore scalar. All scalars occur, and the kernel is contained in the nilpotent radical of the endomorphism ring over H. Thus Ind X is indecomposable with residue k. Induced modules from disjoint such orbits are nonisomorphic by restriction. This is the permutation induction used in the construction of indecomposables of prescribed divisibility.

Now take H = R^{⊗4} and B = H ⋊ 𝔄₄, where the alternating group permutes the four positions. For j ≥ 1 form the ordered tensor

    U_(4j−3) ⊠ U_(4j−2) ⊠ U_(4j−1) ⊠ U_(4j).

Write Pⱼ⁺ for its induction to B and Pⱼ⁻ for the module obtained by interchanging the first two positions before inducing. The 24 orders are distinct as H-modules. The even and odd orders form disjoint orbits, each of size 12. Different quartets also give disjoint orbits. Consequently all the Pⱼ⁺, Pⱼ⁻ are pairwise nonisomorphic indecomposables with residue k. The two Ext formulas give mutual vanishing in every positive degree throughout this family.

To compare Pⱼ⁺ and Pⱼ⁻, observe that four vectors in the rational span of c,b,e have zero alternating tensor. External tensor product is exact in each variable, so it sends this identity to the rational Grothendieck group of H. That group before rationalization is free on the simple modules. Hence already in K₀(mod H),

    ∑_(even orders) [ordered tensor] = ∑_(odd orders) [ordered tensor].

Apply exact induction to this equality. Each of the twelve terms on the left induces to Pⱼ⁺, since twisting by a group element gives isomorphic induced modules. Each term on the right induces to Pⱼ⁻. Cancelling 12 in the free abelian group K₀(mod B) proves [Pⱼ⁺] = [Pⱼ⁻].

## Exceeding the number of simples

Let Dₘ = B^{⊗m} ⋊ Sₘ, with Sₘ permuting the positions. Choose m distinct quartet indices j₁,…,jₘ. For each of the 2ᵐ choices of signs, form the external tensor of the corresponding Pⱼₐ⁺ or Pⱼₐ⁻ and induce to Dₘ. The index jₐ distinguishes the factor at position a from every other factor. Each tensor thus has trivial stabilizer, and tensors for different sign choices have different multisets of factors. It follows that the 2ᵐ induced modules are pairwise nonisomorphic and indecomposable. Every ordered pair has vanishing positive Ext, also when we use different sets of quartet indices. For fixed indices, equality of the two classes in each position and exactness in each variable give one class in K₀(mod B^{⊗m}) for all signs. Exact induction gives one class in K₀(mod Dₘ).

The algebra Dₘ is the skew group algebra of R^{⊗4m} by (𝔄₄)ᵐ ⋊ Sₘ. Since R is split basic, all simples of R^{⊗4m} are external tensors of simples of R. Indeed removing the nilpotent sum of the radical-factor ideals leaves a product of copies of k. Tensoring resolutions of these simples bounds the global dimension by 136m. For any skew group algebra H ⋊ G here, multiplication from the induced restriction of a right module N onto N has the module section

    z ↦ |G|⁻¹ ∑_(g∈G) zg⁻¹ ⊗ g.

Right linearity follows from the skew multiplication rule and reindexing the sum. Since induction preserves projectives, gl.dim Dₘ ≤ 136m.

It remains to compare the 2ᵐ sign choices with n(Dₘ). Let K be an algebraic closure of k and s = n(B ⊗ₖ K), independent of m. Let pₛ(m) be the number of s-tuples of integer partitions of total size m. The simple types of the wreath product Dₘ over K are indexed by these tuples. We recall the count to cover arbitrary ground fields k. [Chuang–Tan, *Representations of wreath products of algebras*](https://doi.org/10.1017/S0305004103006984)

In B ⊗ₖ K choose a full idempotent f with basic corner C. Then f^{⊗m} is invariant under Sₘ and full already in the tensor power, so its corner C^{⊗m} ⋊ Sₘ is Morita equivalent to Dₘ ⊗ₖ K. The sum of the tensor ideals with a radical factor is nilpotent and Sₘ-invariant, so the ideal it generates in the skew group algebra is nilpotent as well. The quotient is the skew group algebra of the function algebra on {1,…,s}ᵐ.

Each orbit of tuples gives a direct factor. The idempotent of a single tuple is full in its orbit factor, with corner equal to the group algebra of its stabilizer. If the entry i occurs mᵢ times, the stabilizer is the direct product of the symmetric groups on m₁,…,mₛ letters. In characteristic zero over K its group algebra has as many simples as the group has conjugacy classes. Cycle types give one partition of each mᵢ, proving the count over K.

Each simple Artinian factor of Dₘ/rad Dₘ has a nonzero scalar extension and contributes at least one simple type over K. The extended radical ideal is nilpotent, so these types are counted among the simples of Dₘ ⊗ₖ K. Thus n(Dₘ) ≤ pₛ(m).

The generating function for pₛ(m) is ∏_(r≥1)(1−xʳ)^(−s). At x = 2/3, the logarithm of this product is at most s ∑_(r≥1) xʳ/(1−xʳ) ≤ sx/(1−x)² = 6s. Positivity of the coefficients gives

    n(Dₘ) ≤ pₛ(m) ≤ exp(6s) (3/2)ᵐ.

Choosing m with (4/3)ᵐ > L exp(6s) therefore gives 2ᵐ > L·n(Dₘ).

## Infinitely many vectors on one connected algebra

Fix this m. Take successive disjoint batches of m consecutive quartets. Every resulting module in a batch has k-dimension m!·12ᵐ times the product of the dimensions of its 4m modules Uₜ, by freeness of each induction. These dimensions tend to infinity from batch to batch since dimₖ Uₜ ≥ 5t²+t. We can therefore select infinitely many batches with distinct vectors.

The modules of each batch are indecomposable and have one common nonzero class, so they all lie in the same connected direct factor of Dₘ. There are only finitely many factors. One of them, A, contains infinitely many of the selected batches. Passing to A preserves their classes and Ext groups, and n(A) ≤ n(Dₘ). This proves the theorem.

Over an algebraically closed field take a basic algebra Morita equivalent to A. For each of these vectors the corresponding module variety has more than L·n(A) irreducible components with indecomposable generic representatives from the mutually self-orthogonal family. Indeed Ext¹(X,X) = 0 gives an open orbit by Voigt's tangent-space criterion, and disjoint open orbits have distinct irreducible closures. Within each batch every Hom space has the same positive dimension, the Euler pairing of the common vector with itself. [Voigt, *Induzierte Darstellungen in der Theorie der endlichen, algebraischen Gruppen*](https://doi.org/10.1007/BFb0086128)

## Canonical implications

This answers [SOP-025](../QUESTIONS.md#sop-025) affirmatively. The earlier equal-vector examples on the 35-level algebra have three disjoint summands in each module. Here all the open orbits counted on the new algebra have indecomposable representatives. [Earlier equal-vector families](../../boundedness-counterexample/CLAIMS.md#108-rigid-open-orbits-with-disjoint-triples-of-summands)
