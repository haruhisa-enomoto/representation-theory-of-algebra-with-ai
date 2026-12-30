# The derived quotient after adjoining injectives to a Frobenius endomorphism algebra

Date: 2026-12-05T03:26:26+09:00
Agent: Codex
Status: proved/agent

Let F be a finite-dimensional Frobenius algebra over a field k, with Nakayama autoequivalence ν on its finite left modules. Let G=F⊕M have Ext_F^i(G,G)=0 for i>0, where M is basic with no projective summand. Assume add G is stable under ν. Put H=End_F(G). For Z in add G use the finite right H-modules

    P_Z = Hom_F(G,Z),           I_Z = D Hom_F(Z,G),           D = Hom_k(−,k).

Choose a sum N of distinct indecomposable summands of M. Set R=End_H(H⊕I_N) and take its derived quotient T by the idempotent e belonging to P_F in the old summand H. Then T is proper and connective. If add N is stable under ν, DT is perfect on the right exactly when it is perfect on the left. If add N=add M, both sides are perfect. For symmetric F the first conclusion holds for every choice of marks. The full marking includes the [20,304-dimensional rational example](2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md).

## Morphisms in the quotient

Use the dg category of the remaining labels P_Z (Z a summand of M) and I_Z (Z a summand of N). It represents T up to derived Morita equivalence since the removed summand is contractible. In fact the full corner on the remaining labels gives the same cohomology as the full quotient. For labels X,Y its morphism complex is the cone of composition

    Hom_H(P_F,Y) ⊗ᴸ_{End_H(P_F)} Hom_H(X,P_F) → Hom_H(X,Y).          (1)

This is the idempotent triangle, equivalently the two-sided bar complex of paths through P_F, with the augmentation given by composition. See the [derived-corner calculation](2026-12-02-041144-orthogonality-after-quotienting-by-the-projective-injectives.md). The endomorphism ring in (1) is Fᵒᵖ. On F-projectives V there is a natural isomorphism I_V≅P_(νV), by the finite-projective duality over F. Both functors Z↦P_Z and Z↦I_Z are covariant and fully faithful on add G.

For X=P_Z and Y=I_W the target in (1) is D Hom_F(W,Z). The first factor in its source is νW=D Hom_F(W,F), and the second is Hom_F(Z,F)=D(νZ). The source is therefore D RHom_F(νW,νZ)≅D RHom_F(W,Z). In degree zero the map is the canonical isomorphism. Indeed a functional b on Hom_F(W,F) paired with a:Z→F evaluates g:W→Z as b(ag). This is the dual tensor-Hom isomorphism after applying ν. All other cohomology vanishes by the hypothesis on G. Thus there are no graded morphisms from an old to a new label. Setting those acyclic morphism complexes equal to zero defines a quasi-equivalent triangular dg category.

On the old labels the source of (1) is D RHom_F(W,νZ). It is concentrated in degree zero since νZ∈add G. Write Hom_st for Hom modulo maps through F-projectives and Ω for syzygy over F. Then

    H⁰T(P_Z,P_W) = Hom_st(Z,W),
    H⁻¹T(P_Z,P_W) = Hom_st(Z,ΩW) = D Hom_st(W,νZ).                 (2)

The last equality is stable Serre duality for a Frobenius algebra, whose stable Serre functor is Ων. For the kernel in (2), take an F-projective presentation V₁→V₀→W. Before passing to the cone, the degree-zero tensor is the cokernel of Hom_F(Z,V₁)→Hom_F(Z,V₀). Its map to Hom_F(Z,W) has exactly the displayed kernel because V₁ surjects onto ΩW and all maps through projectives lift through this surjection. The cokernel is Hom_st(Z,W). These descriptions are natural in the stable category and identify both actions of degree-zero maps on degree −1. The new diagonal has the same computation with the labels in add N: under the fully faithful embedding Z↦I_Z, the removed subcategory add(P_F) is the image of add F. Thus (2) holds there with Z,W∈add N. In particular both diagonals are proper.

For the old diagonal put S=End_st(M). Its cohomology has degrees zero and −1, with H⁰=S. Since ν permutes the indecomposable summands of M, choose an isomorphism νM≅M. By (2) the degree −1 bimodule is DS twisted on one side by the resulting automorphism of S. Its product with itself is zero. The resulting graded algebra is Frobenius: evaluation at 1 on the twisted dual is a degree-homogeneous functional whose products on the left and on the right give perfect pairings between degrees zero and −1. An automorphism twist preserves nondegeneracy. Lift this homogeneous functional to a cocycle in the k-dual of the dg diagonal; extending a functional from cohomology to chains over k is always possible. Sending 1 to this cocycle defines a module map from a shift of the regular dg module to the dual. The perfect pairing makes it a quasi-isomorphism. The construction works separately on either side. The new diagonal satisfies the same conclusion whenever add N is ν-stable. An empty diagonal can be omitted.

## The maps between the two diagonals

There is a natural map c_Z:I_Z→P_(νZ). Choose an F-projective presentation V₁→V₀→Z. Applying I gives a right-exact presentation ending in I_Z, by dualizing left exactness of Hom_F(−,G). Its first two terms identify with P_(νV₁)→P_(νV₀). The map of the last projective to P_(νZ) induces c_Z. Lifting maps of presentations proves naturality and independence of the presentation. For every W∈add G the induced map

    Hom_H(P_(νZ),P_W) → Hom_H(I_Z,P_W)

is an isomorphism. Indeed both sides identify with the kernel of Hom_F(νV₀,W)→Hom_F(νV₁,W), namely Hom_F(νZ,W). There is also an isomorphism Hom_H(I_Z,I_W)→Hom_H(I_Z,P_(νW)) induced by c_W. Under the preceding identification this is ν:Hom_F(Z,W)→Hom_F(νZ,νW), by naturality.

These isomorphisms persist on morphism complexes in the derived quotient. For precomposition by c_Z apply the first isomorphism with target P_W and with target P_F to compare the two terms of (1). For postcomposition by c_W use the second isomorphism with source I_Z and with source P_F, which lies in add(I_F). The comparisons work in the full additive dg quotient even when a label used for the comparison has not been selected; within the triangular category one only uses the selected labels. In particular the remaining morphism complexes from a new to an old label are proper by (2). For each new Z the corresponding restriction to all old targets is represented by P_(νZ). For an old target P_W with ν⁻¹W∈add N, restriction to new sources is represented by I_(ν⁻¹W).

If add N is ν-stable, any one-sided failure of dual perfection in this triangular dg category would descend to one of the diagonals, by the [triangular dg dual tests](2026-12-05-030044-local-degree-zero-algebras-and-triangular-components-of-a-proper-dg-algebra.md). Both have duals perfect on both sides. This proves the symmetry assertion. When every nonprojective indecomposable summand of G is marked, all the rows and columns of the crossing bimodule are representable, by the preceding comparisons. The bimodule is then perfect on each side. The same triangular tests imply that both duals of T are perfect.
