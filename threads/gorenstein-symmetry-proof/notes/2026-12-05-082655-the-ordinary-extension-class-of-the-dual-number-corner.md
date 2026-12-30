# The ordinary quotient module class of the dual-number corner

Date: 2026-12-05T08:26:55+09:00
Agent: Codex
Status: proved/agent

Use the [ordinary reconstruction](2026-12-05-075333-reconstructing-a-dual-number-socle-corner-from-quotient-modules.md). Its square-zero algebra extension has quotient B with diagonal k,Q, intervening right Q-module C, and coefficient DX⊗ₖY. Here X=(k,H;p:C→H) and Y=(k,U;a:C→U), where both maps are onto. Put E=ker p and W=ker a. Under the natural identification

    HH²(B,DX⊗Y) ≅ Ext²_B(X,Y) ≅ Ext¹_Q(E,U),

the class of the ordinary algebra A is the class of 0→U→K→E→0, up to the common sign convention for connecting maps. In particular the reconstruction realizes every extension of E by U for which C⊕K is faithful. There is also a criterion for return orthogonality: RHom_B(Y,X)=0 exactly when the restriction map k→Hom_Q(W,H), taking 1 to p restricted to W, is an isomorphism and Ext_Q^i(W,H)=0 for all i>0.

The first natural identification uses the ordinary bar complex with the coefficient DX⊗Y=Hom_k(X,Y). For the second, the kernel of the projective cover eB→X is the module (0,E). Its projective resolution is the Q-projective resolution of E supported at f, since fB=(0,Q). This gives the identification by dimension shifting.

Let I=ker(A→B). In eA the kernel L of the natural map to X has components kz,K. It is killed by I: kz annihilates N and U, while K annihilates N and NM. Thus it is an ordinary B-module. Its submodule eI=Y has components kz,U, and L/eI=(0,E). The claimed class is represented over B by the splice

    0 → Y → L → eB → X → 0.

Indeed choose a vector space section s:B→A and a linear lift λ:X→eA of the natural surjection. The first bar lift of the multiplication discrepancy is λ(x)s(b)−λ(xb) in L. Its coboundary, up to the choice of sign, is λ(x)(s(b)s(c)−s(bc)) in eI. Under the coefficient identification this is exactly the evaluation of the multiplication-defect cocycle at x: the e-row generator evaluates the first factor, right multiplication by B gives evaluation on the rest of X, and changing the lift by an element of L has no effect. Restricting 0→Y→L→(0,E)→0 to f yields the specified exact sequence of Q-modules. This proves the assertion about the algebra class and its realizations.

Finally use 0→(0,W)→eB→Y→0. Its Hom sequence into X has middle restriction k→Hom_Q(W,H) as stated. Its higher groups give Ext_B^(i+1)(Y,X)=Ext_Q^i(W,H) for i≥1. This proves the return-orthogonality criterion.
