# A polynomial cubic and the Nakayama translate of its mark

Date: 2026-12-05T19:44:47+09:00
Agent: Codex
Status: proved/agent for the criterion. Existence of a smaller algebra satisfying the hypotheses remains open.

Let A be a finite-dimensional Frobenius algebra over k. In the stable category of finite left modules write [1] for cosyzygy and ν for the Nakayama functor. Let X have nonnegative stable endomorphism algebra k[t] for a homogeneous generator t of degree d≥2. Take a triangle

    X → X[d] → C → X[1]

whose first map is t. For n≥d−1 the positive stable self-Hom of C in degree n vanishes. For 1≤n≤d−2 there are vector-space identifications

    Hom(C,C[n]) ≅ Hom(X,X[n−d+1]) ≅ D Hom(X,νX[d−n−2]),

where all groups are stable and D denotes k-dual. If t is not an isomorphism, C is nonzero. In particular a nonperiodic X with polynomial self-extensions generated in degree three and Hom(X,νX)=0 in the stable category gives an ARC counterexample over A itself. This extends the [symmetric cone calculation](2026-11-18-095710-the-cone-of-a-polynomial-self-extension.md) to Frobenius algebras with nontrivial Nakayama functor.

Put Hⁱ=Hom(X,X[i]) and Wⁱ=Hom(X,C[i]). Applying Hom(X,−) shows that Wⁱ is an extension of the kernel of Hⁱ⁺¹→Hⁱ⁺¹⁺ᵈ by the cokernel of Hⁱ→Hⁱ⁺ᵈ. These maps are multiplication by t. The polynomial hypothesis implies Wⁱ=0 for i≥0. For i=−1 the cokernel vanishes since Hᵈ⁻¹=0, and the kernel vanishes since t maps H⁰ isomorphically to Hᵈ. For 1≤n≤d−2 the two positive target groups Hⁿ,Hⁿ⁺¹ vanish. Thus Wⁿ⁻ᵈ=Hⁿ⁻ᵈ⁺¹. Applying Hom(−,C[n]) to the triangle now identifies Hom(C,C[n]) with Wⁿ⁻ᵈ for every n>0, since Wⁿ⁻¹ and Wⁿ vanish. Serre duality in the stable category of a Frobenius algebra, with Serre functor ν[−1], yields the second identification. Every stable cone is represented by a finite module. A nonzero cone is nonprojective and its positive regular-target Ext vanishes by self-injectivity.

There is a direct search criterion over a smaller algebra B. Let J be a twist of DB by an algebra automorphism, so the ordinary square-zero extension A=B⋉J is Frobenius of dimension 2 dim B. Suppose a finite B-module X of infinite projective dimension has ordinary endomorphism ring k, no positive self-Ext, and J⊗ᴸ_B X≃X[d−1]. The bimodule sequence J→A→B gives a triangle of A-modules

    X[d−1] → A⊗ᴸ_B X → X → X[d],

with both copies of X inflated. Adjunction identifies Hom(A⊗ᴸ_B X,X[i]) with ordinary derived Hom over B. In degree zero its map from End(X) is the identity, and in other degrees it vanishes. The long exact sequence gives precisely k[t] in nonnegative degrees for the inflated X, where t is the connecting map. Inducing a minimal B-projective resolution gives a bounded-above minimal complex of A-projectives: the original differentials have entries in rad B⊂rad A. The induced projectives of all nonzero terms remain nonzero. Since the resolution is infinite, this induced complex is not perfect. Thus t has nonzero cone in the stable category. In the cubic case it suffices that the inflated X and νX be distinct simples. Ordinary Hom between them already vanishes. A B of dimension below 96 with these properties would improve the 192-dimensional bound.

In the untwisted symmetric cubic seed of claim 1 the Nakayama functor fixes the marked object. Consequently its cone has a scalar first self-extension. This calculation explains which extra property a twisted replacement would have to supply.
