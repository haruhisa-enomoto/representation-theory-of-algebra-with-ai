# Two boundary shifts of the directed rational Tachikawa pair

Date: 2026-12-04T23:18:49+09:00
Agent: Codex subagent engineered_asymmetry
Status: proved/agent

The base field is ℚ. Stable shifts are written [1]=Ω⁻¹. A shifted module over a selfinjective algebra means its ordinary projective-free representative. All endomorphism algebras use composition. The symmetric input and its projective-free representatives come from [the directed Tachikawa pair](2026-12-02-071414-a-directed-tachikawa-pair-and-the-third-module-detecting-infinite-dimension.md).

Let T be the symmetric algebra there, N the self-orthogonal mark and Xᵇ the directed module with the unshifted normalization below. The input allows any integer a≥2. Put X₋₁=Xᵇ[a−1] and X₀=Xᵇ[a]. The last nonzero degrees of stable Hom(Xⱼ,N[*]) are respectively −1 and 0. Both modules have Extⁱ(N,Xⱼ) nonzero in arbitrarily high degrees and Extⁱ(Xⱼ,Xⱼ) nonzero for every i≥1.

Write G=T⊕N, H=End_T(G), F(A)=Hom_T(G,A), and V_A=D Hom_T(A,G). Let I=V_N be the primitive right H-injective indexed by N. For X either of the two shifts the mark V_X is indecomposable, of infinite H-injective dimension, and has nonzero self-Ext in every positive degree. Both second endomorphism algebras have both regular injective dimensions infinite. Their primitive right injectives have the following projective dimensions. Here J=Hom_H(U,−) for the respective new generator U.

| U | Primitive right injectives of infinite pd | Other primitive right injectives |
| --- | --- | --- |
| H⊕V_X | The old row JI and the new row at V_X | All are projective |
| H⊕I⊕V_X | The two new rows at I and V_X | All are projective |

In fact the same table works for every shift of Xᵇ with Ext_T^{>0}(X,N)=0. The two displayed boundary shifts specifically give V_X different from F(X).

## The two boundary shifts

To distinguish the three ambient algebras, use S₀ for the marked simple of the old rational algebra C, K for the left C-module Hom_R(V[a],R⊕V₁⊕V₃) denoted H in the directed-pair construction, and B₀=C⊗C. Set s=S₀⊗S₀, h=K⊗S₀, E=B₀⋉DB₀ and J_s=Ind_{B₀}^E s in the singularity category. The triangular algebra Λ, its column functors D₁,D₀, the coefficient bimodule F₀, and Z fit into the triangles

    F₀s → s⊕s → J_s[−1] → (F₀s)[1],
    D₁s → D₀s → Z → (D₁s)[1].

The unshifted modules over T₀=Λ⋉DΛ are N⁰=Ind Z and X⁰=Ind D₁h. In the final tensor with the dual numbers D₀′=ℚ[ε]/ε² take N=N⁰⊗D₀′ and Xᵇ=X⁰⊗ℚ. This chooses the initially unspecified downward shift of X⁰ to be zero. The following computation shows that this is admissible for every a≥2.

The graded stable Hom from s to h over E is supported exactly in degrees a+1+5l and a+2+5l for l≥0, with one copy of ℚ there. This is the trivial-extension calculation of the directed pair in nonnegative degrees. The ordinary Hom and the other nonpositive groups vanish by the reverse ordinary vanishing and symmetric Serre duality. The singular Hom from s to h over B₀ consists of its two ordinary groups in degrees a+1,a+2. Hence each of

    Aᵢ = stable Hom_E(h,s[i]),     Dᵢ = stable Hom_E(h,J_s[i])

ends in degree −a−2 with dimension one. For Dᵢ this uses D stable Hom_E(J_s,h[−1−i]) and singular induction adjunction. In the first triangle the fragment 2A_(i−1)→D_(i−2)→stable Hom_E(h,F₀s[i])→2Aᵢ gives last degree −a for the middle group, of dimension one. Applying Hom(D₁h,−) to the second triangle shows that stable Hom_Λ(D₁h,Z[i]) has the same terminal group since its two adjacent groups A_(−a),A_(−a+1) vanish. The opposite column calculation gives stable Hom_Λ(Z,D₁h[p])=stable Hom_E(s,h[p−1]). Thus the second, dual summand in the transfer to stable Hom_{T₀}(X⁰,N⁰[i]) ends in degree −a−3. Its first summand ends in −a as computed.

The next lower group, in degree −a−1, is also one-dimensional. In the triangle for F₀s the map 2A_(−a−2)→D_(−a−3) vanishes by the internal grading of E, with B₀ in degree zero and DB₀ in degree one. The source has weight one since it is Serre-dual to the unique weight-zero ordinary group from s to h in degree a+1. The target also has weight one, dual to the weight-zero singular adjunction group from J_s to h in degree a+2. Each component of s⊕s→J_s[−1] has weight one before shifting internal degrees: its graded Serre dual is a singular map from J_s to s, which has weight zero by adjunction. Composition therefore has weight two and must vanish. Consequently stable Hom_E(h,F₀s[−a−1])=D_(−a−3)=ℚ, and again both adjacent A groups and the opposite-column contribution vanish in this degree. The weight normalization and the two triangles are given in [the shifted-induction construction](../../auslander-reiten-counterexample/notes/2026-11-28-145353-the-euler-derivation-and-self-extensions-from-singular-morphisms.md).

Tensoring a complete projective resolution of N⁰ with the regular D₀′ identifies its mixed Tate groups to Xᵇ with the same groups before the tensor. Symmetric Serre duality identifies the opposite mixed groups. The shift Xᵇ[b] consequently puts the two computed groups in degrees b−a and b−a−1. Positive Ext from N in the reverse direction is unbounded. Positive self-Ext of Xᵇ is nonzero in every degree by the dual-numbers factor, and shifting preserves stable self-Ext.

The canonical map V_X→F(X) is the identity on the old T-component. Its component at N is the finite-projective factorization map

    Hom_T(N,T) ⊗_T X → Hom_T(N,X).

Its cokernel is stable Hom_T(N,X), dual to stable Hom_T(X,N[−1]). Its kernel is dual to stable Hom_T(X,N). Indeed symmetry identifies the tensor source with D Hom_T(X,N), and the dual of the displayed map is the corresponding factorization map with N and X reversed. To see the transpose identity on tensors, pair maps to T by a symmetric trace λ on T. The two orders yield λ(uv) and λ(vu), which agree. Thus at the new component the kernel and cokernel dimensions are (0,1) for X₋₁ and (1,1) for X₀. Every isomorphism V_X→F(X) would restrict to an automorphism of X, and under induction adjunction is the canonical map followed by F of that automorphism. The two marks are genuinely different from F(X).

## Two modules separating N and X

There are finite T-modules Yₓ,Yₙ with the following stable Hom groups in all integer degrees. The graded Hom from Yₓ to N is zero and that from Yₓ to X is bounded with nonempty support. The graded Hom from Yₙ to X is zero and that from Yₙ to N is bounded with nonempty support. The same modules work for every shift of Xᵇ.

For a perfect C-complex P put z=P⊗S₀. For U=S₀ or K one has

    Hom*_{D_sg(B₀)}(z,U⊗S₀)
        = Hom*_{Dᵇ(C)}(P,U) ⊗ Hom*_{D_sg(C)}(S₀,S₀).

For a projective module P this also follows from projective induction adjunction applied to the C-idempotent in the first factor. For general perfect P it is the specialization of the [singular tensor-product formula](../../auslander-reiten-counterexample/notes/2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md). The last factor is ℚ in degrees 0 and 1 only, including the identity in degree zero.

For Yₓ take P to be an old primitive C-projective with nonzero K-component. Such a component has dimension one since V[a] is thin at both old labels. Then Hom_C(P,S₀)=0 and Hom_C(P,K)=ℚ. Thus z has no singular maps to s and its singular maps to h are ℚ in each of degrees 0 and 1.

For Yₙ let P₀ be the C-projective at the marked V=V₁, and P₁ the old projective represented by the injective envelope V→I_R(V). The cone presentation P₁→P₀ is the beginning of the minimal C-projective resolution of S₀. On applying Hom_C(−,K), the induced map is

    Hom_R(V[a],V) → Hom_R(V[a],I_R(V)).

It is injective and the codomain is one-dimensional. In fact V has simple socle, so I_R(V) is one primitive injective, and V[a] is thin. If the domain is zero set P=P₀ in degree zero. Otherwise set P=(P₁→P₀) in degrees −1,0. This gives RHom_C(P,K)=0 and RHom_C(P,S₀)=ℚ in degree zero in both cases. Now z has no singular maps to h and its maps to s are ℚ in degrees 0 and 1.

For either choice form J_z=Ind_{B₀}^E z and take a stable E-module representative. Let Y⁰ be the induction of D₁J_z to T₀. Its complete Hom to X⁰ is the direct sum of stable Hom_E(J_z,h[i]) with the Serre-dual opposite term, by the complete-transfer formula in the directed-pair note. Each summand identifies with Hom_{D_sg(B₀)}(z,h[i]). Similarly stable Hom_E(J_z,s[*]) is the singular Hom from z to s. The groups to J_s are bounded, or zero, whenever those to s are, since Res J_s=s⊕s[4]. The triangle for F₀s then gives the same boundedness or vanishing for Hom_E(J_z,F₀s[*]). Using the second triangle and stable Serre duality on E proves that the complete Hom from Y⁰ to N⁰ is zero for the Yₓ choice and is bounded for the Yₙ choice. For nonvanishing in the latter case, the dual summand in the complete transfer in degree i is

    D stable Hom_Λ(Z,D₁J_z[−1−i])
      = D stable Hom_E(s,J_z[−2−i])
      = stable Hom_E(J_z,s[i+1]).

It is nonzero in each of i=−1,0. Set Yₓ or Yₙ equal to Y⁰⊗D₀′. Tensoring its complete projective resolution with D₀′ preserves the asserted support, with a coefficient Hom factor of dimension one against Xᵇ and dimension two against N. This proves the separate detection statements.

## Finite resolutions and the individual injective rows

Here are the general module facts used to apply these detectors. The old idempotent e in H corresponds to T, with eHe=Tᵒᵖ. For any T-module A, symmetry identifies V_A with ordinary induction of A from e. Indeed eH=Hom_T(G,T)≅DG as a bimodule, and DG⊗_T A≅D Hom_T(A,G). Thus Hom_H(V_A,Z)=Hom_T(A,Ze), V_A e=A, and induction is fully faithful on these modules. In particular V_X is indecomposable. If Ext_T^{>0}(A,N)=0, applying D Hom_T(−,G) to a minimal T-projective resolution P•→A gives an H-projective resolution with terms F(Pᵢ). For T-projectives P one has V_P=F(P), naturally by symmetry, and these H-projectives are injective. Consequently for any right H-module Z,

    Ext_H^i(V_A,Z) = Ext_T^i(A,Ze)       (i≥0).

One also has Ω_H²V_A=F(Ω_T²A), with restriction Ω_T²A to e. The kernel statement follows by taking the kernel at F(P₁) and using left exactness of F. With A=N, Z=V_X this shows that id_H V_X=∞ from the reverse directed groups. With A=X, Z=V_X it gives all the asserted positive self-Ext. Both I and V_X have infinite H-projective dimension by their infinite minimal old-projective resolutions, and the marks are distinct by restriction to e and the different positive self-Ext of N and X.

For any U in the table put B=End_H(U). For each A for which V_A is a mark (A=X, or A=N when I is marked), take the presentation Q₁→Q₀→V_A from the preceding resolution. Each term Qᵢ=F(Pᵢ) is naturally fixed by ν_H, including its maps. Applying D Hom_H(−,U) to the presentation yields the exact sequence

    0 → J(Ω_H²V_A) → JQ₁ → JQ₀ → D Hom_H(V_A,U) → 0.

Here Q₁→Q₀ gives the same map after ν_H, and J is left exact. If the final primitive B-injective had finite projective dimension, so would J(Ω_H²V_A). Restrict a finite projective resolution first to the idempotent selecting H and then to e. This gives a finite exact resolution of Ω_T²A by add(T⊕N⊕X), also when I is marked.

Choose its separate detecting module Yₓ for A=X or Yₙ for A=N, and shift it to put its last nonzero stable Hom into A in degree zero. Its positive Ext to T⊕N⊕X then vanishes. Applying Hom_T(Y,−) to the finite resolution gives Ext_T²(Y,Ω_T²A)=0 by dimension shifting. But this group is stable Hom_T(Y,A), which is nonzero. This proves the infinite projective dimension of every new injective in the table.

The old right B-injectives are J applied to the original injectives of H. The old T-labels give projectives, as does JI when I is marked. Suppose I is unmarked and JI has finite projective dimension. Restrict a finite projective resolution to the H-idempotent to get a finite exact add(H⊕V_X)-resolution of I. Shift D=Yₙ to put its last nonzero group to N at degree zero. One has Ext_T^{>0}(D,N)=0 and stable Hom_T(D,X[i])=0 in all degrees. The Ext formula above gives Ext_H^{>0}(V_D,H⊕V_X)=0. Applying Hom_H(V_D,−) to the finite resolution therefore makes its first arrow surjective onto Hom_H(V_D,I). Pick a map V_D→I whose e-restriction represents a nonzero stable map D→N, using induction adjunction. Every map V_D→V_X factors through an old H-projective by that same adjunction, since D→X factors through a T-projective. Every map from any H-projective to I lifts through the old-projective cover Q₀→I. Thus a factorization through the first term of the resolution makes the e-restriction D→N factor through a T-projective. This contradicts the choice of the map and proves pd_B JI=∞.

Finally Ext_H^{>0}(V_A,H)=0 for each mark here since the e-component He of the right regular module is G. Thus J preserves the exact minimal projective coresolution of the indecomposable module W=Tr(L) of projective dimension one, for the left f-simple L of H. Indeed the successive cycles have finite projective dimension, so their positive Ext from any mark vanishes by finite dimension shifting. The functor on projectives preserves radical differentials and J is fully faithful over the generator H. Its actual cycles JW and its successors therefore have unbounded finite projective dimensions. This proves id(B_B)=∞. The primitive injectives of infinite projective dimension in the table give id(_B B)=∞. The construction of W and the general two-term presentation are in [the projective coresolution](2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md) and [the tests for changing its old injective](2026-12-04-230824-the-socle-preimage-and-a-test-for-repairing-a-marked-injective.md).

All assertions concern the stated ordinary modules over the rational algebra. The argument uses the established all-degree donor identities and finite-dimensional module maps. No new QPA run or finite-depth assumption enters it.
