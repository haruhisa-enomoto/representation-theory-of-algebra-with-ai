# A faithful dual-ideal action with nonsplit image and its regular obstruction

Date: 2026-11-18T12:04:15+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the [source construction](2026-11-18-120212-reverse-source-pairings-are-modules-over-a-tensor-square-zero-dual-ideal.md) one can achieve graded determinant one, a surjective reverse pairing and a nonsplit image (D J)M inside M simultaneously. The example has dimension 2362 over ℚ. Its source is projective-injective on both sides and all the other primitive projectives have infinite injective dimension on each side. More generally, a copy of the old regular module as a summand of M/(D J)M forces all five old right regular dimensions to be infinite, regardless of how the rest is attached.

## A projective summand in the quotient

Put N=(D J)M. If the old left regular Γ is a direct summand of M/N, lift it by projectivity. The lifted copy is a direct summand of M, since the projection M→Γ retracts the lift, and the complement contains N. Its dual DΓ is therefore an unused direct summand on the second arm of β: every operator in D J has image in N.

Use the argument for unused second arms in the [source pairing calculation](2026-11-18-120032-the-reverse-pairing-in-a-source-attachment-and-a-surjection-onto-the-entire-old-ideal.md). The field summand DΓ⊗_Γ^L Γ in F(iM) has a nonzero kernel under trace to k since dim End_Γ(Γ)=80. A shift of the source simple S splits from FS. For the five old regular evaluations, the Euler characteristics of RHom(D(e_aJ),Γ) are, in ascending vertex order,

    (2180,7704,10304,6184,1404).

This is (G·1)ᵀG⁻¹J_cᵀ. Each regular cone contains a shift of S and survives forever. This requires only the stated summand in the quotient. In particular a faithful action obtained by evaluating ξ∈D J on a regular generator cannot give a finite right side by modifying extensions on the other quotient summands.

## A faithful nonsplit action

Write T'=D J e₄=D(e₄J), with two dimensions at each of vertices four and three. The z arrow is invertible and the exterior e,f,h arrows generate the matrix algebra on either of its two-dimensional spaces after identifying them by z. This follows from the right-projective presentation of e₄J: multiplication of w₄ by an exterior generator x identifies its row-four image with b₄D_x, and z gives the identity. Hence T' is a brick. Its five-arrow Kronecker Euler characteristic is −12 and higher extensions into T' vanish by its two-row support. Thus Ext¹(T',T') has dimension 13. Fix any nonsplit self-extension 0→T'→T̂→T'→0.

Inside D J as a left module write D J=N₀⊕T', separating its last right idempotent. Let W be semisimple of dimension vector (29,204,299,140,0). Take

    M = Γ ⊕ N₀ ⊕ T̂ ⊕ W,        N = N₀ ⊕ T' ⊂ N₀ ⊕ T̂,
    P = M/N = Γ ⊕ T' ⊕ W.

Choose h:(D J)⊗_Γ P→N to be ordinary multiplication on the Γ summand and zero on the other two. Since N≅D J, evaluating any ξ on 1∈Γ returns ξ itself. The action is faithful on D J and β maps onto J. The inclusion N→M is nonsplit. A retraction, restricted to T̂ and followed by projection onto T', would split the chosen self-extension.

The vectors of Γ and D J are (31,26,16,6,1) and (4,24,64,104,60), respectively. Thus dim M=(1,2,1,0,0)+63(1,4,6,4,1), just as in the [previous surjective example](2026-11-18-120032-the-reverse-pairing-in-a-source-attachment-and-a-surjection-onto-the-entire-old-ideal.md), and the graded determinant is one. The total dimension is 2362 and R/RfR=Γ. The source pairing still identifies fR with D(Rf).

The regular quotient summand above proves infinite injective dimension of all five old right projectives. On the first arm of β the summand W is unused because h is zero on it. Passing to the opposite algebra and reflecting Γ gives the unused second arm with reversed vector (0,140,299,204,29). Its endomorphism space has dimension greater than one and its Euler row against the old regular tests is (−1688,−6110,−8382,−5154,−1194). The trace and persistence argument therefore gives the same five infinities on the left. Nonsplitting of the whole image has been achieved even though individual quotient and kernel components continue to affect the resolutions.

## Designing a nonsplit action without a regular quotient summand

There is a direct test for a proposed quotient P of projective dimension at most one over Γ. The largest possible image in the [dual-ideal description](2026-11-18-120212-reverse-source-pairings-are-modules-over-a-tensor-square-zero-dual-ideal.md) is N_max=D J⊗_Γ P, with its identity attaching map. Then

    D Ext¹_Γ(P,N_max) ≅ Hom_Γ(P,Tor₁^Γ(J,P)).

Indeed take a projective resolution 0→P₁→P₀→P→0. For any finite old projective Q there is a natural identification

    D Hom_Γ(Q,D J⊗_Γ P) = Hom_Γ(P,J⊗_Γ Q).

For Q=Γe_i this is ordinary tensor–Hom duality, and it extends by direct sums and idempotents. Dualizing the cokernel that computes Ext¹(P,N_max) therefore gives the kernel on Hom(P,J⊗P₁)→Hom(P,J⊗P₀), which is the asserted group by left exactness. For any quotient N of N_max, Ext¹(P,N_max) surjects onto Ext¹(P,N), since pd P≤1. Thus a nonsplit image is possible for some choice of N exactly when the displayed Hom is nonzero. This criterion concerns the image extension and makes no finiteness assertion for the new regular module.

## Canonical implications

A faithful dual-ideal action and a nonsplit image suffice to realize a nonzero reverse pairing with the required graded Euler classes. For a finite right regular side the quotient cannot contain the old regular projective generator. For quotients of old projective dimension one, a map into their first J-Tor is precisely what permits a nonsplit image in this approach.
