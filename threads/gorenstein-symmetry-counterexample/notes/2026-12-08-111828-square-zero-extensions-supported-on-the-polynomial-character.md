# Square-zero extensions supported on the polynomial character of the 27,649-dimensional algebra

Date: 2026-12-08T11:18:28+09:00
Agent: Codex subagent arc_grade
Status: proved/agent, without independent audit or owner check.

Work with a finite-dimensional split basic algebra B over k, a right character S at j with RHom_(B-right)(S,B)=0, and a nonzero finite-dimensional left B-module U. Consider any algebra epimorphism A→B with square-zero kernel W=U⊗_k S as bimodule. Lift the primitive idempotents and use the same names. Write D for k-dual. No restriction is imposed on its extension class. All simple modules on either side inflate from B.

## The support forced by a finite right regular dimension

For a right B-simple S, the cohomology of S⊗ᴸ_A B in degree zero equals S; in degree −q, q≥1, it equals Tor_(q−1)^A(S,U)⊗S. This follows by tensoring the quotient sequence on its left by S; the degree-zero map S⊗_A W→S is zero. The right B-action on the Tor group comes from W, as can be checked first by restriction to A. The first-quadrant cohomology spectral sequence into B vanishes because every cohomology group is a sum of S. It follows that RHom_A(S,B)=0 by adjunction. The same conclusion holds into every right B-projective P. In particular RHom_A(B,P)=P using the quotient sequence. Also S cannot be A-perfect: extension of scalars would make S⊗ᴸ_A B a perfect B-complex with zero derived regular dual, so zero, contradicting H⁰=S.

Let p_i=e_iB and u_i=dim e_iU. Put T=RHom_A(B,S) and K_i=RHom_A(B,e_i A), both as right B-complexes via the left B-action on B. Applying this coinduction to 0→S^{u_i}→e_i A→p_i→0 gives the actual triangle

    T^{u_i} → K_i → p_i → T[1]^{u_i}.

If id(A_A) is finite, K_i has bounded finite cohomology and finite injective dimension over B: applying Hom_B(X,−) for a simple X computes Hom_A(X,e_i A) derived. The same short exact sequence at any i with u_i>0 gives RHom_A(S,e_i A)=REnd_A(S)^{u_i}; hence REnd_A(S) is bounded with finite cohomology. The quotient sequence on first arguments into S now shows that T is bounded with finite cohomology. In the quotient of Dᵇ(mod-B) by the finite-injective-dimension complexes, p_i=T[1]^{u_i}. If B has a right projective of infinite injective dimension, T is nonzero in this quotient. It follows that u_i>0 holds precisely at those i for which p_i has infinite injective dimension.

For a central extension of the scalar polynomial generator, let M=S inflated to A. The [ARC socle extension theorem](../../auslander-reiten-counterexample/notes/2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md) proves REnd_A(M)=k and RHom_A(M,A)=kh, the added central line at j. The quotient sequence then gives RHom_A(B,A)=J_A, the augmented ideal of A, as a right B-module in degree zero. Here surjectivity in the only possible higher degree is restriction of the identity to kh. Consequently id(A_A)=id_B(J_A) including infinity. Its j component is the extension of rad(e_jB) by S whose splice with e_jB→S is the polynomial generator. The polynomial class can indeed cancel the marked self-extension tail. The support obstruction above uses all primitive projectives.

## A left test using the old dimension-one injective resolutions

Because pd(S_A) is infinite, there exists a simple left B-module X for which n_q=dim Tor_q^A(S,X)>0 for unbounded q (one simple occurs infinitely often among the terms of the minimal right projective resolution). The same sequence, now tensored on its right with X, shows that B⊗ᴸ_A X has H⁰=X and H^(−q)=U^{n_(q−1)} for q≥1. For q=1 we use that W annihilates X. The left B-action is its original action on U.

Let P_i=B e_i for i≠j. It equals A e_i as a left module since W e_i=0. If id_B P_i≤1, the first-quadrant spectral sequence Ext_B^p(H^(−q)(B⊗ᴸ_A X),P_i) ⇒ Ext_A^(p+q)(X,P_i) has only columns p=0,1 and degenerates at E₂. In particular finite id_A(P_i) forces both Hom_B(U,P_i)=0 and Ext¹_B(U,P_i)=0, since n_q is positive arbitrarily far out. This test does not suppose that the self-Ext of the distinguished character remains unbounded in A.

## The 27,649-dimensional rational donor

Use B or its opposite so the character S is omitted as a right module. Both orientations work: the base is End_Γ(Γ⊕Z) up to opposite, with Γ 1-Iwanaga–Gorenstein, Z Gorenstein-projective and positive self-orthogonal. Its opposite is End_(Γᵒᵖ)(Γ*⊕Z*) with the corresponding dual Gorenstein-projectives. Ext vanishing under the GP duality follows by dualizing complete resolutions; the opposite endomorphism algebra identification uses GP biduality. The [primitive resolutions](2026-12-05-125857-primitive-injective-dimensions-and-faithful-projectives-of-the-scalar-input.md) and [faithful partial completions](2026-12-05-125649-both-regular-dimensions-for-all-faithful-partial-completions-at-the-scalar-vertex.md) establish both regular omissions, that all forty old projectives have injective dimension one on each side, and the j-projective has infinite injective dimension on each side. The derived quotient at the mark is the dual numbers in degree −1, giving Ext_B^*(S,S)=k[x], |x|=2.

1. The right-support theorem shows that finite right id(A) forces U supported entirely at j.
2. For the left regular dimension, let e be the old corner. For any left B-module Y, RHom_B(Y,B e)=RHom_(eBe)(eY,eBe). In the End-conventions choose B=End_(eBe)(eBe⊕Z)^op on the relevant side: the right adjoint of Y↦eY applied to the old regular evaluates to RHom_(eBe)(eBe⊕Z,eBe)=B e, since Z is Gorenstein-projective. The opposite convention uses Z* by GP duality as above. The left test applied to the forty old P_i gives RHom_(eBe)(eU,eBe)=0 under finite left id(A). Since D(eBe) is perfect over this IG algebra, the duality into D(eBe) implies eU=0. Thus this finiteness also requires U supported at j.
3. If U is supported at j, its B-action is scalar since jBj=k. Write m=dim U. The Cartan matrix changes by C_A=C_B+m e_j e_j^t. For B with the orientation of the 12:58 source, there is u mod 5 with C_B u=0, C_B^t u=e_j, u_j=0, and x with C_B^t x=0, C_B x=2e_j, x_j=0. The same equalities hold for C_A. Each blocks the marked primitive injective on its side from lying in the Cartan image of projectives. Transpose if using the other orientation.

We conclude that every such lift A has both regular injective dimensions infinite, for all finite U and all extension classes. In particular the scalar central lift of size 27,650 and every strictly off-diagonal elementary lift fail to be asymmetric. A prospective repair over this donor must use several right labels or a genuinely nonscalar right module.
