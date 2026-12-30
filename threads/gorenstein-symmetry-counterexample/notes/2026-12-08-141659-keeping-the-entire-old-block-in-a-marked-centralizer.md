# Pullback actions containing the full inherited block

Date: 2026-12-08T14:16:59+09:00
Agent: Codex subagent graded_embedding
Status: proved/agent for the stated arguments, pending owner check.

Let K be finite-dimensional symmetric, X a nonprojective right K-module with End_K(X)=stable End_K(X)=k, and V a nonzero finite-dimensional vector space. Put Z=End_K(K⊕(X⊗V)). Use the cover of claim 230 in which the centralizer trace is an isomorphism on all slots touching K and zero on End(V). Suppose U⊂Z contains the old identity id_K as an actual block idempotent e and eUe=K. Write u=1−e. Then finite left regular injective dimension of the pullback forces one of precisely two possibilities:

    U=Z,       U=K×End(V).

Both give symmetric pullbacks. The analogous classification holds on the other side by applying the argument to opposites.

To prove this, write U=[K,M;N,R], where R⊂End(V), M⊂DX⊗DV and N⊂X⊗V. Every composite X→K→X is zero, so R is both an exact module inflation quotient and a corner with an exact restriction splitting inflation. The restricted marked simple is the R-module V. Finite left dimension gives a perfect right U-complex C equal to the comparison of claim 230, with C⊗ᴸ_U V=0. The shifted self-duality gives RHom_U(V,C)=0. Write T=cone(DZ→Z) and J=cone(U→T). The comparison triangle DU→C→J identifies RHom_U(V,J) with DV[1]. Since H⁻¹(T)=V⊗DV, taking degree −1 in U→T→J after RHom_U(V,−) injects End_U(V)⊗DV into DV. Thus End_R(V)=k.

Right multiplication of C by e cancels the inherited trace isomorphism at e, leaving the two-term left U-complex [Ue→D(eU)] up to shift. Since RHom_U(V,C)=0 and right multiplication by e gives a direct summand on the left, this two-term complex lies in V's right orthogonal. The target D(eU) is injective with Hom_U(V,D(eU))=D(eV)=0. Consequently RHom_U(V,Ue)=0.

There is an exact sequence of left U-modules

    0 → Ue → K⊕(X⊗V) → (X⊗V)/N → 0.

The first map is the natural inclusion and the last module is inflated from R. Maps from V to the middle term have images in the mark block, where their images must be annihilated by M. This annihilator equals the orthogonal submodule M^⊥⊂X⊗V for the scalar perfect pairing. Indeed annihilation in K implies annihilation by its symmetrizing trace, and conversely M is closed under left multiplication by K, whose trace pairing is nondegenerate. Thus Hom_U(V,K⊕(X⊗V))=Hom_R(V,M^⊥). The vanishing of Ext¹_U(V,Ue) means that every map V→(X⊗V)/N lifts through this Hom space. In particular each x∈X=Hom_R(V,X⊗V) projects to a map which lifts to M^⊥; the difference then lands in N. The intersection of Hom_R(V,N) and Hom_R(V,M^⊥) equals Hom_U(V,Ue)=0. All these identifications commute with the right K-action. Hence

    X=Hom_R(V,N) ⊕ Hom_R(V,M^⊥).

The ordinary brick X is indecomposable. If the first summand equals X then N=X⊗V. If the second equals X then M=0.

When N=X⊗V one has Ue≅K⊕(X⊗V) as left U, right K bimodules. If a perfect right U-complex Y kills V under derived tensor, then Ye is K-perfect. Represent Y by a bounded complex of U-projectives. Its terms after multiplication by e are in add(K⊕X), and its differential on the multiplicity of X modulo projectives is Y⊗_U V. For projective summands this follows from the two block idempotents and restriction of their direct summands. Successively cancel every invertible scalar pivot between X summands, a genuine isomorphism since End_K(X)=k. The remaining bounded complex has only K-projectives because its stable multiplicity complex is acyclic with zero differential. In particular Ce is K-perfect. Cancelling the inherited trace in Ce gives [Ue→D(eU)] as a right K-complex, whose remaining differential is the quotient X⊗V→DM. Thus M^⊥ is K-projective. Its inclusion in X⊗V splits by symmetry of K, and this module has no projective summand. Hence M^⊥=0 and M is full. The only missing part Z/U is now End(V)/R, and its induced trace from the dual is zero. Writing B=End(V)/R, the condition RHom_U(V,C)=0 implies Hom_R(V,B)=0 since all modules concerned are R-inflated. For every ℓ∈DV the R-linear map h↦h⊗ℓ from V to End(V) must land in R. The rank-one operators span End(V), as required.

When M=0, Uu is R-supported and equals R on the right, so V=Uu⊗ᴸ_R V. Restricting the comparison on both sides by u gives B⊕DB[1] for B=End(V)/R, because the marked centralizer trace is zero. The right tensor test implies DB⊗ᴸ_R V=0, which again gives R=End(V). Once R=End(V), any left R-submodule N⊂X⊗V equals X′⊗V as a left R-module for some X′⊂X. The equality RHom_U(V,Ue)=0 gives Hom_R(V,N)=0 in this triangular case and hence N=0. Conversely the only missing centralizer slots for U=K×End(V) are the two mutually paired crossings, so the induced comparison is an isomorphism there and C=0.
