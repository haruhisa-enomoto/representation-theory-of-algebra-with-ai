# Restricting generic bricks and their endomorphism centres

Date: 2026-11-28T08:25:02+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let k be any field and A a finite-dimensional k-algebra. A generic brick is an infinite-dimensional module H of finite dimension over its division ring D of ordinary A-endomorphisms.

**Theorem.** A is E-infinite if and only if it has a generic brick H for which D is finite-dimensional over its centre Z and Z is a one-variable function field over k that becomes rational in a finite extension of constants. More precisely, one can choose a finite normal extension L/k, allowing inseparability, and an inclusion Z⊆L(t) such that L(t) splits D, [L(t):Z]≤[L:k], and the compositum LZ is rational over L. When the family is defined over a finite Galois L/k one has LZ=L(t). Equivalently A admits a ring epimorphism to a finite-dimensional central simple algebra over such a function field, with the stated choice of splitting field in the forward construction. For algebraically closed k the construction gives Z=D=k(t).

The proof uses a descent fact about semibricks in categories of arbitrary modules. The ordinary endomorphism ring must be computed after forgetting the function-field action.

## Restriction of a brick with Hom-orthogonal conjugates

Let L/k be finite normal, write A_L=L⊗ₖA and let N be any A_L-brick, possibly infinite-dimensional. Suppose its conjugates by automorphisms of L/k form a semibrick after identifying isomorphic objects. Then the restriction R of N to A is isomorphic to Hᵃ for one ordinary A-brick H and a finite positive integer a. If K=End_(A_L)(N), then E=End_A(R) contains K and has left K-dimension at most [L:k].

To see this, let V consist of the modules with a finite filtration by the distinct conjugates. It is a full abelian length subcategory of Mod A_L, with ambient kernels and cokernels and those conjugates as simple objects. Here is the finite-filtration argument even when the modules themselves have infinite length. A nonzero map from one semibrick member into a filtered object is monic with filtered cokernel. Induct on the target filtration: the map either factors into the previous term, or has an isomorphism as its composite to the last simple factor and splits off. For a map between two filtered objects, start with the first simple submodule of its domain. If its image is zero pass to the quotient domain, otherwise divide both terms by that simple and its image. The kernel and cokernel sequences give the assertion by induction.

Let W be the full subcategory of Mod A of objects X with L⊗ₖX∈V. Faithful exact extension of scalars makes this an abelian length subcategory with ambient kernels and cokernels. For the length bound measure a strict subobject by the V-length after extension. The module L⊗ₖR has a filtration with [L:k] conjugate factors, counting repetitions. Indeed L⊗ₖL as a bimodule has a composition series with successive quotients L having one action twisted by an element of Aut(L/k). Its residue fields are L because the extension is normal, and the total left dimension is [L:k]. Tensor the series with N over the right copy of L. Thus R lies in W.

For any A_L-module T whose restriction belongs to W, the original T lies in V. It is the cokernel on L⊗ₖ Res T of the differences between scalar action on the first tensor factor and the original scalar action on the second. A k-basis of L gives a single map from a finite sum of copies of L⊗ₖ Res T, hence a cokernel in V. Choose a W-simple submodule H of R. The sum of its nonzero scalar multiples λH for λ∈L is a semisimple W-subobject and already equals the sum over a finite k-basis. With its L-action this sum is therefore a V-subobject of the simple N. It must equal N, proving R≅Hᵃ. Simplicity in the full category W implies End_A(H) is a division ring. Finally

    E ≅ Hom_(A_L)(L⊗ₖ R,N)

as left K-spaces. Each conjugate factor in the filtration of the source contributes at most one dimension, by Hom-orthogonality and the brick assumption. This proves the bound.

When K is commutative there is a precise field-degree consequence. Write Z for the centre of E; this is also the centre of End_A(H). The centralizer of L in E is K, and the centralizer of K is exactly K since L⊆K and K is commutative. In particular Z⊆K. Put d=dim_K E≤[L:k]. We explain why E is centrally finite without requiring separability. For any Z-linearly independent u₁,…,u_j∈K, their right multiplications on the left K-space E are linearly independent over K. More generally, there cannot be a nontrivial relation Σ c_i x u_i=0 for all x∈E with coefficients c_i∈E. Choose a relation with the fewest nonzero coefficients. Simplicity of E=M_a(End_A H) permits normalization of one coefficient to 1: choose Σ a_l c₁ b_l=1, substitute b_l x and multiply by a_l before summing. Commuting the normalized coefficients with any y∈E gives a shorter relation by comparing the equations at yx and at x. Hence every normalized coefficient is central, contradicting the independence at x=1. Thus [K:Z]≤d² by the dimension of End_K(E). The centralizer theorem for the now finite-dimensional central simple E gives

    [K:Z] = dim_K E ≤ [L:k],       K splits E and End_A(H).

Indeed K is self-centralizing, so [E:Z]=[K:Z]². [Centralizer theorem](https://stacks.math.columbia.edu/tag/074V) and [splitting criterion](https://stacks.math.columbia.edu/tag/074Z).

## The ordinary generic modules of conjugate rational families

For E-infinite A choose over a finite normal L/k the two-extension construction at a weight from k, as in the [stable transjective descent](2026-11-28-081902-stable-preprojective-images-and-descent-of-kronecker-functors.md). Put K=L(t) and take for N the ordinary A_L-module of its generic regular fibre. It is finite-dimensional over K and geometrically stable with respect to the chosen weight as an A_K-module. The [two-extension functor on arbitrary modules](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) gives End_(A_L)(N)=K for all ordinary maps. Its proof works over L because the scalar endpoint endomorphisms, independent extension classes and injectivity of the pullback matrix can all be checked after field extension. The same conclusions hold for each conjugate.

It remains to check that the different ordinary generic modules are either isomorphic or Hom-orthogonal. Consider two of the conjugate families, with generic modules M_s over L(s) and N_t over L(t). A nonzero ordinary A_L-map implies that

    T = (N_t)ᵛ ⊗_(A_L) M_s

is nonzero, since ordinary Hom into N_t is the L(t)-linear dual of this tensor, with the first dual taken over L(t). It is finite over L(t)⊗_L L(s), as it is a quotient of the tensor over L. At a prime of its support take an algebraic closure Ω of the residue field. By Nakayama the fibre tensor is nonzero. The two finite modules obtained over Ω therefore admit a nonzero map. The two parameters are transcendental over L in Ω; geometric stability holds there, and the weight comes from k for both conjugates. Hence the two finite Ω-modules are isomorphic.

The parameter s can be recovered inside the other field L(t). Write U,Q and ξ₀,ξ₁ for the constant endpoints and extension classes of the first family. Its generic module has one-dimensional Hom from U and to Q, by the choice of open in the two-extension construction. The corresponding Hom spaces for N_t are lines over L(t), since ranks may be checked over Ω. Choose generators. They identify N_t as an extension of Q by U over L(t): their composition is zero and exactness holds by base change to Ω. The projective class of this extension over Ω is [ξ₀+sξ₁], because both endpoint identifications are unique up to scalar. Taking the ratio of the two coordinates in this fixed line shows s∈L(t) inside Ω. Interchanging the two families gives t∈L(s). Thus the two embedded coefficient fields coincide; this also excludes a purely inseparable change of parameter. Over this common field a nonzero map already exists and is an isomorphism, again by base change of finite-module Hom and stability. Transporting along the resulting L-isomorphism of rational function fields gives an ordinary A_L-isomorphism of M_s and N_t. This proves the semibrick hypothesis used above.

## The centre and the ring epimorphism

We obtain R≅Hᵃ and a field Z⊆K=L(t) with K finite over Z. Hence Z is a function field of one variable over k. For example, it contains a transcendental element w, and K is finite over k(w), so Z is finite over k(w) as well. The intermediate field L⊆LZ⊆L(t) is rational by Lüroth's theorem. [Lüroth's theorem](https://arxiv.org/abs/2201.11733). The centre of End_A(H) is Z, and this division algebra is split by K. The module H is infinite-dimensional over k since R is. It is finite-dimensional over its endomorphisms since R is finite-dimensional over K and E acts on R. More precisely, if r=dim_K N, D=End_A(H) and [D:Z]=e², then [K:Z]=ae. Computing dim_Z R first from K and then from Hᵃ gives

    (dim_D H) e = r.

For separable normal L/k the centre has a more explicit description. The ordinary k-linear A-endomorphisms of R split into their σ-semilinear pieces for σ∈Gal(L/k), by the decomposition of L⊗ₖL. Each nonzero piece contains an invertible operator, since the conjugate is then isomorphic to N, and consists of the K-multiples of that operator. Conjugation by such an operator acts on K by an automorphism extending σ. This automorphism is independent of its nonzero representative since K is commutative. The resulting finite group Γ acts faithfully on L, and Z=K^Γ by the description of E and the centralizer of K. In the Galois extension K/K^Γ the subgroup fixing L pointwise is trivial, so LZ=K.

For the ring statement let the image algebra act on H via A→End_D(H), with the side of D chosen by its evaluation action. This is a ring epimorphism. Restriction of modules over End_D(H) gives sums of H, and every A-map between such sums is a matrix over D with finite support in each column. Indeed any nonzero entry on a given copy of H is an invertible ordinary A-endomorphism; evaluating at one nonzero vector forces finiteness of the column. Thus restriction is fully faithful. Conversely the unique simple module of a finite-dimensional central simple target over a one-variable centre restricts along a ring epimorphism to an ordinary generic brick. The [arbitrary-field generic-brick criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md) implies E-infinitude.

This descent concerns a generic family already of finite dimension over its endomorphism field. In the Hom-orthogonal descent lemma with commutative K the same finite-index calculation preserves infinitude of endolength when N has infinite dimension over K. It identifies the field structure available after E-infinitude; obtaining finite endolength from arbitrary brick-infinitude remains the open step.
