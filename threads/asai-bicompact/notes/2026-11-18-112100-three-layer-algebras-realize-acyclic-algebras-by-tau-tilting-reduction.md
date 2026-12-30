# Three-layer algebras realize acyclic algebras by τ-tilting reduction

Date: 2026-11-18T11:21:00+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over any fixed field k, every basic finite-dimensional algebra A with acyclic quiver is obtained, up to equivalence of module categories, by successive τ-tilting reductions of an algebra B whose quiver has three layers and no oriented path of length three. The number of simple classes of B is three times that of A. Thus Asai over k for all acyclic quivers is equivalent to Asai for acyclic quivers of height at most two, where height counts arrows. It is also equivalent to the simultaneous regular-module test at height at most four. Over an algebraically closed field the same restricted test is equivalent to Asai for the class of positively graded algebras with split semisimple degree zero.

## The algebra and the module category to be recovered

Number the primitive vertices of A in a topological order, so that eⱼ rad(A)eᵢ≠0 implies j<i. Each eᵢAeᵢ is a division algebra, and S=∏eᵢAeᵢ is a semisimple subalgebra with A=S⊕rad A as S-bimodules. These assertions follow by the radical filtration and the directed quiver. They do not need a separability hypothesis. Take the following subalgebra of the matrix algebra over A, with multiplication induced by A:

        ⎛ S   A   A ⎞
    B = ⎜ 0   S   A ⎟ .
        ⎝ 0   0   S ⎠

Number the layers 0,1,2. The diagonal blocks are semisimple, and multiplication of the two consecutive A-blocks is onto the last A-block. The quiver therefore has arrows between adjacent layers only and has height at most two. Write u₀ᵢ and u₁ᵢ for the copies of eᵢ in the blocks (0,1) and (1,2). Let C be the full subcategory of right B-modules on which multiplication by each uₗᵢ is bijective between the indicated components.

C is equivalent to mod A with its ordinary exact sequences. Identify the three S-module rows of X using their bijective unit maps. For a∈A, its actions from row 0 to row 1 and from row 1 to row 2 then agree. Before the identifications, following the first a by the second unit and following the first unit by the second a are both the action of a in the (0,2)-block. The product relation consequently makes the common action a unital right A-module action. Conversely putting an A-module in all three rows with these actions and identity unit maps defines an object of C. Morphisms and exact sequences correspond componentwise.

## An ordered sequence of reductions

Let Pₗᵢ be the projective at the copy of vertex i in layer l. Multiplication by uₗᵢ defines a monomorphism Pₗ₊₁,ᵢ→Pₗᵢ. For l=0 its component in layer 1 includes eᵢS into eᵢA and its component in layer 2 is the identity on eᵢA. For l=1 the only source component is the inclusion eᵢS→eᵢA in layer 2. Call the cokernel Lₗᵢ. Its two nonzero possible rows are eᵢS in layer l and eᵢ rad A in layer l+1. The unit from its first row to its second acts by zero. For every B-module X the kernel and cokernel of the unit map Xₗᵢ→Xₗ₊₁,ᵢ are precisely Hom(Lₗᵢ,X) and Ext¹(Lₗᵢ,X).

Order the constraints by increasing vertex i, with L₁ᵢ preceding L₀ᵢ at each vertex. Each Lₗᵢ has projective dimension at most one and zero self-Ext¹, since its component in position (l+1,i) is eᵢ rad(A)eᵢ=0. If Lₐ precedes Lᵦ, then

    Hom_B(Lₐ,Lᵦ) = Ext¹_B(Lₐ,Lᵦ) = 0.                            (1)

For an earlier vertex i and later vertex j, the two components of Lᵦ at i are zero: eⱼSeᵢ=0=eⱼ rad(A)eᵢ. For the ordering at a single vertex, the degree-one-to-two unit tested by L₁ᵢ has zero source and target on L₀ᵢ, by the same diagonal radical vanishing. This proves (1).

After the preceding reductions the module category is a full, wide, extension-closed subcategory D of mod B. Inductively (1) places each remaining L in D. Its self-Ext¹ is still zero, and its projective dimension in D is at most one. For the last assertion, for objects in a full extension-closed wide subcategory the natural map from intrinsic Ext² to ambient Ext² is injective. Indeed a two-extension splits as a splice through the middle image K, and vanishing of the ambient class lifts the extension of K to an extension of the preceding middle object. That lifted extension belongs to the subcategory by extension closure. Its pullback gives the original extension of K inside the subcategory, proving intrinsic vanishing. Applying this with source L and using pd_B L≤1 proves the asserted dimension bound.

Consequently L is τ-rigid in D, which is a finite-dimensional module category at every step by Jasso reduction. Its next reduction is precisely the simultaneous vanishing of Hom(L,X) and Ext¹(L,X) there, using the projective-dimension-one transpose formula. These groups agree with the ambient ones for X∈D. This establishes the induction, including membership of all subsequent L, and the final category is C. The description uses successive individual τ-rigid modules; the ordered Hom and extension vanishings are exactly the ones needed for the successive perpendicular categories. [Jasso, Reduction of τ-tilting modules and torsion pairs](https://arxiv.org/abs/1302.2709v4)

## Consequences for the conjecture

A bicompact counterexample in mod A lifts back through each reduction to a bicompact counterexample in mod B by the interval correspondence. This proves that it suffices to consider the three-layer algebras displayed above when testing all algebras with acyclic quiver over k. The converse follows from inclusion of that class. The height-four regular-module formulation now follows by the exact height comparison at h=2. Over an algebraically closed field, the established finite graded-window theorem identifies the acyclic assertion with Asai for positively graded algebras having split semisimple degree zero. [Bicompactness under τ-tilting reduction](../CLAIMS.md#8-tau-tilting-reduction-preserves-bicompact-counterexamples) [The height comparison](2026-11-18-111910-simultaneous-vertex-deletion-and-acyclic-quiver-height.md#the-interior-quotient-and-the-shift-of-two-in-quiver-height) [Finite graded windows](../CLAIMS.md#17-positive-gradings-reduce-asai-to-finite-acyclic-windows)

The proof uses acyclicity of the input in (1). For example, with A=k[ε]/(ε²) and S=k the same matrix construction has Ext¹(Lₗ₁,Lₗ₁)≅k for each layer l. The unit constraints still recover mod A as an exact subcategory, but the individual reduction used here requires zero self-Ext¹. This distinction also applies to the full quasi-hereditary test, whose quiver can have oriented cycles.
