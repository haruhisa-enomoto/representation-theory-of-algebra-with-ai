# The symmetric quotient and its corner recover the same category of mixed complexes

Date: 2026-12-08T12:26:32+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Take a finite-dimensional symmetric algebra E over a field, an idempotent e, and a homological quotient q:E→R=E/I with I=EeE. Write F=eEe, M=Ee as a right F-module and J=ann_E(I). Then

    Ext_F^{>0}(M,M)=0,                  End_F(M)≅E/J,
    stable End_F(M)≅R/q(J),             J≅D R as E-bimodules.

Here D is k-linear duality. Both F and E are symmetric. If R is not a direct block factor then both the inflated R over E and M over F are nonprojective and self-orthogonal. In particular this construction moves the symmetric counterexample to a corner algebra. It identifies its stable end ring using multiplication and the original symmetrizing trace.

The [normalized symmetric quotients](2026-12-08-111035-homological-quotients-onto-arbitrary-trivial-extensions-over-every-field.md) satisfy q(J)=0 and admit a unital algebra section. Assuming these two conditions, put Λ=End_F(M)=E/J. Then the derived quotient has the explicit augmented dg algebra

    Λ//e ≃ R⋉DR[1].

The dual bimodule is in degree −1 with zero square. Restriction embeds D(R⋉DR[1]) in D(Λ) as the complexes Z with Ze acyclic, and every such Z has zero entire regular dual over Λ. At the same time per(R⋉DR[1]) is exactly the [stable thick category of R over E](2026-12-08-114503-a-faithful-bounded-derived-category-inside-a-symmetric-stable-category.md). This identifies an actual stable piece of the symmetric algebra with the perfect objects of the dg quotient of a smaller ordinary algebra. If R is symmetric, the quotient is R⊗Λ_k(u), |u|=−1, and all finite right R-modules U,V inflated to Λ satisfy

    Ext*_Λ(U,V) ≅ Ext*_R(U,V)⊗k[t₂],

with the usual compositions and zero regular dual on U. This applies over every field to every trivial-extension target R=T(D₀). In particular for R=k[δ]/δ² its scalar simple is a regular-null ordinary simple with associative Yoneda algebra k[x₁,t₂]; x₁² is nonzero also in odd characteristic. The right regular R gives R[t₂]. The source for an arbitrary target is tied to the stated symmetric quotient hypotheses.

## The trace calculates both annihilators and endomorphisms

A symmetrizing trace τ pairs any opposite two corners nondegenerately. The orthogonal complement of I is its two-sided annihilator: if τ(yI)=0 then τ(yIz)=0 for every z and hence yI=0 by nondegeneracy; cyclicity gives Iy=0 as well. Thus J≅DR. Also Hom_E(R,E)=J by the value on 1. The corners identify eE with D(Ee) as an F–E-bimodule. Homologicality, or equivalently the [stratifying-ideal criterion](2026-12-08-121706-the-two-dimensional-module-is-the-universal-deformation-of-its-simple.md), gives the bimodule quasi-isomorphism Ee⊗ᴸ_F eE→I. Its positive Tor vanishing dualizes to the asserted Ext_F vanishing. Dualize the ordinary multiplication isomorphism to get

    End_F(Ee)=D(Ee⊗_F eE)=D I≅E/J.

These identifications take b in E to left multiplication by b on Ee: for x∈Ee and y∈eE the pairing is τ(bxy). Hence the quotient is an isomorphism of algebras with these right-module conventions. The summand corresponding to e in M is the regular module F. All finite projectives are summands of finite sums of F, so the ideal of maps through projectives in End_F(M) is precisely ΛeΛ. Taking its quotient gives E/(I+J). The isomorphism F≅DF is the restricted trace pairing. If M were projective over F, I=M⊗_F eE would be projective over E on the right. Since projectives over E are injective, I→E would split, making R projective. The [block criterion](2026-12-08-121706-the-two-dimensional-module-is-the-universal-deformation-of-its-simple.md) gives the nonprojectivity statement.

## The ordinary quotient and the universal nonunital extension

Under q(J)=0 one has J⊂I; e annihilates J on both sides. Thus Λ→R has ideal Ī=I/J, and Λe=Ee, eΛ=eE and eΛe=F. Its derived idempotent-quotient triangle reads

    I≃Λe⊗ᴸ_F eΛ → Λ → Λ//e.

The first arrow is I→E→E/J. Its kernel J and cokernel R are the only cohomology of Λ//e, in degrees −1 and 0 respectively. A unital section of q embeds R in Λ and hence in a dg model for Λ//e. In the nonpositive truncation discard degrees below −1 and their boundaries in degree −1. The strict copy of R and the −1 cycles give the dg subalgebra R⋉J[1], inducing the identity on cohomology. Its bimodule actions are the natural actions on J=DR. The equivalence of derived categories with the e-acyclic complexes is the standard idempotent localization.

The nonunital ideal itself satisfies

    Ī⊗_Λ Ī ≅ Λe⊗_F eΛ ≅ I.

The first is the [balanced square formula](2026-12-08-114503-quillens-universal-central-extension-of-the-augmentation-ideal-gives-the-counterexample.md) for an idempotent ideal and the second is the stratifying isomorphism. The product map back to Ī is I→I/J, with annihilating kernel J. Thus the extension along this corner is literally Quillen’s universal central extension of the perfect nonunital ideal, now with DR as its kernel. With the chosen algebra section, E is recovered from the split Λ→R by replacing Ī with its balanced square and keeping the induced two R-actions. When the quotient is k this is the familiar unitization.

Since Ext_F^{>0}(M,M)=0 and Λ=End_F(M), the coinduced right Λ-module RHom_F(Λe,Λe) is quasi-isomorphic to Λ, naturally for its action by precomposition. Here Λe≅M. Therefore

    RHom_Λ(Z,Λ) ≃ RHom_F(Ze,M)

also for unbounded complexes. This proves regular-nullity throughout the embedded category. When R is symmetric identify DR with R using a trace. For finite R-modules, tensor a projective resolution of U over R with the usual free resolution of k over Λ_k(u). Künneth and the terminal-letter comparison for the exterior generator give Ext_R(U,V)⊗k[t₂] as stated. Each degree has only finitely many summands; for U=V this is an algebra isomorphism. In our trivial-extension quotients an algebra section sends d∈D₀ to 1⊗d and a dual element φ∈DD₀ to λ⊗φ, where λ∈DA takes the normalized socle element h to 1. The scalar quotient with a square-zero radical similarly has a section by lifting the radical into a dual square-zero summand. The trace-annihilator hypothesis in these examples is exactly the vanishing of Hom_E(R,E)→Hom_E(R,R) previously proved for them.

Chen, Fang and Xi relate symmetric stratifications and self-orthogonal modules by mirror-reflective algebras; in particular arXiv:2211.08037v2, arxiv-source.tex lines 285–319, gives their stratifying-ideal test. The [earlier explicit mirror calculation](2026-12-06-165936-d2-trivial-extension-resolution-and-symmetric-stratifying-recollements.md) describes the corresponding construction from a symmetric brick. The statements above start from the surjective symmetric quotient, identify the annihilator algebra and its dg quotient, and apply to nonsemisimple quotient rings. [Chen, Fang and Xi](https://arxiv.org/abs/2211.08037v2).
