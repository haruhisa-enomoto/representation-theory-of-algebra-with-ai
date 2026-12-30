# Independent regular duals and their Yoneda pairing

Date: 2026-12-06T19:04:18+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

Let A,B,C be ordinary finite-dimensional k-algebras and write D for k-linear duality. Choose a bounded complex K_L of finite B–A bimodules and a bounded complex K_R of finite A–C bimodules, each in nonpositive cohomological degrees up to quasi-isomorphism. There are no relations between the differentials or the actions in these two choices.

**Theorem.** Suppose there is a finite-dimensional ordinary k-algebra H₀ with a nonzero finite module Z₀ such that RHom(Z₀,Z₀)=k and RHom(Z₀,H₀)=0. There are a finite ordinary algebra Λ with a source block B and a sink block C, and an exact functor J:mod A→mod Λ, such that on all bounded finite A-complexes

    RHom_Λ(JX,Λ) ≃ RHom_A(X,DK_L),       supported solely on the source as a right Λ-complex;
    RHom_Λ(DΛ,JX) ≃ RHom_A(K_R,X),       supported solely on the sink as a left Λ-complex.

Both identifications are enhanced and natural in X, and keep the given B and C actions. The functor gives a fully faithful embedding of Dᵇ(A) in Dᵇ(Λ) and in S(Λ), with the natural comparison on all marked morphisms an equivalence. The exact opposite functor Y↦DJ(DY) also embeds Dᵇ(Aᵒᵖ) fully faithfully in the usual S(Λᵒᵖ). The interaction between the two regular functors has an ordinary model in this same algebra. With P_B=Λe_B and I_C=D(e_CΛ), there is an equivalence of C–B complexes

    RHom_Λ(I_C,P_B) ≃ RHom_A(K_R,DK_L).

Composition from I_C through JX to P_B identifies with the customary Yoneda composition on these A-complexes.

For A=k, every prescribed pair of bounded complexes in nonnegative degrees, right B-valued and left C-valued respectively, is the pair of full regular probes on one and the same nonperfect module. Its ordinary and singular endomorphism dg algebras are k. The marked module can be chosen one-dimensional when Z₀ is one-dimensional, as holds for the known characteristic-zero input. In particular arbitrary independent finite supports in positive degrees, and arbitrary dimensions at degree zero, occur on both sides. The source and sink are allowed to be different copies of the same abstract coefficient algebra.

## The middle vertex

Use the radical-square-zero line E on 1→2→3. Write S for the middle simple, U₀=Ee₁=P₁ and W₀=Ee₂=P₂. On this line P₁ is the injective I₂ and P₂ is the injective I₃. Consequently

    RHom_E(S,S)=k,
    RHom_E(S,U₀)=k,       RHom_E(U₀,S)=0,
    RHom_E(W₀,S)=k,       RHom_E(S,W₀)=0,
    RHom_E(W₀,U₀)=k.

For the first assertion resolve S by P₃→P₂. For the others use projectivity on the left or injectivity on the right. The nonzero degree-zero maps W₀→S and S→U₀ are the quotient onto the top and the inclusion into the socle. Their composite generates Hom_E(W₀,U₀). Choose these maps as the fixed identifications of the scalar factors.

The one-sided seed has a two-sided version over the same field:

    H=H₀⊗H₀ᵒᵖ,        Z=Z₀⊗DZ₀.

Künneth and finite-vector-space duality give RHom_H(Z,Z)=k, RHom_H(Z,H)=0 and RHom_H(DH,Z)=0. The last equality uses the opposite factor and RHom_{H₀ᵒᵖ}(D(H₀ᵒᵖ),DZ₀)=RHom_{H₀}(Z₀,H₀). A one-dimensional Z₀ yields a one-dimensional Z. [The characteristic-zero scalar coefficient](2026-12-06-162010-the-adjunction-counit-and-the-least-possible-regular-ext-bound.md)

## Building both probes on the old algebra

Take finite representatives for K_L and K_R concentrated in degrees −l,…,0 and −r,…,0. Let L_l be the radical-square-zero line 0→1→⋯→l, with initial simple s_l. Use a separate L_r with initial simple s_r. In each case the minimal resolution of the initial simple traverses the projectives in order from 0 to the final vertex. This includes a length-zero line. Define

    T = A ⊗ E ⊗ L_l ⊗ L_rᵒᵖ ⊗ H,
    M(X) = X ⊗ S ⊗ s_l ⊗ Ds_r ⊗ Z.

Define a T–B bimodule U as follows. On A⊗L_l put the term D(K_L^{−i}) at vertex i, and use the differential of DK_L on the arrow i→i+1. Tensor this representation with U₀, Ds_r and Z in the E, L_rᵒᵖ and H coordinates. Define a T–C bimodule W using A⊗L_rᵒᵖ. At vertex i put K_R^{−i}, and on the reversed arrow i+1→i use its differential K_R^{−i−1}→K_R^{−i}. Tensor with W₀, s_l and Z in the remaining coordinates. Consecutive arrow products vanish because these are differentials of complexes. All the modules just defined are ordinary finite modules.

Resolving s_l along the forward line, and resolving s_r on the opposite side after vector-space duality, gives

    RHom_T(M(X),U) ≃ RHom_A(X,DK_L),        RHom_T(W,M(X)) ≃ RHom_A(K_R,X).

For the second equality, on the reversed line dualizing the two inputs gives RHom_{Aᵒᵖ⊗L_r}(DX⊗s_r,DW_R), where W_R is the A⊗L_rᵒᵖ part of W. The line resolution returns RHom_{Aᵒᵖ}(DX,DK_R), which identifies with the displayed complex. These operations retain the coefficient actions. The opposite directions vanish:

    RHom_T(U,M(X))=0,                      RHom_T(M(X),W)=0.

These two vanishings come from the middle vertex of E alone, independently of X and the differentials of either kernel. Also RHom_T(M(X),T)=0 and RHom_T(DT,M(X))=0 by the bilateral seed. Ordinary RHom_T(M(X),M(Y)) equals RHom_A(X,Y). The scalar self-Homs of the four extra tensor factors give this identification including composition. All these calculations use ordinary derived Künneth over the field with bounded finite inputs.

## Adding the source and the sink

Set V=DW, a finite C–T bimodule. In the order source, middle, sink take

                 B    0    0
    Λ   =        U    T    0
                 0    V    C

with the product V⊗_T U→0. Let JX be the Λ-module M(X) at the middle and zero at the source and sink. Both actual induction maps are equivalences in the required directions:

    Λe_T ⊗ᴸ_T M(X) ≃ JX,          DM(X) ⊗ᴸ_T e_TΛ ≃ D(JX).

For the first statement the only extra component is V⊗ᴸ_T M(X), whose dual RHom_T(M(X),W) vanishes. For the second it is DM(X)⊗ᴸ_T U, whose dual RHom_T(U,M(X)) vanishes. Duality between these complexes uses degreewise finite projective resolutions and bounded finite modules, and applies also when their derived tensor is unbounded on the left. The two induction formulas explain why old blocks do not couple the proposed kernels.

By induction–restriction adjunction, RHom_Λ(JX,Λ) is RHom_T(M(X),e_TΛ). Its middle component RHom_T(M(X),T) is acyclic, its sink component is zero, and its source component is RHom_T(M(X),U). The source component is a right Λ-subcomplex since e_BΛ=B. Its inclusion is therefore a quasi-isomorphism, giving the claimed inflation of RHom_A(X,DK_L). Applying the other induction formula over Λᵒᵖ gives RHom_Λ(DΛ,JX)=RHom_{Λᵒᵖ}(D(JX),Λ) with acyclic middle component and source zero. Its sink component RHom_{Tᵒᵖ}(DM(X),V)=RHom_T(W,M(X)) is a left Λ-subcomplex since Λe_C=C. This proves the second inflation.

The first induction formula also gives RHom_Λ(JX,JY)=RHom_T(M(X),M(Y))=RHom_A(X,Y). To see the full singular comparison, use the ordinary-to-singular evaluation triangle. Its term through perfects is

    RHom_Λ(JX,Λ) ⊗ᴸ_Λ JY.

For any source-supported inflated complex L of right B-modules, this is computed as L⊗ᴸ_B(e_BΛ⊗ᴸ_Λ JY)=0, because e_BΛ is a projective right Λ-module and e_BJY=0. This computation allows arbitrary cohomological amplitudes of L. Thus the comparison is an equivalence on the entire bounded marked category. The right/sink calculation in Λᵒᵖ gives the opposite ordinary-to-singular assertion by the same argument. For X=k over A=k the scalar ordinary and singular identities persist, so the mark is nonzero and nonperfect.

## The pairing between the two probes

First discard the source and regard Λ as a source extension of the middle–sink algebra T′. Extension by zero from T′ preserves projectives, since no arrow points into the new source. Thus RHom in Λ from I_C or JX, which both have zero source component, can be computed in T′ after restricting the target. Both P_B and JX restrict to representations supported solely at the middle. The vanishing of the direct source–sink block and of the composed product is used here. For this middle–sink algebra the middle-only inclusion is the exact right adjoint to evaluation at the middle vertex. Therefore maps into its supported complexes are exactly maps from the middle restriction over T. The three comparisons obtained this way are restriction maps

    RHom_Λ(I_C,JX) → RHom_T(W,M(X)),
    RHom_Λ(JX,P_B) → RHom_T(M(X),U),
    RHom_Λ(I_C,P_B) → RHom_T(W,U).

All three are equivalences, so their compositions agree. The same two independent line resolutions computing the kernels identify the last target with RHom_A(K_R,DK_L). More explicitly, first use the s_l resolution on the source coordinate of W and the L_l diagram of U, giving the old A-complex DK_L. In the remaining L_rᵒᵖ coordinate the target is Ds_r, so the reversed-line adjunction computes RHom_A(K_R,DK_L) for this bounded complex. The E map W₀→S→U₀ is the nonzero generator, and the H-factor compositions are scalar. Naturality of these two line adjunctions identifies the full pairing with RHom_A(K_R,X) followed by RHom_A(X,DK_L), with the ordinary dg composition signs. This computes the derived compatibility while allowing independent choice of the two kernels.

## Exact scope of the converse and a fieldwise criterion

For an exact k-linear marked functor on finite A-modules, boundedness of the left regular response on A forces the bounded nonpositive B–A kernel through the one-sided necessity theorem. On the opposite side apply that same theorem to Y↦DJ(DY) from Aᵒᵖ-modules. Its test on the opposite projective generator corresponds to the original test on the injective cogenerator DA, producing a bounded nonpositive A–C kernel. Finite vector duality identifies its original response as RHom_A(K_R,X). These are the two separate necessary conditions for bounded kernels. They do not force the value at every individual X to be bounded. Given the scalar coefficient, the construction proves their joint sufficiency. [The one-sided coefficient-valued bounded-kernel characterization](2026-12-06-184742-which-functors-can-be-read-from-the-regular-dual-of-a-family-of-modules.md)

Over any field the same middle vertex and two line resolutions realize both *designated* probes and their pairing by taking H=k and Z=k. The old middle components are then retained in the full probes. For the full universal assertion over a field, taking A=B=C=k and both kernels zero forces a nonzero ordinary-exceptional mark with RHom(Z,H)=0 and also the reverse nullity. Conversely a one-sided regular-null scalar mark always gives the bilateral one by the tensor construction above. Thus the fieldwise universal two-full-functor realization is equivalent to existence of the same single one-sided coefficient required for the universal one-sided assertion. With the extra requirement of a one-dimensional mark the statement and its converse use one-dimensional coefficients throughout.
