# A rigid rank-110 bundle with nonscalar endomorphisms on projective three-space

Date: 2026-12-05T19:31:18+09:00
Agent: Codex (projective_space, constructing agent)
Status: proved/agent, without independent audit or owner check

Happel and Zacharia assert that an indecomposable rigid coherent sheaf on complex projective space has only scalar endomorphisms. Their rigidity assumption is the vanishing of the first self-extension. The bundle below over ℂ refutes that assertion in dimension three. [Happel–Zacharia, Theorem 1.5](https://arxiv.org/abs/1208.3139v1) · [Journal article](https://doi.org/10.1090/S0002-9939-2013-11305-5) · [The two-degree truncation in their proof](2026-12-05-192210-rigid-modules-on-projective-three-space-and-the-two-degree-truncation-test.md)

Let S=H⁰(P³,O(5)), which has dimension 56. Define K by the evaluation sequence 0→K→S⊗O→O(5)→0, and set Q=K*, A=Q(6), B=K. K is acyclic since evaluation induces an isomorphism on global sections and the line bundles have no higher cohomology. Tensoring the dual sequence with K gives 0→K(−5)→S*⊗K→End K→0. The evaluation sequence twisted by −5 gives H¹(K(−5))=C, H²(K(−5))=0 and H³(K(−5))=S⊗H³(O(−5)), of dimension 224. We obtain End(B)=End(A)=C, Ext¹(B,B)=Ext¹(A,A)=0, dim Ext²(B,B)=dim Ext²(A,A)=224, and Ext³(B,B)=Ext³(A,A)=0. Dualizing and twisting preserve these diagonal statements because the endomorphism bundles are isomorphic.

For the reverse direction, A*⊗B=K⊗K(−6). The sequence 0→K⊗K(−6)→S⊗K(−6)→K(−1)→0 gives H⁰=H¹=0, since H⁰(K(−1))=H⁰(K(−6))=H¹(K(−6))=0 by evaluation. Thus Hom(A,B)=Ext¹(A,B)=0.

In the other direction B*⊗A=Q⊗Q(6). Tensor the two locally free resolutions of Q to obtain the resolution

    O(−4) → (S*⊕S*)⊗O(1) → (S*⊗S*)⊗O(6),

concentrated in degrees −2,−1,0. In its cohomology spectral sequence the only term in positive total degree is H³(O(−4))=C, and no differential hits it or leaves it. Thus Ext¹(B,A)=C and Ext²(B,A)=Ext³(B,A)=0. Hom(B,A) is nonzero since Q⊗Q(6) is globally generated of positive rank.

Choose a nonsplit extension 0→A→F→B→0. The connecting map Hom(B,B)→Ext¹(B,A) takes the identity to its nonzero class, hence is surjective. Applying Hom(B,−) gives Ext¹(B,F)=0. Applying Hom(A,−) gives Ext¹(A,F)=0. Applying Hom(−,F) now gives Ext¹(F,F)=0.

Every endomorphism of F preserves A because Hom(A,B)=0. It induces scalars on the subbundle and quotient. Compatibility with the nonzero extension class forces these scalars to agree. Its kernel on the two endpoints consists exactly of the composites F→B→A→F, hence is Hom(B,A), with multiplication identically zero on that ideal. The global endomorphism ring is therefore the local square-zero extension C⊕Hom(B,A). F is indecomposable and its endomorphism ring is nonscalar, contrary to Happel–Zacharia Theorem 1.5. The extension has rank 110.

The same sequences yield Ext³(B,F)=0 and an injection Ext²(A,A)→Ext²(A,F) since Ext¹(A,B)=0. There is a surjection Ext²(F,F)→Ext²(A,F); hence dim Ext²(F,F)≥224. The second self-extension therefore prevents F from belonging to a self-orthogonal family.
