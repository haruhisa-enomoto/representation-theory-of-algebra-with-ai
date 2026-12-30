# A nonsplit product cancels the source cone and descends through its ordinary cokernel

Date: 2026-11-18T12:32:43+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

A 971-dimensional ordinary algebra over ℚ has a nonsplit coefficient extension whose connecting map cancels an entire source comparison. The right primitive at the auxiliary vertex has injective dimension eight. In the opposite comparison a fourth self-extension survives, and the left primitive at that same vertex has infinite injective dimension. Every original right primitive remains infinite. The obstruction descends to the ordinary cokernel of the product.

## Injective products and the two regular dimensions

Let Γ be a finite-dimensional algebra of finite global dimension over k. Fix a short exact sequence of finite Γ-bimodules

    0 → Y=M⊗ₖD T → H → K → 0,

where M,T are left modules and D is field duality. Use the [auxiliary three-source algebra](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) with old base Γ×k_g, old ideal H only over Γ, and attachments M,T,k_g. The first product is the indicated inclusion and the other two are zero. Write R for this ordinary algebra and A=Γ⋉K. Put Q=K⊗_Γ^L−. By tensor–Hom adjunction the extension gives a map d:QT→M[1]. Write V=cone(d). On the opposite side take the same extension of opposite bimodules, interchange the two dual arms and denote the corresponding objects by Q',d',V'. Then

    id(R_R)<∞  iff  id(A_A)<∞ and QⁿV eventually vanishes,
    id(_R R)<∞ iff  id(_A A)<∞ and Q'ⁿV' eventually vanishes.

If A has finite regular dimension on both sides, the two extra conditions are equivalent. Thus no choice of the nonsplit extension in this class can give the first regular asymmetry over a base A with symmetric regular finiteness.

For the right comparison use B_* on Γ,f₀,f₁, and let G be its internal tensor as in the auxiliary three-source calculation. For a complex W on B_* set

    P(Z)=G(iZ),           Q₀(W)=cone(M⊗ₖ W₀ → W_Γ).

Thus Q₀ first restricts away from f₁. The coefficient identity gives Q₀P(Z)=QZ. One also has G(B_* f₀)=0, G(B_* f₁)=S₀ and Q₀G S₁=V. The scalar trace at f₀ composed with the projection of QT from the cone of the inclusion is exactly d, up to the triangle sign. Every internal tensor has zero f₁ component. Thus on a complex supported at Γ,f₀ its next internal tensor is P Q₀, by the triangle removing B_*f₀.

The g regular cone is the projective at f₂. Its next tensor is S₁. Excursions from B_* are supported at f₂ and terminate at once, since the old g row of the ideal is zero. The condition for this cone is eventual vanishing of QⁿV, since G² S₁=P(V). Once that condition holds, removing the f₁ quotient S₁⊗W₁ from any W before applying Q₀G only changes that result by a complex killed by sufficiently many Q powers. On the remaining restriction, Q₀G equals Q Q₀. It follows that eventual internal tensor vanishing on W is equivalent to eventual Q-vanishing of Q₀W. The full powers have the same eventual test on a B_* input, since a nonzero excursion can only be its last step.

For an original primitive a, write Z=D(e_aK), H_a=D(e_aH), I_a=D(e_aΓ) and M_a=e_aM. The B_* part W_a of its regular cone becomes under Q₀

    cone(Q H_a → cone(M⊗D M_a → I_a)).

The map is the projected regular evaluation. Compare the triangle obtained from 0→Z→H_a→T⊗D M_a→0 by applying Q with the triangle I_a→cone(M⊗D M_a→I_a)→M[1]⊗D M_a. On the first terms the comparison is the old evaluation QZ→I_a. Indeed Z annihilates Y, so the field evaluation restricts to zero and the H-evaluation factors through K. On the third terms the comparison is d⊗id_{D M_a}. To see this directly, write Q H_a as the cone of Y⊗^L H_a→H⊗^L H_a. The projection to M[1]⊗D M_a first takes its shifted Y term and then uses D T⊗^L H_a→D M_a. This last map factors through D T⊗^L T⊗D M_a by the defining product and evaluates the first two factors. After passage to H_a/Z this is exactly the adjoint connecting map. These maps give a morphism of the two triangles, or equivalently arise by taking cones of the evaluation square on projective models. The triangle of comparison cones has terms

    cone(QZ→I_a) → Q₀ W_a → V⊗D M_a.

Thus when QⁿV dies, the regular test at a agrees at large depth with that of a in A. The f₂ contribution outside B_* has finite orbit. All three source projectives are injective. This proves the right equivalence. Opposite multiplication transposes the extension and reverses the three-cycle. Numbering it in reverse order gives exactly the same proof for the left equivalence.

To compare the two extra conditions when A is Gorenstein, realize d as an actual action on a bounded graded A-complex N. In internal degree zero put a finite projective Γ-resolution of T, and in internal degree one a finite injective Γ-resolution of M shifted by one. Represent d by a chain map from K tensored with the first resolution to the second. Let K act by that map and by zero on internal degree one. The [graded projective dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md) says N is perfect over A exactly when QⁿV eventually vanishes. Forgetting the grading preserves and detects perfection here: minimal graded projective resolutions are minimal after forgetting the grading because rad A=rad Γ⊕K is homogeneous.

Field-dualize N, reverse its two internal degrees and shift cohomologically by one. Its action is precisely d' up to sign. Both actions are the two adjoints of the same pairing D M⊗_Γ^L K⊗_Γ^L T→k[1], or one can transpose the displayed chain map of resolutions. Thus the second condition is perfection of D N over Aᵒᵖ. When A has both regular bounds, the bounded complexes of finite injective dimension coincide with the perfect complexes, because projectives have finite injective resolutions and injectives have finite projective resolutions. This proves equivalence of the two conditions in that case.

## Canceling the whole comparison in dimension 971

Take the [corrected five-vertex coefficient](2026-11-18-122937-unbounded-left-projective-dimensions-and-a-uniform-finite-right-bound-for-lie-modules.md) K=J⊕(L⁺⊗D L⁺), where L=N(k,0), L⁺=N(k,2), and QL=0. The simple P₀ at vertex zero is projective and embeds as the bottom of L. Put T=L/P₀ and M=K e₀. Tensoring the quotient sequence gives QT≅M[1]. Choose the extension of K by M⊗D T whose tensor–Hom adjoint is this isomorphism. Indeed Ext¹_{Γᵉ}(K,M⊗D T) identifies with Hom_{D(Γ)}(QT,M[1]) by resolving the tensor arguments over the field. Its nonzero identity class has an ordinary nonsplit representative H. Thus V=0. Here dim T=15 and dim M=20, since dim J e₀=4 and (L⁺)₀ has dimension one. The total dimension is 81+(512+300)+6+2(20+15+1)=971. The nine-vertex algebra is connected.

The finite individual dimension can be read from the tensors. Put E_T=cone(D T⊗_Γ^L T→k). Since Q₀G S₁=0, the triangle removing B_*f₀ identifies G S₁ with B_*f₀⊗E_T. The extra f₂ factor of FS₁ is S₂⊗(D M⊗_Γ^L T)[1]. Consequently

    F²S₁=S₂⊗E_T,                  F³S₁=0.

The largest shift in E_T is four. In fact Ext⁴_Γ(T,T)=Ext⁴_Γ(L,T)=D Hom_Γ(T,L)=0. Every endomorphism of L is a scalar, and an endomorphism factoring through T kills the nonzero bottom P₀. Likewise Ext³(T,T)=Ext³(L,T)=Ext³(L,L)=k. For the middle equality use Ext³(L,P₀)=0 and the isomorphism Ext⁴(L,P₀)→Ext⁴(L,L), dual to restriction Hom(L,L)→Hom(P₀,L). These are consequences of the [four-degree duality](2026-11-18-111036-nonsplit-point-coefficients-and-the-reflected-resolution-chain.md). The last equality is the third cohomology of sl₂⊕k with trivial coefficient, by its exterior cochain complex.

One has pd_B S₁=5 since pd_Γ T=4 by the quotient sequence, and pd_B S₂=1. The f₂ part of FS₁ has shifts at most five by the global dimension bound on Γ. Thus pd_B FS₁≤6 and pd_B F²S₁=5. The inflated dimension formula yields pd_R S₁=7, attained at its second tensor. The right regular cone of g is Bf₂ and its first tensor is S₁, giving id(gR)=8.

For the left primitive use the reflected opposite. Its middle attachment is the reflected dual of M and contains L as a direct summand, since M contains L⁺. Here Q' has coefficient J⊕(L⊗D L). Applied to that middle attachment, Q' contains L[4] by Ext⁴(L,L)=k. Its map to the reflected dual of T shifted by one is zero in negative Ext degree. Therefore V' contains L[5]. Every ordinary tensor power of L⊗D L on L is nonzero, so the left primitive at g has infinite injective dimension.

All five original right regular cones have infinite orbits. Here V=0 identifies their projected cones with the old cones themselves, and the [positive self-extension of L⁺](2026-11-18-123050-removing-the-auxiliary-arrow-and-descending-both-regular-finiteness-tests.md) splits from every old cone and survives every Q power. The nonsplit choice has canceled the entire auxiliary comparison while preserving the original five obstructions.

## Canonical implications

An isomorphism on the complete auxiliary comparison can be engineered using a quotient of a killed module by a projective. The opposite comparison in this example has an infinite orbit. When the old g row vanishes and the first product is injective, the five original right tests descend to those of the ordinary cokernel whenever the auxiliary test is finite. Varying the extension class alone cannot remove an infinity in that cokernel.
