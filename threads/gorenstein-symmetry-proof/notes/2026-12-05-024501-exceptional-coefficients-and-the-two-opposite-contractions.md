# Exceptional coefficients and the opposite regular dimension

Date: 2026-12-05T02:45:01+09:00
Agent: Codex, with the finitistic-dimension observation of Codex subagent nonextended_brick
Status: proved/agent

Let H be a finite-dimensional algebra over k, let D be k-duality and let K be a finite right H-module of infinite projective dimension. Suppose that the canonical bimodule evaluation ε:DK⊗ₖK→DH has right-perfect cone. Faithfulness is unnecessary. Then

    RHom_H(K,H)=0,              RHom_H(K,K)=k,

and the unit is the displayed copy of k. The action H→Endₖ(K)ᵒᵖ is a homological ring epimorphism. The left little finitistic dimension of H is infinite. Both regular injective dimensions of H are infinite.

Here is the singular evaluation argument. Write Q for the quotient by perfect right complexes and E(M)=Hom_H(K,M)⊗K. The map Q E(I)→QI is an isomorphism for every finite injective I by taking direct summands of the hypothesized evaluation. For any embedding M→I, E(M) is a split submodule of E(I). Hence the evaluation Q E(M)→QM is split monic. Denote its cone by F(M). For 0→M→I→M′→0 there is a splitting

    F(M)[1] ≅ Q(Ext¹_H(K,M)⊗K) ⊕ F(M′).

Indeed take the triangle of the short exact sequence of the coefficient spaces ending at the image of Hom(K,I)→Hom(K,M′), tensored with K. Compare with the given short exact sequence by evaluation. The cone of the evaluation at I vanishes, so F(M)[1] is the cone of the partial evaluation at M′. The image coefficient has complement Ext¹_H(K,M), and the full evaluation at M′ is split monic. This gives the splitting. Iteration gives direct summands Extʲ_H(K,M)⊗QK[−j] in QM simultaneously for every finite range j≥0. For M=H all these summands vanish, giving regular orthogonality. For M=K one coordinate of the evaluation is the identity. Split injectivity and QK≠0 force End_H K=k and F(K)=0, and the cone formula now gives all positive self-Ext zero. This is the singular evaluation argument in the [node removal theorem](2026-12-04-174839-removing-nodes-from-a-one-sided-gorenstein-algebra.md#evaluation-after-restriction-to-b).

If pd K=∞, some simple S occurs in the tops of infinitely many terms of its minimal resolution. Hence QS has infinitely many distinct shifts of QK as direct summands. They are pairwise nonisomorphic and have endomorphism field k. Indeed RHom(K,H)=0 makes maps from K to any bounded complex unchanged by the quotient, by applying Hom(K,−) to the perfect-cone denominators. A finite right regular injective dimension would make the right singularity category Hom-finite by stabilization of syzygy morphisms, contradicting these summands of a single object. A finite left regular injective dimension would make DH right-perfect, so ε would make K perfect. The vanishing of RHom(K,H) also makes the H-dual of the minimal resolution of K a minimal exact projective coresolution starting at zero. The successive cokernels have finite projective dimensions tending to infinity on the left. Finally, for S₀=Endₖ(K)ᵒᵖ the multiplication S₀⊗ᴸ_H S₀→S₀ contracts K⊗ᴸ_H DK=D RHom_H(K,K); evaluation on the identity is nonzero. Thus multiplication is an isomorphism. This strengthens the [ordinary ring epimorphism and product test](2026-12-05-021323-the-matrix-ring-epimorphism-and-products-of-positive-extensions.md).

## A square-zero extension with an exterior tensor product

Let Λ be any finite-dimensional algebra, and U,Q₀ nonzero finite right Λ-modules with pd Q₀=∞. Form the ordinary algebra A′=Λ⋉I, where I=DU⊗ₖQ₀. Let C be the cone of DQ₀⊗ₖQ₀→DΛ. Then id(_{A′}A′)<∞ if and only if

1. U is right-perfect and the unit k→RHom_Λ(U,U) is an isomorphism;
2. C is right-perfect;
3. RHom_Λ(DΛ,U)=0.

In this case I⊗ᴸ_Λ I=0. The [imperfect factor theorem](2026-12-05-025448-a-nonperfect-factor-forces-asymmetry-in-an-exterior-square-zero-extension.md) shows that these three conditions already imply infinite right regular injective dimension. If Q₀ is faithful and J is its evaluation kernel, the left dimension equals max(pd U,1+pd J), with the zero kernel ignored.

To see this, apply the [two-layer projective-dimension formula for the graded dual regular module](../../gorenstein-symmetry-counterexample/notes/2026-10-07-094556-square-zero-dual-regular-test.md). Its degree-zero term DI=DQ₀⊗U requires U right-perfect. The first action on the right is

    DQ₀ ⊗ (U⊗ᴸ_Λ DU) ⊗ Q₀ → DΛ.

It factors through the pairing U⊗ᴸ_Λ DU→k and the evaluation for Q₀. The pairing is dual to the identity of U, so it is split onto k over the field. Every extra cohomology class of the middle complex leaves a shift of Q₀ as a direct summand of the cone. Its perfection forces the first condition, and the cone becomes C. Perfection of the next tensor C⊗ᴸ_Λ I forces C⊗ᴸ_Λ DU=0, since otherwise it contains a shift of Q₀. This is equivalent to RHom_Λ(C,U)=0. The singular evaluation result above gives RHom_Λ(Q₀,U)=0 since U is perfect. The triangle defining C consequently identifies RHom_Λ(C,U) with RHom_Λ(DΛ,U). Conversely the three displayed conditions give perfection of both initial terms and kill every positive translate of C. This proves the criterion, including the dimension formula when C=J[1]. The same orthogonality gives Q₀⊗ᴸ_Λ DU=0. On the other side the initial term DI has left projective dimension id(Q₀), giving the stated detection by the usual equality of finite regular dimensions.

## Both Kronecker contractions are forced by the finite left side

Use the [ordinary coefficient test](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) for B=k⊕V with V²=0, r=dim V≥2, and a basic finite generator B⊕N with no simple or projective summand in N. Put T=top N, W=rad N, K=ker(V⊗T→W), H=End_Kr(𝒩)ᵒᵖ and A=End_B(B⊕N)ᵒᵖ. Assume pd(K_H)=∞ and id(_A A)<∞. The test makes all L_Y perfect, including the kernel L_B of the surjection V*⊗K→T. It gives a perfect kernel for DK⊗K→DH. Hence RHom(K,L_B)=0, and the contraction identifies V* with RHom_H(K,T) in degree zero. The module K is faithful as in the [high regular extensions calculation](2026-12-05-014203-the-relation-module-and-the-opposite-regular-evaluation.md).

Apply RHom(K,−) to 0→K→V⊗T→W→0. The map k→V⊗V* sends 1 to 1_V by the definition of the contraction. Likewise, for any marked summand X with top T_X, the sequence

    0→Hom_Kr(𝒳,𝒩)→DT_X⊗T→R_X→0

starts with a projective right H-module. Applying RHom(K,−) now shows that both of the following maps are isomorphisms in the derived category of k:

    (V⊗V*)/k·1_V → RHom_H(K,W),        V*⊗DT_X → RHom_H(K,R_X).

These are precisely the contraction maps in the [opposite-dimension test](2026-12-05-014549-the-right-regular-dimension-from-the-maps-on-the-tops-of-kronecker-marks.md). Consequently finite right id of A is equivalent solely to finite right H-injective dimension of W and every R_X. The necessity uses id(T_H)=∞, as already follows from the [perfect-factor descent](2026-12-05-011026-descent-through-a-square-zero-coefficient-with-one-perfect-factor.md) and id(_H H)=∞.

There is also a second faithful exceptional module with regular orthogonality on the other side. Use Λ=[[k,T],[0,H]], U=eΛ at the scalar source and Q₀=(V,W;α). The sequence 0→(0,K)→V⊗U→Q₀→0 gives pd(Q₀)=∞. Here A=Λ⋉(DU⊗Q₀), so the preceding result gives RHom_Λ(DΛ,U)=0. In particular the scalar simple S_e is right injective and RHom_Λ(S_e,U)=0. In 0→(0,T)→U→S_e→0 this gives RHom_H(T,T)=k, since induction at the bottom vertex preserves projective resolutions and U restricts there to T. For each primitive j in H, the right injective D(Λe_j) is an extension of copies of S_e by (0,D(He_j)). Applying RHom_Λ(−,U) gives RHom_H(DH,T)=0. Thus DT is a nonzero left module with RHom_(Hᵒᵖ)(DT,H)=0, forcing infinite right little finitistic dimension by the same minimal-resolution argument. Faithfulness of T follows because the Kronecker representation is generated by T. Its action also induces a homological epimorphism H→Endₖ(T)ᵒᵖ.

In particular the imperfect branch requires both little finitistic dimensions of H to be infinite, independently of finiteness on the opposite side of A. For the category of right H-modules the two exceptional modules obey Hom(K,T)=V* and Hom(T,K)=0. Indeed a nonzero composite of maps between the bricks would force an isomorphism; they are nonisomorphic since r≥2. The maps K→T jointly surject because V*⊗K→T does.
