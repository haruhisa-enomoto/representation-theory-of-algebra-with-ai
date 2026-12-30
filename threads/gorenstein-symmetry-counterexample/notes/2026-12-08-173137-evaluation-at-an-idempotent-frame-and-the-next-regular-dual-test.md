# Evaluation at an idempotent frame and the missing inherited condition

Date: 2026-12-08T17:31:37+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent, without independent or owner check.

Let R be finite dimensional, take an idempotent e, write A=eRe and N=D(Re), and use the left A, right R actions on N. Define

    T=[R,0;N,A],       V=T h,       Λ=T⋉DV,

where h is the old R idempotent of T and g the new A idempotent. The right T-action on V factors through T→R via the ordinary right R-action on the column (R,N). This specifies a split two-layer ordinary algebra.

The bar test for finiteness of id(Λ_Λ) starts with left perfection of V and the evaluation cone E=cone(DV⊗ᴸ_T V→DT), then requires left perfection of all successive tensors by DV and their eventual vanishing. Here V is left projective. Dualizing the left evaluation gives exactly T→End_T(Th)ᵒᵖ=R via right action. Its kernel is gT. Thus E=D(gT) in degree zero with the usual cone convention. All end terms have their given outside T-actions.

In right-module notation define Ψ(X)=RHom_(right T)(DV,X). It is the scalar dual of the next left bar tensor on DX. Its right T-action factors through R. A right T-module is a pair (X_R,Y_A) with incidence Y⊗_A N→X. As a right T-module, DV=(DR,Re) with incidence Re⊗_A N→DR given by evaluation, and gT=(N,A) with incidence the identity. The derived Hom fibre of triples consequently gives

    Ψ(gT) ≅ RHom_R(DR,N) ≅ eR.

Indeed its other source term RHom_A(Re,A) maps isomorphically to its target RHom_A(Re,REnd_R(N)) because N is right R-injective and its left A-action gives the whole endomorphism ring. The indicated first term is therefore a quasi-isomorphism by projection from the fibre, including its outside right R-action.

For an old-supported right R-module S one obtains

    Ψ(S) = fib( RHom_R(DR,S) → RHom_A(Re,RHom_R(N,S)) ).

On S=D(Rj)=I_j this is the fibre of jR→RHom_A(Re,jRe), the derived unit of restriction to e. These formulas use right modules for both inner Hom categories. The source is jR because the target R-injective represents the j-component dual.

The first required left T-complex D(gT) is itself projective. Its old part is Re and its new part DA, and the canonical incidence N⊗_R Re→DA identifies N e=D(eRe) with DA. Thus D(gT)=Th⊗_R Re.

There is an independent condition at the next term. Suppose eR≅D(Rf) as right R-modules for some f. Then D(eR) is the old-supported left T-module Rf. Its projective old induction has kernel (0,N⊗_R Rf)=(0,D(fRe)). The kernel is left T-perfect if and only if D(fRe) is left A-perfect, since the fully faithful new inflation preserves projectives and restriction detects their perfectness. In particular finite injective dimension of eR over R alone does not suffice for this bar term.

If Ψ(eR)=0 as well, the unit identifies fR with RHom_A(Re,fRe). If the preceding perfection condition holds, then fRe has finite injective dimension as a right A-module. Coinducing its finite A-injective resolution gives an R-injective resolution: for i in e the right A-injective D(Ai) coinduces to D(Ri). Thus fR has finite right injective dimension. This rules out simultaneous two-step extinction and perfection whenever fR contains a right projective of infinite injective dimension.

For the concrete R=End_B(B⊕I_v), with B=End_K(K⊕X) on right modules and the scalar stable brick X positive-self-orthogonal, write p for the old B-projective at v and q for the new B-injective I_v. The projectives P_i for inherited old i are fixed projective-injectives, P_q=I_p, and P_p is the remaining right projective. Taking e=1−p gives f=1−q. The periodic right simple S_p is Gorenstein-projective and its only nonzero regular Hom is at P_q. Thus jR is e-local for each j in f: for the derived unit its cone has cohomology supported at S_p and RHom_R(S_p,jR)=0. This last orthogonality extends to all complexes supported at the vertex by bounded truncations and homotopy colimits. The failure is precisely the preceding perfection condition. The algebra A=eRe is End_B(DB)≅B, and fRe is Hom_B(DB,B)≅B as a right A-module by the gendo-symmetric trace. Thus D(fRe) has infinite left A-projective dimension.

Opposite finiteness of Λ requires V right T-perfect. Here its right T-action is old-supported, where induction along the old right projective hT=R preserves and detects perfection. Consequently this condition would make N_R perfect. For the displayed R, N includes its right injective I_q of infinite projective dimension, so the opposite regular dimension is infinite too.
