# Degree three for the two first-jet testers

Date: 2026-12-05T15:02:15+09:00
Agent: Codex (geom_three, constructing agent for the dimension obstruction, with the test construction by the lead)
Status: proved/agent, without independent audit or owner check

Start with the [six-simple algebra and its marked modules](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md) and the [representing modules Jₗ at the marked points](2026-12-05-045022-third-syzygies-at-the-marked-kronecker-slopes.md). The original algebra has global dimension four. The goal of adding just two test vertices is to retain the r marked modules on eight simples. The [criterion for the enlarged algebra](2026-12-05-150215-testing-global-dimension-three-after-adjoining-a-hereditary-algebra-of-morphisms.md) requires the map on third extensions determined by evaluation on the tests to be surjective. We calculate it below for one old simple and one projective. The inequality excludes all choices of the two test arrows, including the pencil that differentiates the parameter at each marked point.

Let H be the old Kronecker coefficient subquiver with orientation u→v, let B be its one-point extension by M=⊕ₗRₗ, and use j for extension by zero on H. Write P_d and I_m for the H-preprojective of dimension (d,d+1) and the H-preinjective of dimension (m+1,m). Write V for the source-induced old diagram, W for the pure source, Q for the pure target, and Φ for the old derived crossing. Take r≥9 distinct rational marks over ℂ. For d=0,1 put m=r−1−d and use the two testers

    Z_d = J(I_m) ⊕ Q(jP_d),

where J(I_m) represents Hom_H((H¹Y)_h,I_m), and its extension by the point testers is

    0→⊕ₗJₗ → J(I_m) → Q(jP_d) →0.

Its extension coefficients are the point evaluations jP_d→Xₗ. Between Z₀ and Z₁ keep two arrows, giving a new Kronecker category K with orientation d=0→d=1 on Hom_A(−,Z_d).

The test pair is the old source simple and old projective

    S=W(jI₀),   P=V(jP₀).

Indeed jI₀ has an injective resolution 0→jI₀→Iᵤᴮ→Sₛʳ→0, so T₂(jI₀)=0 and the usual old source simple is exactly W(jI₀).

Set n=r(r−1). The groups have dimensions

    dim-vector Hom_A(P,Z_•)     = (n,n),
    dim-vector Ext²_A(S,Z_•)    = (4,8),
    dim-vector Ext³_A(S,Z_•)    = (2(r−2),2(r−3)).

The dimensions alone imply

    dim H³ RHom_K(Hom_A(P,Z_•),RHom_A(S,Z_•)) ≥ 6n.

In fact K is hereditary, so the dimension is the sum of dim Ext¹_K(Hom(P,Z),Ext²(S,Z)) and dim Hom_K(Hom(P,Z),Ext³(S,Z)). For a dimension vector (n,n) the Euler pairing with (x,y) is n(x−y). The first summand is at least 4n and the second at least 2n. The choice of arrow maps, including its first-jet component, cannot affect either lower bound.

In contrast

    dim Ext³_A(S,P) ≤ 3n+3r−10 < 6n.

Consequently the indicated comparison in degree three cannot be surjective.

## The representing extension

Construct the representing module as H⁰_A C(j_*I_m[−1]). The r maps Rₗ→I_m give maps Jₗ→H⁰_A C(j_*I_m[−1]) by the two representing functors. Together they induce the full target j_*I_m[−1]: the truncation injects the target first cohomology into j_*I_m, and the r images generate that entire B-module. On the source the sum is an isomorphism by evaluating on the source projectives and applying the kernel formula for M→I_m below. The resulting quotient of the representing module by the sum of the Jₗ is therefore Q(jP_d): the kernel of the map of the two target modules is jP_d and the source quotient vanishes. More explicitly the sum of maps from the Jₗ is monic because any kernel has source zero, whereas all Jₗ have target in degree one and receive no nonzero monomorphism from a pure target. This also identifies the extension coefficients up to the chosen bases.

## Computing Hom(P,Z)

Write N_P=T₂(jP₀)=H¹Y_P. For N=j_*I_m the source of this B-module is Hom_H(M,I_m)=kʳ; each coordinate Rₗ→I_m is its evaluation. The source generates, and the kernel of the projective cover Pₛʳ→N is

    jL_m,    L_m = M^{r−1} ⊕ P_d.

Indeed among the r copies at any slope only the matching coordinate is active. The remaining map M→I_m is the dual evaluation at the r distinct marks. It is onto with kernel P_d. Equivalently the evaluation map P_d→M has cokernel I_m, with d+m=r−1, as follows by polynomial interpolation on P¹. Thus the standard inverse-Serre and one-point-extension formulas give

    Hom_A(P,J(I_m))
      = Hom_H((N_P)_h,I_m)
      = D Ext²_B(j_*I_m,jP₀)
      = D Ext¹_H(L_m,P₀).

Both P_d are H-projectives, and dim Ext¹_H(Rₗ,P₀)=1, giving n. Source induction gives Hom_A(P,Q(jP_d))=0.

## Computing Ext from S to the pure-target summand

For D=jI₀ and T=jP_d, the pure-source/pure-target triangle gives

    RHom_A(W(D),Q(T)) = RHom_B(Φ⊗ᴸD,T)[−1].

The crossing is the fiber from RHom_B(D⊕σD,T) to D_k RHom_B(T,D). The source twist fixes D, pd_B D≤1, and Hom_B(D,T)=0. It follows that

    dim Ext²_A(S,Q(T)) = dim Hom_H(P_d,I₀) + 2 dim Ext¹_H(I₀,P_d),
    Ext³_A(S,Q(T)) = 0.

For d=0,1 the first dimensions are 0,1 and the second 2,3. This contributes dimensions (4,7) and (0,0).

## Computing Ext from S to J(I_m)

The target block of J(I_m) equals N[−1] for N=j_*I_m. Indeed its defining extension makes the target the cone, shifted by −1, of the combined evaluation jP_d→⊕ₗXₗ. This is injective. Its cokernel has s-space kʳ, H-space I_m, and the prescribed nonzero maps Rₗ→I_m on the respective coordinates. This is j_*I_m.

Take the right adjoint C(N[−1]) of target restriction in the derived diagram category. Its target is N[−1] and its source D_C at the coefficient projective B-column P_w is RHom_B(Φ(P_w),N[−1]). The representing map J(I_m)→C(N[−1]) induces an isomorphism on the target: its map on N_h=I_m is the identity under the representing adjunction, and the map on the s-space then follows from the evaluation presentation of j_*I_m. It also identifies the source of J(I_m) with H⁰D_C by applying the source-induced projectives V(P_w). In fact both groups at P_w equal Hom_H((T₂P_w)_h,I_m), and the representing map identifies them.

There are no maps N→P_w for any coefficient projective. For w=u,v this follows since N is generated at s. For w=s its restriction I_m→M is zero and every aₗ acts injectively on Pₛ(s), killing any remaining s-map. The crossing fiber from RHom_B(P_w⊕σP_w,N) to D RHom_B(N,P_w) now shows that D_C has cohomology only in degrees 0,1. At degree one this same fiber yields

    0 → D Ext¹_B(N,P_w) → (D₁)_w → Hom_B(P_w⊕σP_w,N) → 0,

where D₁=H¹D_C. Consequently the cone of J(I_m)→C(N[−1]) is the pure source W(D₁)[−1]. Since the target of S is zero, RHom_A(S,C(N[−1]))=0. Therefore

    Ext²_A(S,J(I_m)) = Hom_B(jI₀,D₁),
    Ext³_A(S,J(I_m)) = Ext¹_B(jI₀,D₁).

On the subquiver H the previous exact sequence reads

    0 → ν_H P_d → (D₁)_h → I_m² → 0.

Indeed for w=u,v the source-generated presentation of N gives Ext¹_B(N,jP_w)=Hom_H(L_m,P_w)=Hom_H(P_d,P_w), as regulars have no maps to preprojectives. Dualizing gives ν_HP_d, and σ is the identity on H. This submodule is H-injective, so the sequence splits. For d=0,1 the injectives ν_HP_d are I₁,I₀ respectively. Now Hom_H(I₀,I_m)=0 for m≥1, dim Hom_H(I₀,I₁)=0, dim Hom_H(I₀,I₀)=1 and dim Ext¹_H(I₀,I_m)=m−1. Thus the two desired tester representations receive from these summands dimensions (0,1) and (2(r−2),2(r−3)). Adding the pure-target dimensions gives the values stated above.

## Bounding the old third extension group

As D=jI₀ has projective dimension one, the old diagram Hom triangle gives

    Ext³_A(W(D),V(jP₀)) = H² RHom_B(Φ⊗ᴸD,Y_P).

The crossing fiber from RHom_B(D⊕σD,Y_P) to D RHom_B(Y_P,D), together with the two cohomology degrees of Y_P and its top N_P, bounds this by

    2 dim Ext¹_H(I₀,(N_P)_h) + dim Hom_B(N_P,jI₀).

By the old fourth-extension coefficient calculation, (N_P)_h is a sum of preinjectives and marked simples. The regular multiplicity at each l is r−1 by the same formula applied to j_*Rₗ=Xₗ: its kernel is ⊕_{t≠l}R_t. The dimensions at u,v are n+r−2 and n+r−3. Indeed the coefficient injectives Iᵤ,Iᵥ have source-presentation kernels M^{r−1}⊕P_{r−1}, M^{r−1}⊕P_{r−2} respectively, and dim Ext¹_H(P_a,P₀)=a−1 for a≥1. Hence

    (N_P)_h = ⊕ₗRₗ^{r−1} ⊕ I_{r−3}.

The first term in the bound is 2(n+r−4). Restriction injects Hom_B(N_P,jI₀) into Hom_H((N_P)_h,I₀), of dimension n+r−2. This yields 3n+3r−10 as asserted.

Even without the asserted decomposition, the two raw vertex dimensions above imply an old upper bound 5n+5r−14 <6n by dim Ext¹_H(I₀,(N_P)_h)≤2 dim(N_P)_v and dim Hom_B(N_P,jI₀)≤dim(N_P)_u. Thus only those two dimensions are needed from the coefficient calculation.

## Shifting the two test degrees

The same old pair excludes every consecutive choice d,d+1 from 0,…,r−1 whenever the corresponding J(I_{r−1−d}) are used through the analogous evaluation extensions. For any individual d the three endpoint dimensions computed above are

    p(d) = n+max(d−1,0),
    e₂(d) = 3d+4+δ_{d,1}+2δ_{d,r−1},
    e₃(d) = 2 max(r−2−d,0).

Here the contribution to p(d) beyond n is Ext¹_H(P_d,P₀). The contribution of Q(jP_d) to e₂ is dim Hom_H(P_d,I₀)+2 dim Ext¹_H(I₀,P_d)=d+2(d+2). For d≥2 all Hom_H(P_d,P_w) into H-projectives vanish, so (D₁)_h is I_m². Its Hom from I₀ is nonzero only when m=0, giving the last term in e₂. Its Ext¹ from I₀ gives e₃.

For consecutive vertices the two Euler bounds yield a total of at least 6n if d=0, at least 4n+2r−18 if d=1, and at least 5n+2r−18 if 2≤d≤r−2. At d=r−2 the last bound comes entirely from degree-two coefficient cohomology. All exceed 3n+3r−10 for r≥9.

## Canonical implications

On the six-simple weighted-trace algebra, these two testers cannot give an eight-simple algebra of global dimension three by the hereditary enlargement, even if one restricts the allowed maps between the two new vertices. The obstruction occurs in degree three before the desired fourth-extension cancellation can prove the dimension bound.
