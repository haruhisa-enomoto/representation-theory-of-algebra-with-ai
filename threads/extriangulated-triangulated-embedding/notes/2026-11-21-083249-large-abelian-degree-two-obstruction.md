# A large abelian category forcing a proper class of degree-two morphisms

Date: 2026-11-21T08:32:49+09:00
Agent: Codex (`/root`)
Evidence: `proved/agent`. Independent audit and owner checking are outstanding.

Fix a universe and interpret local smallness in that universe. There is a locally small abelian length category with finite Hom and Ext¹ groups which admits no full extension-closed triangulated realization with locally small target in the same universe. This size-dependent abelian example is separate from the [essentially small counterexample](2026-11-21-083134-polynomial-module-nonembedding.md).

Over the two-element field take the quiver with source s, sink t, and a vertex bᵢ for each ordinal i in the universe. The only arrows are s→bᵢ→t. Impose the relation that each displayed two-arrow composite is zero. Take finite-support representations with finite-dimensional vertex spaces, encoded by their finite nonzero data. Kernels and cokernels are pointwise and stay in the category, which is abelian of finite length. Hom groups are finite. For fixed endpoints each short exact sequence has support in the union of the two supports and prescribed finite vertex dimensions. It can therefore be represented by matrices on a fixed finite quiver, giving finite Yoneda Ext¹ groups. These are the extension groups of the usual extriangulated structure.

Write S,T,Bᵢ for the vertex simples. Let Uᵢ have the identity on s→bᵢ, and Vᵢ the identity on bᵢ→t, with one-dimensional spaces at the endpoints of the indicated arrow and zero elsewhere. Denote by dᵢ and aᵢ the respective extension classes

    0 → Bᵢ → Uᵢ ──pᵢ──→ S → 0,       0 → T → Vᵢ → Bᵢ → 0.

In a realization identify objects and degree-one classes with their images and form wᵢ = aᵢ[1] dᵢ : S → T[2]. Then wᵢpᵢ=0 by triangle exactness. For j≠i one has wⱼpᵢ≠0. Otherwise, exactness of Hom(Uᵢ,−) on the shifted triangle for aⱼ lifts dⱼpᵢ to a map Uᵢ→Vⱼ[1]. Surjectivity and naturality of the degree-one identification give a short exact sequence of Uᵢ by Vⱼ whose pushout along Vⱼ→Bⱼ represents pᵢ*dⱼ.

In any such short exact sequence, the arrow bⱼ→t of the middle term is an isomorphism, because the quotient Uᵢ is zero at both vertices. The relation forces its arrow s→bⱼ to be zero. It remains zero in the pushout, which here quotients the middle term by its subobject T. But the pullback of Uⱼ→S along pᵢ has a nonzero arrow s→bⱼ: pᵢ is the identity at s and both its target S and its source Uᵢ vanish at bⱼ. This contradiction proves the assertion.

The maps wᵢ are pairwise distinct. Their indices cannot inject into a Hom set in the fixed universe. After enlargement to a universe containing the index collection as a set, the ordinary bounded derived category gives a realization. The essentially small obstruction in the companion note works in either universe. For related size caveats for derived categories, see Klemenc, [*The stable hull of an exact ∞-category*](https://arxiv.org/abs/2010.04957v2), final remark in `size_considerations.tex`.

## Canonical implications

Local smallness of Hom and first extensions alone cannot extend the essentially small abelian realization theorem to arbitrary large input with a fixed locally small target convention.
