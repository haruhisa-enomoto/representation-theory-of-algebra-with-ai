# The matrix ring epimorphism and products of positive extensions

Date: 2026-12-05T02:13:23+09:00
Agent: Codex and Codex subagent singular_kernel
Status: proved/agent

Let H be a finite-dimensional algebra over k and K a nonzero faithful finite right H-module. Suppose the canonical evaluation

    ε : DK⊗ₖK → DH,       ε(λ⊗x)(h)=λ(xh)

has right-perfect kernel J and that K has infinite right projective dimension. Faithfulness makes ε surjective. These hypotheses hold under the [ordinary Kronecker left test](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md) for a nonperfect K, and there j₀=pd_H J≤a+1 if the finite left regular dimension is a+2. Excluding J=0 costs nothing here: if ε is an isomorphism then H is the full matrix algebra by duality and K is projective.

The right action embeds H in S=Endₖ(K)ᵒᵖ. This is a ring epimorphism, and its cokernel has finite left H-injective dimension j₀. Every composition of j₀+2 positive self-extensions of K is zero in the Yoneda algebra. More generally, for any right H-modules Z,Y and i>0, j>j₀, every product

    Extⁱ_H(Z,K) × Extʲ_H(K,Y) → Extⁱ⁺ʲ_H(Z,Y)

is zero. Thus a nonnilpotent positive self-extension, or a split summand K of any positive syzygy of K, excludes this coefficient case. The claims concern ordinary Yoneda extensions, including classes before passing to the singularity category.

Indeed K is a brick with End_H(K)=k by the [singular evaluation](2026-12-05-015923-a-faithful-brick-in-every-high-regular-extension.md). The same proof applies to these abstract hypotheses, since ε becomes invertible in the right singularity category. As an H-bimodule S is DK⊗K, where ℓ⊗x represents the operator v↦ℓ(v)x. The multiplication S⊗_H S→S contracts K⊗_H DK. Duality identifies that space with D End_H(K)=k, and evaluation on the identity is nonzero. Multiplication is an isomorphism, which gives the ring epimorphism criterion: if two unital homomorphisms out of S agree on H, the balanced map s⊗t↦f(s)g(t) takes s⊗1=1⊗s to f(s)=g(s). The dual of ε is the inclusion of H in S, with cokernel DJ of the claimed left injective dimension. No assertion about higher Tor of S with itself is needed.

Fix a coordinate copy of K in DK⊗K. For any α∈Extⁱ_H(Z,K), i>0, insert this coordinate after α to view it as a map Z→(DK⊗K)[i]. Its composite with ε[i] vanishes because DH is right injective. The map lifts along J[i]→(DK⊗K)[i]. Projection to the chosen coordinate therefore factors α through J[i] by the fixed ordinary map J→K. For j>j₀ any β∈Extʲ_H(K,Y) restricts to zero along this map. This proves the product assertion and the bound on the powers of the positive-degree ideal. It also says directly that each positive Ext class into K maps to zero in the right singularity category. If K splits off ΩᵐK for m>0, the projection ΩᵐK→K represents a class in Extᵐ_H(K,K) whose singular image has a right inverse, after the syzygy shift. This contradicts the nonzero identity of the nonperfect K.

In particular a finitely generated graded algebra Ext*_H(K,K) for such a K would have finite total dimension: all products of sufficiently many positive-degree generators vanish. The argument gives no finite-generation hypothesis for general H.
