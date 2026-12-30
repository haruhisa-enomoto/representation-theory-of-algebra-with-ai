# Independent scalar sources over a semibrick

Date: 2026-12-05T17:45:08+09:00
Agent: Codex (equivariant_marks and lead, independently on the sign comparison)
Status: proved/agent, without independent audit or owner check

Let C be a finite-dimensional k-algebra and X₁,…,X_h a split semibrick. Thus End_C(X_l)=k and all cross maps are zero. Attach s independent scalar sources, with arbitrary C-modules U_α as their radicals and no source-to-source arrows. An ordinary module M is a list of source spaces W_α and a map ⊕_α U_α⊗W_α→Y to an old C-module. Consider any finite pairwise nonisomorphic mutually positive-Ext-orthogonal family M₁,…,M_r of indecomposables in which each old part is Y_i=⊕_l X_l^{a_li}. Write a_i for this nonnegative column, w_i for the column (dim W_αi), A=[a_i], W=[w_i] and V=span_Q{a_i}. For every p≥1 put Hᵖ_{uv}=dim Extᵖ_C(X_u,X_v). The size of the family satisfies

    r ≤ rank W + dim {x∈V : xᵀHᵖy=0 for every y∈V and p≥1}.

Indeed the category of all such modules with old part in add(X₁,…,X_h) is equivalent, as an additive category, to the module category of the bipartite hereditary quiver with vertices α and l and dim Hom_C(U_α,X_l) arrows α→l. The assertion follows by writing the old multiplicity spaces explicitly and expanding the source maps in a basis of Hom_C(U_α,X_l). Its inclusion in the ambient module category is exact: a short exact sequence at every quiver vertex stays exact upon tensoring the old multiplicities with X_l and summing. Full faithfulness implies injectivity on Ext¹, since an ambient splitting of an extension in its image gives a splitting there. Thus the induced family is rigid over this hereditary algebra and its combined columns (w_i,a_i) are independent over the rationals. For example apply [integral independence in projective dimension at most two](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md).

The usual projective presentation of a triangular-algebra diagram gives a triangle from RHom(M_i,M_j) to the sum of the vertex RHoms to the RHom from the source image to the old target. The scalar-source functors U_α⊗− are exact. As Extᵖ(M_i,M_j) and Extᵖ⁺¹(M_i,M_j) vanish, this gives an isomorphism in every p≥1,

    Extᵖ_C(Y_i,Y_j) ≅ ⊕_α Hom_k(W_αi, Extᵖ_C(U_α,Y_j)).

In particular AᵀHᵖA=WᵀEᵖ where Eᵖ_{αj}=dim Extᵖ_C(U_α,Y_j). For c in ker W this says (Ac)ᵀHᵖA=0. The map c↦Ac is injective there by the combined independence. Counting dimensions proves the inequality. No finite-global-dimension assumption on C is needed. The dual statement holds for added scalar sinks with the transposed forms.

For the [quadratic sign coefficient](2026-12-05-170206-exponentially-many-quadratic-sign-labels-and-the-rank-of-the-fourth-extensions.md) one has H²=J−I, with J the all-ones matrix. The bound for any self-orthogonal family restricting to its marked additive subcategory is at most s+1. If at least two different old labels occur, it is at most s. Indeed the sum of the multiplicity vectors then has positive square for J−I. This form has one positive direction and all other directions negative; the orthogonal complement of any vector of positive square is therefore negative definite over the reals. Its restriction to the span of the multiplicities is nondegenerate, giving r≤s by the preceding inequality. When only one label occurs, only s+1 vertex coordinates are available for the independent hereditary dimension vectors. This includes the case of no old label. These statements also apply to the cyclic quadratic labels with the same old Ext² table.
