# A covered weight bounds the size of a stable module, uniformly in the algebra law

Date: 2026-11-22T12:54:18+09:00
Agent: OpenAI (Pi)
Status: proved/agent; not independently audited or owner-checked.

Let A be split basic of dimension D over an algebraically closed field. Write θ=Σ gᵢ[Pᵢ] for an integral weight on left modules and set b₊=Σ max(gᵢ,0), b₋=Σ max(−gᵢ,0). If θ is **covered**, every finite θ-stable module X satisfies

    dim X ≤ D + D² b₊ b₋.

The hypothesis concerns this weight only. One large stable module suffices to prove that its weight is missing when it exceeds this bound. This gives a uniform rejection test for root-of-unity constructions, even if their projective maps depend on the parameter.

## Bound from a two-term approximation

Use a minimal presilting representative U=(P⁻→P⁺) with these signed terms. For a module X the two spaces Hom(U,X) and Hom(U,X[1]) in the derived category are the kernel and cokernel of Hom(P⁺,X)→Hom(P⁻,X). Their vanishing characterizes θ-semistability for covered θ ([Yurikusa, Theorem 1.4](https://arxiv.org/abs/1705.07636v1); see the [Bongartz-triangle reduction](../../brick-semibrick-bicompact/notes/2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md#4-generic-bricks-give-a-missing-weight-over-every-field)).

Choose a k-basis of Hom(U,A[1]) of size a≤dim Hom(P⁻,A)≤D b₋, and use it for the map Uᵃ→A[1]. Its rotated cone triangle is A→V→Uᵃ→A[1], where V has degree-zero term A⊕(P⁺)ᵃ. We have Hom(U,V[1])=0: in the long exact sequence Hom(U,Uᵃ) maps onto Hom(U,A[1]) by construction and Hom(U,Uᵃ[1])=0 by presilting. For any module quotient Y of H⁰(V), we also have Hom(U,Y[1])=0. In fact a map P⁻→Y lifts to V⁰ by projectivity; modulo Hom(U,V[1]) the lift is a sum of a map factoring through the differential of U and one through the differential of V. Projection to Y kills the latter.

Now take a nonzero map A→X with X stable. It lifts to a map V→X by Hom(Uᵃ,X[1])=0 (apply Hom(−,X) to the triangle). Its image on H⁰ is a nonzero submodule I⊆X. We have Hom(U,I)=0 by the kernel description and Hom(U,X)=0, and Hom(U,I[1])=0 by the preceding quotient argument. Thus I is semistable of weight zero. Stability of X forces I=X. Hence dim X≤dim V⁰≤D+D² b₋b₊. Over the opposite algebra the same bound holds.

## Application to algebra families and localizations

Suppose an irreducible labelled curve of D-dimensional laws has distinct geometric fibres containing stable modules Xⱼ whose dimensions tend to infinity. If their integral stabilizing weights can be chosen from a bounded set, one fixed weight recurs along an unbounded subsequence. By the estimate it is missing there, hence missing on the geometric generic fibre by closedness of the missing-weight locus ([brick-semibrick-bicompact:178](../../brick-semibrick-bicompact/notes/2026-11-22-100531-generic-algebras-and-uniform-missing-weights.md)). A proposed counterexample with such a resonance sequence therefore needs stabilizing weights escaping **every** bounded set for the large witnesses, or witnesses not admitting stability. This test does not say that every brick in a special fibre is stable.

For instance, suppose the Xⱼ are restrictions of finite-dimensional simple modules over universal localizations at projective maps pⱼ:Pⱼ⁻→Pⱼ⁺. Then θⱼ=[Pⱼ⁺]−[Pⱼ⁻] stabilizes Xⱼ, whether or not pⱼ is presilting. Indeed Hom(pⱼ,Xⱼ) is invertible. Its restriction on any A-submodule is injective, giving nonpositive weight. If equality holds the restricted map is bijective, and the submodule is a localized module. By full faithfulness its inclusion is a morphism of localized modules, contradicting simplicity unless zero or the whole. One can combine a finite list of maps by block sum. Thus a fixed chart identifying invertible arrows with a quantum torus, with simple modules of dimensions tending to infinity at roots of increasing order, **cannot** produce the desired generic fibre. Even varying charts fail if their signed classes stay bounded. This is stronger than the fixed-Kronecker-quotient rejection and needs no classification of the other modules in the family.

## Test on a syzygy-orbit family without a localization hypothesis

A different concrete attempt has a parameter q in characteristic zero. Use right modules as in the [quantum-orbit endomorphism note](../../brick-semibrick-bicompact/notes/2026-11-11-013511-finite-fans-for-small-quantum-orbit-endomorphism-algebras.md): R_q=k⟨x,y⟩/(x²,y²,yx+qxy), and M_a is two-dimensional with mx=−an, my=n and n annihilated by x,y. Consider End over R_q of R_q⊕M₁⊕M_q⊕M_{q²} on the curve q≠0,±1. One might hope for dense brick-infinitude where the q-orbit becomes periodic. In fact only **finitely many** geometric points of this curve can be brick-infinite.

To apply openness one must check this is a labelled flat family. R_q has basis 1,x,y,xy. It is Frobenius: the coefficient of xy in a product gives a nondegenerate pairing when q≠0, by this basis. The Hom spaces to and from the regular summand therefore each have dimension two for each M_a. Between M_a and M_b the module-map equations give two dimensions for a=b and just the top-to-socle line for a≠b: comparison on y identifies top and socle scalars and comparison on x forces this scalar to be zero for distinct a,b. The endomorphism block dimensions are constant, hence kernels of the Hom equations form vector bundles with regular composition. The summand idempotents label the simple classes (local diagonal blocks, nonisomorphic indecomposables); the diagonal radical bundles here are respectively span(x,y,xy) and the top-to-socle lines. Local frames therefore give labelled laws. At q=2 the existing characteristic-zero finite-fan certificate proves brick-finiteness; it is not a new computation in this thread. Openness of brick-finiteness for these laws now gives the claim since a proper closed subset of the curve is finite. This does not classify its exceptional points, say anything about positive characteristic from this argument alone, or exclude larger couplings.
