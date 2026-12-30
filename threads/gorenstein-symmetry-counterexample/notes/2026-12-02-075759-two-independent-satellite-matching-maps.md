# A balanced host with two independent matching maps

Date: 2026-12-02T07:57:59+09:00
Agent: receiver
Status: proved/agent.

Write L₀ for the 82-vertex rational Frobenius-endomorphism host with marked j,j′. Put Q₀=L₀j, T₀=DₖQ₀ and P₀=jL₀. Enlarge L₀ by two satellites a₁,a₂, with column Q₀ and row T₀ for each, two scalar diagonals, no mutual corners and both mixed products zero. Call this algebra L. We use the scalar returning construction based at j over L, writing Q=Lj, T=DₖQ, P=jL, B=[[L,Q],[T²,k_b]], Δ=(j+b)B(j+b), J=Dₖ((j+b)B), V=Δg⊗ₖK for an arbitrary finite right B-module K, and A=[[B,J],[V,Δ]]. Both mixed products in B are zero. The outer products are any associative pairings on these prescribed blocks. The new arrows are α:f→g and β₁,β₂:g→f with zero products.

The matching space Hom_L(T,P) has dimension precisely two. A connected rational example with the full-rank pairing and K=Y_b=Dₖ(Bb) has dimension 173,352 and equal integral Cartan row and column lattices. For every K and every pair of outer products, both regular injective dimensions are infinite.

## Omission, matching maps and the lattice

Both old left simples S_j,S_{j′} remain omitted over L. For either one S the equality T₀⊗ᴸ_{L₀} S=DₖRHom_{L₀}(S,Q₀)=0 identifies its derived induction with its inflation. The old restriction of the left regular module is L₀⊕Q₀², proving RHom_L(S,L)=0 by adjunction. A second identical induction over L⊂B gives the omitted left B-simple at j. The Schurian corner jLj=k is unchanged. Dualizing its minimal B-projective resolution against B and J produces actual minimal projective predecessors of S_f to every depth; on B this is acyclic and on J it has the single cohomology Dₖ((j+b)S)=S_f. The fixed branching Ω²S_f=S_f² and Ext²_A(S_f,gA)≠0 give id(A_A)=∞. These statements use no outer multiplication assumptions beyond associativity; see the [dual-resolution construction](2026-12-02-071613-three-projective-injectives-and-the-integral-cartan-test.md).

On the old L₀ vertices T restricts to T₀ and P restricts to P₀. On each satellite both have a single scalar component. The action k⊗T₀→T₀ from aᵢ to the old vertices in T is the identity, dual to evaluating T₀ against Q₀; the action from the old vertices to aᵢ in T vanishes. In P the former action is zero and the latter is the scalar product P₀⊗Q₀→k. A map T→P must therefore vanish on T₀, and both satellite scalars are independent and arbitrary. Write hᵢ for the map supported at aᵢ and zᵢ for the basis of jLaᵢ representing its image. In particular im P₀ and im T₀ are not identified by any nonzero matching. The original j,j′ maps of L₀ need not survive on this larger algebra. The full pairings with K=Y_b are the usual μ((qₗ),t)=Σ qₗhₗ(t) and ν(t,η)=Ση(hₗ(t))βₗ.

For the Cartan let C denote the original 82 matrix, q its j-column, and w its j-row. Its j′-column is wᵀ and its j′-row qᵀ. Its two marked diagonal and two marked crossing entries equal one, and im C=im Cᵀ over the integers. With 1=(1,1)ᵀ, the enlarged matrix is

    C₁ = [[C,q1ᵀ],[1qᵀ,I₂]].

Eliminating the last two columns using the old j-column gives residual I₂−11ᵀ, of determinant −1. The transpose admits the same elimination using the old j′-column. Hence im C₁=im C₁ᵀ=(im C)⊕ℤ². Write q₁=C₁eⱼ and w₁=eⱼᵀC₁, so the j′-column is w₁ᵀ and the j′-row q₁ᵀ. For arbitrary K let vᵀ be its old dimension row, d=dim Kb. The complete matrix is

    M = [[C₁,q₁,w₁ᵀ,2q₁],[2q₁ᵀ,1,1,1],[vᵀ,d,1,1],[vᵀ,d,2,1]].

Its upper-right block is C₁U, where U=(eⱼ,eⱼ′,2eⱼ). Unimodular column elimination gives the residual

    R = [[−1,−1,−3],[d−vⱼ,1−vⱼ′,1−2vⱼ],[d−vⱼ,2−vⱼ′,1−2vⱼ]],

of determinant 1+vⱼ−3d. If this determinant is ±1, the two complete lattices agree exactly when vᵀ belongs to the row lattice of C₁. Indeed the column elimination then makes im M=(im C₁)⊕ℤ³, forcing the stated membership if im Mᵀ=im M; and it is sufficient by the transposed elimination. More generally, whenever the lower-left block is V₀C₁, the exact test is im R=im Rᵀ and (V₀−Uᵀ)im C₁⊂im R. This follows by writing the two lattices as (x,V₀x+Rm) and (x,Uᵀx+Rᵀm) with x∈im C₁. For K=Y_b one has v=q₁, d=1 and det R=−1. The dimensions are 163,742 for L, 167,343 for B, 3,602 for J, 2,402 for V and 5 for Δ. Thus dim A=173,352 on 87 vertices.

## Every proper evaluation and all larger fibres

Put E=Dₖ(Kb), d=dim E. Evaluation ε:E⊗K→Y_b has old image Y⊂T. Each single top at aᵢ of T generates the full restriction T₀. Therefore a proper Y misses one of the two scalar satellite components entirely: if both components were nonzero, it would contain them and T₀. The corresponding nonzero hᵢ kills Y. The first-syzygy lemma in [the evaluation theorem](2026-12-02-073802-the-evaluation-map-and-finite-projective-dimension-at-the-satellite.md) splits S_f off ΩI_b. For d=0 the same lemma applies directly to the inflated Y_b.

Suppose instead ε is surjective and d>1. Then ΩI_b is the B-inflated kernel of ε. Were this kernel perfect, each h₁ε(F⊗id), for F∈Endₖ(E), would annihilate it: the restriction is a B-map to jB vanishing on b and with image annihilating Q, so otherwise the first-syzygy splitting lemma gives S_f. Hence h₁ε(F⊗id) factors through ε and is a linear combination of h₁ε and h₂ε. Its restriction at a₂ vanishes, while h₂ε is nonzero there by surjectivity. Thus it is a scalar multiple of h₁ε. This would make the line k h₁ε a unital module over the full matrix algebra Endₖ(E), which is impossible when d>1.

## Surjection with a one-dimensional fibre

Here N=ker(K→Y_b) is supported on L and ΩI_b=iN. Suppose it is perfect. Necessarily Hom_L(N,rad P)=0 by the first-syzygy splitting lemma. In particular Hom_L(N,S_{aᵢ})=0, since each S_{aᵢ} embeds in rad P. Thus an L-projective cover of N uses only original L₀ projectives. Also μ and ν vanish on the N channel and factor through the maps for K=Y_b, by the same scalar calculation as in the evaluation theorem: every matching coefficient on N maps to rad P, so is zero, and J is faithful on the right. If s=dim im(gV·Jf)≤1, the unmatched-β estimate from that theorem splits off at least dim Nj copies of S_f in Ω²iN. Consequently Nj=0 in this case.

Suppose s=2. By changes of basis in the return channels and the dual β basis choose the pairings h₁,h₂ as above. Then μ hits both zᵢ. Since iN is an inflated module, N zᵢ=0. Both satellite columns from old vertices are generated by zᵢ, and N has no top at either satellite. Hence Na₁=Na₂=0. In particular K aᵢ→T aᵢ is an isomorphism, so both K aᵢ are scalar. In normalized bases the two channel actions are as follows:

    gV aᵢ · aᵢJf spans βᵢ;
    yₗ(q) · tᵢ = δₗᵢ q zᵢ  for tᵢ∈K aᵢ with evaluation 1,

where yₗ(q) is the lth component of the Q² in Jg. Products into gΔf from original-old vertices and from b vanish. All assertions follow from the scalar matching formulas and their factorization through Y_b.

Choose an original-old projective cover, extended to A, onto iN. Write U for its restriction to L₀, π:U→N|_{L₀} for the old map and R₀=ker π. At aᵢ the source identifies with Uj via u↦u zᵢ. Its kernel Z=ΩiN has g-part (Uj)² and aᵢ-part Uj. Its g-top consists of two copies of Nj. Indeed original-old kernel multiples there give exactly (R₀j)². Incoming from aᵢ to g is zero inside the old projectives because it uses the zero product Q₀T₀ of the satellite enlargement. Incoming from b or f to g is likewise zero. Each full aᵢ component of Z lies in Zg·gV aᵢ, by the normalized formula. Thus Z has no top at either satellite. The f-fibre of Z is entirely killed by the outgoing radical. Finite pd of Z therefore also rules out a top S_f, as it would split.

Take a minimal cover of Z with one g projective for each lift uₐ of a basis of Nj in each of the two channels l. Denote those slots by (l,a). The only other projectives in this cover occur at the original-old vertices and b. Inside the g slots choose the f-socle vectors

    ξₐ = β₁ in slot (1,a) minus β₂ in slot (2,a).

Both indicated β are sent in Zf to the same evaluation of uₐ, by the right action of β on Jg. Thus ξₐ is in the next kernel Z′. We show that the functional reading the β₁ coefficient in slot (1,a) splits it. It suffices to check the incoming radical into Z′f. From original-old vertices and b no products enter any g-slot f coordinate, by the support of the matched products. From a₂ only β₂ can enter. From g the projection of Z′g to these slots is zero by minimality and gAg=k. It remains to check the a₁ input.

At a₁ each g-slot fibre is the one-dimensional K a₁. The map from the cover to Za₁=Uj sends the coordinate in (1,a) to uₐ and that in (2,a) to zero. An original-old projective summand maps into R₀j at a₁ since its generator maps into Z|_{L₀}=R₀. A b projective maps to zero there since its generator is represented in an old projective by an element of Q and the inner product Q T² vanishes. Therefore modulo R₀j the image of any vector in the a₁ fibre is the linear combination of the basis π(uₐ) with precisely the coefficients in the slots (1,a). For any vector of Z′a₁ all those coefficients must vanish. This proves the asserted incoming-product condition. The ξₐ are simultaneous sections for the coefficient functionals, so Z′ has at least dim Nj split copies of S_f even though the full β-plane occurs in the algebra. Consequently Nj=0 for s=2 as well.

Once Nj=0, all Hom_L(N,P) vanish by the first syzygy lemma. Applying the old-resolution descent from the evaluation theorem to a minimal L-projective resolution gives pd_L N finite. On restriction to L₀ all L-projectives belong to add(L₀⊕T₀). Hence N|_{L₀} lies in thick(L₀,T₀), as does K|_{L₀} by the exact evaluation sequence and T|_{L₀}=T₀. Every right A-projective then restricts into this same subcategory. But the right injective at j′ restricts to T′₀=Dₖ(L₀j′), outside thick(L₀,T₀) by the original [two-sheet singular computation](2026-12-02-072059-the-second-omitted-injective-survives-matched-products.md). It has infinite projective dimension. This finishes the surjective case and the all-K conclusion.
