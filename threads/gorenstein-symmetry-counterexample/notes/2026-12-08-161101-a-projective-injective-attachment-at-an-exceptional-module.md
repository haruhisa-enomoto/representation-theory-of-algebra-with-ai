# A projective-injective attachment and its exceptional-module criterion

Date: 2026-12-08T16:11:01+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent, without independent or owner check.

Let A be a finite-dimensional k-algebra and H a nonzero finite-dimensional left A-module. Put

    T = [A,H;0,k],       B = [A,H;DH,k[ε]/(ε²)].

The product (DH)H is scalar evaluation times ε, H(DH)=0, and ε kills the crossing modules. The new primitive q in B is projective-injective. As an algebra B is T⋉X with X=S⊗DP, where P=Te_q=(H,k), S=(0,k), and P→S is the top. Indeed the q-row of X has old component DH and last component kε, and the right T-action on this row is exactly the dual of the left action on the q-column P. The left T-action factors through S. In particular DX=P⊗DS is projective on both sides since S is left injective.

**Exceptional case (proved/agent).** Suppose End_A(H)=k and Ext_A^{>0}(H,H)=0. Let C=cone(A→End_k H) with the actual representation map and its A-bimodule structure. The left regular injective dimension of B is finite precisely when C has finite injective dimension as a left A-complex and at least one of id_A H<∞, RHom_A(H,A)=0 holds. The right-hand criterion is obtained by applying the statement over Aᵒᵖ to DH.

The triangular sequence 0→jH→P→S→0 gives RHom_T(S,P)=0, since RHom_T(P,P)=k→RHom_T(jH,P)=RHom_A(H,H) is the identity on degree zero. Thus X⊗ᴸ_T X=0. For a split square-zero algebra the relative bar for (DB)⊗ᴸ_B T has DX in weight zero and, up to cohomological shifts, K⊗ᴸ_T X^n at successive weights, where K=cone(DX⊗ᴸ_T X→DT) uses the right evaluation. This follows by grouping the ordinary bar terms by the number of X letters: internal X products vanish, and only DX⊗X→DT acts in the coefficient. A right B-complex is perfect exactly when its base change to T is right T-perfect in this bounded-above, finite-dimensional setting. One direction is induction and the converse is seen by reducing a minimal right-projective resolution: all simples factor through T, so perfect base change bounds the simple Betti terms. Here there are just K and K⊗ᴸ_T X in addition to DX.

The right evaluation is the dual of the left action of T on P, giving DX⊗_T X=P⊗DP→DT. The row at the new left primitive q is an isomorphism DP→DP. On restricting the old-left rows to old-right A, the map is the dual of A→End_k H. Both terms of K are ordinary finite-dimensional modules. In a right triangular diagram, a bounded complex is perfect precisely when its old restriction Y is A-perfect and the cone of Y⊗ᴸ_A H→its new component is a perfect k-complex. The second condition is automatic here once Y is A-perfect. Therefore K is right T-perfect precisely when DC is right A-perfect.

All factors of K⊗ᴸ_T X are shifts of DP, one for each nonzero vector-space cohomology of K⊗ᴸ_T S. Dualizing, this latter complex is RHom_T(S,DK), where DK is the fibre, up to the global cone convention, of T→End_k P. Since RHom_T(S,P)=0, its vanishing is equivalent to RHom_T(S,T)=0. The q-row vanishes and each old column RHom_T(S,jAe_i) equals RHom_A(H,Ae_i)[−1], again by 0→jH→P→S→0. Finally DP is right T-perfect precisely when DH is right A-perfect, by the same triangular diagram criterion. This proves the criterion.

If C has finite left injective dimension and H has finite left injective dimension, A does too by the representation triangle. Thus, except when the old algebra is itself asymmetric, a first counterexample through this construction requires a nonzero exceptional H with RHom_A(H,A)=0 and infinite left injective dimension, with C left-injective-perfect. At a scalar character this last condition is finite left injective dimension of the augmentation ideal. The sidedness is the same as the regular-null condition here.

For a brick H with positive self-Ext the split coefficient has persistent powers. In fact X²≅S⊗D RHom_T(S,P)⊗DP, with RHom_T(S,P)=fib(k→REnd_A(H)). Thus in addition to DC being right-perfect, finite left dimension requires K⊗ᴸ_T S=0. The evaluation is still the same dual of T→End_k(P), so the new condition compares RHom_T(S,T) to RHom_T(S,P)⊗DP. Its old-right components are the positive-self-Ext part of RHom_A(H,A)→REnd_A(H)⊗DH using the actual derived action. This description does not presume vanishing of the comparison.
