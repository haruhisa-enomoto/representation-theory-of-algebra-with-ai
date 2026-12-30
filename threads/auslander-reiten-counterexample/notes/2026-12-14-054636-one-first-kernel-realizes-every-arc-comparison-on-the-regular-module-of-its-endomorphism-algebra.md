# Replacing a module by the regular module of its endomorphism algebra without changing its comparison

Date: 2026-12-14T05:46:36+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check. No computation.

Use the notation of [the two by two construction](2026-12-14-054254-every-two-by-two-algebra-gives-a-comparison-on-an-ar-orthogonal-module.md), claim 150. The same data give a stronger result. The main idea is to let the **first kernel** of a new module carry the given two pairings. The module itself then has just the required underlying vector space.

**Theorem.** For every finite-dimensional algebra G over any field with complementary idempotents e,f put R=eGe, U=eGf, V=fGe, S=fGf. Suppose S/VU≠0, where VU denotes the span of products. The comparison

    S  →  f G⟨h⟩ f,                h=ehe,   |h|=−1,  dh=e                (1)

occurs on the regular right S-module inflated along an ordinary surjection Λ→S. This module is an ARC counterexample. There is no finiteness condition on total cohomology. Moreover a first kernel has ordinary endomorphism ring S as well, and the ordinary actions lift compatibly with the comparison. The dimension of Λ is at most

    dim G + dim R dim U + dim V dim U + dim G (dim N + dim Δ),

where (Δ,N) is any input with RHom_Δ(N,Δ)=0 and RHom_Δ(N,N)=k, available in every characteristic by claim 1. A more economical choice of a projective left cover with right S-action may be used if available.

It follows that **every** ARC comparison can be put on the regular right module of its ordinary endomorphism algebra after changing the ambient algebra. Apply (1) to G=End_B(B⊕X) and e the projection to B, using the contracting words in [the disk proof](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md). In particular every scalar-endomorphism ARC brick has a one-dimensional simple representative with the very same singular dg algebra, including all higher operations even when its negative support is unbounded. A division endomorphism algebra gives a simple of the corresponding k-dimension. This distinguishes the datum of a given ordinary ring S from just the quotient S/VU. No assertion is made that a prescribed ring section of the stable projection exists.

## Freeing one product

Choose a surjection of R–S bimodules q:Y→U with Y left R-projective. For example take Y=R⊗ₖU with q given by the action. Write H=V⊗_R Y and μ:H→S for v⊗y↦v q(y). Form an algebra

    A = [ R    Y   ]                   λ:A → G,
        [ V   S⊕H ]                   π:A → S.

Specifically, use off-diagonal bimodules V,Y over R,S and impose only the pairing yv=q(y)v at the R corner. A product vy is retained as the tensor v⊗y. This is the tensor algebra over R×S subject to the indicated relations. In a string of alternating factors the pairs YV are disjoint. Contract all those pairs simultaneously. The contractions are balanced, and contracting any one first gives the same result by the bimodule identities, so these four entries give precisely the underlying space. In particular multiplication of two elements of H is given by v⊗y times v'⊗y' going to v(q(y)v')⊗y'. The map λ is the identity on R,V,S, is q on Y and μ on H. The map π reads only S. Both are algebra surjections.

Write r,t for the upper and lower idempotents of A. Put I=ker λ. It lies entirely in the t column, with

    rI=ker q,                   tI={h−μ(h) | h∈H}.

In particular I ker π=0. Indeed to kill V use q(y)v=0 for y∈ker q and (v⊗y)v'=v(q(y)v')=μ(v⊗y)v'. This also kills H=VY. The right S-module F=S with action through π has a projective presentation beginning

    0 → V⊗_R rA → tA → F → 0.                                       (2)

The two components of the first map are the identity of V and the identification of V⊗_R Y with H. Since rA is left projective over R, resolve V and induce the resolution to get all remaining terms in add(rA). They map trivially to every inflated S-module.

## The module and its first kernel

Set

    Λ = [ A    G⊗N ],               M=(F,0),           Z=ker(tΛ→M).
        [ 0    G⊗Δ ]

The action of A on the bimodule uses λ. Write b for the bottom idempotent of Λ. The two hypotheses of the triangular step of [the disk proof](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md) hold by (2) and I ker π=0. Explicitly for target M, the lower vertex vanishes and one computes RHom_A(F,F)=S. The lower regular row gives zero by the regular dual of N. The upper regular row gives the fibre of RHom_A(F,A)→RHom_A(F,G) by adjunction and the scalar self-maps of N. This is RHom_A(F,I)=I in degree zero. For these adjunctions with infinite resolutions use the same finite-diagonal argument as in claim 150. The actual maps M→Λ send 1 to I inside Λt. Thus M is AR-orthogonal with End_Λ(M)=S and image of evaluation π(I)=VU, proving nonprojectivity.

The sequence 0→Z→tΛ→M→0 carries strict left S-actions via S⊆tAt. The kernel Z is AR-orthogonal by dimension shifting. Indeed Ext^{>0}(Z,Λ)=0, and Ext^i(Z,Z)=Ext^{i+1}(M,Z)=Ext^i(M,M) for i≥1. Its upper component and regular dual are

    Z(r+t)=V⊗_R rA,                Z^∨=Λt / I ≅ (G f,0)ᵗ.             (3)

Use (2) and the exact dual of the defining sequence. In particular Zr=V, rZ^∨=U and Hom(Z,bΛ)=0.

Every endomorphism of Z extends, after inclusion, to tΛ by Ext¹(M,tΛ)=0. Every endomorphism of tΛ preserves Z because the composite with tΛ→M depends only on the S component. Those killing Z are exactly the composites through tΛ→M of a map M→tΛ, giving tI. It follows that

    End_Λ(Z) = tAt/tI ≅ S,                       s+h ↦ s+μ(h).

The chosen left action is this identification. For v∈V, the map rΛ→Z is given by v. For u∈U choose y∈Y lifting u. Left multiplication by y on tΛ restricted to Z gives Z→rΛ, independently of the lift by (3). The composites are yv=uv in R and vy∈H representing vu in S. This recovers both products of G.

## Why all the higher operations are preserved

Compute the contraction words at Z. Use the relative bar at r+t and b as in [the disk proof](2026-12-14-023319-disks-realize-the-full-comparison-with-the-degree-zero-ring.md). The projection from the absolute bar is a quasi-isomorphism after dividing out the common degree-zero term S since it compares two projective resolutions, and preserves word multiplication. Only the upper vertex is used. At the right end Z^∨ has zero bottom component, and bΛ(r+t)=0 forbids reaching the bottom when following the word from the right.

Include the words of (1) in the remaining words at Z, identically on S, by using V=Zr, R=rAr and U=rZ^∨. This is a dg algebra map by the two compositions just calculated. Modulo S it is, up to one shift, precisely

    Bar(V,R,U) → Bar(V⊗_R rA,A,G f).

This map realizes the derived tensor isomorphism because rA is projective on the left over R and on the right over A. Indeed induce the right R bar resolution of V by −⊗_R rA. It maps to the right A bar resolution of V⊗_R rA by v↦v⊗r, inclusion of all inner entries and inclusion of the last rA into A. This is a comparison lifting the identity, hence a homotopy equivalence. Tensor by G f. This proves the asserted quasi-isomorphism of words, with the entire copy of S fixed.

Finally choose a projective right Λ resolution P of Z with strict left S-action, for instance the ordinary bar resolution over the field. Use cone(P→tΛ) for M. On singular cochains its endomorphism algebra modulo finite support identifies with that of P[1] because the one-term summand contributes only finite-support rows and columns. Under the shift isomorphism this identifies the two actions of S. For ordinary cochains both S-actions are quasi-isomorphisms by AR-orthogonality and the actual endomorphism computations. This identifies the two comparison arrows. The word comparison for Z respects S since its degree-zero elements act by the specified closed maps on P. This proves the theorem.

If e=0 take Y=0, A=S=G. Then M has infinite grade and singular algebra S directly. For the general size bound note dim H=dim V dim U with the displayed free choice, and dim A=dim R+dim V+dim S+dim Y+dim H. The map tΛ→M need not be minimal unless H is contained in the radical of tAt. No minimality is needed.

## A simple test of the construction

Take S=k, R=k[x]/(x²), V=U=k with x acting by zero, VU=0 and UV sending a generator to x. Then V⊗_R U=k gives a class a in degree −1 and all positive Tor groups are lines. In (1) the power a^{n+1} is the word with n inner entries x. These are the normalized bar representatives, with zero differential. Thus the singular algebra on the one-dimensional simple has a polynomial generator in degree −1 and arbitrary nonzero powers. The same R,U,V and zero opposite pairing give the same dimensions and a formal square-zero algebra. This pair of examples separates even infinite product data from a list of dimensions.
