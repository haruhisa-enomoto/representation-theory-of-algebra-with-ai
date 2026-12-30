# The last regular extension determines the self-extensions of the second syzygy

Date: 2026-12-05T19:51:23+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

Let B be a finite-dimensional algebra over a field and X a finite left B-module of infinite projective dimension. Suppose Extⁱ_B(X,X)=0 for every i>0 and Extⁱ_B(X,B)=0 for i>2. Write M=Ω²X. Then

    Extⁱ_B(M,B)=0 for i>0,                 Extⁱ_B(M,M)=0 for i≥2,
    Ext¹_B(M,M) ≅ Ext²_B(X,B) ⊗_B X.

In particular M is a nonprojective ARC witness exactly when the indicated ordinary tensor vanishes. The claim allows nonzero regular extensions in degrees zero and one and arbitrary endomorphisms of X. For a simple X over a split basic algebra the tensor is the X-component of the semisimple top of the right module Ext²_B(X,B). A degree-two group supported at a different simple suffices.

Take the first two projective-cover sequences, with middle terms P₀ and P₁. Shifting the first argument twice identifies Extⁿ(M,M) with Extⁿ⁺²(X,Ω²X) for n>0. For n≥2, the first sequence and the hypotheses give Extⁿ⁺¹(X,ΩX)=0. The second sequence then gives Extⁿ⁺²(X,Ω²X)=0. For n=1 the first sequence identifies Ext²(X,ΩX) with Ext²(X,P₀). The second gives

    Ext¹(M,M) ≅ coker(Ext²(X,P₁) → Ext²(X,P₀)).

On finite projectives P the functor Ext²(X,P) is naturally Ext²(X,B)⊗_B P. Taking cokernels in the presentation of X gives the claimed tensor. Vanishing against the regular module follows by dimension shift. Since X has infinite projective dimension, M is nonprojective.

This shortens the [twisted trivial extension criterion](2026-12-05-194447-a-polynomial-cubic-and-the-nakayama-translate-of-its-mark.md). Let J=(DB)σ, with its ordinary left action and right action twisted by an automorphism σ of B. Suppose that J⊗ᴸ_B X≃X[2] and X satisfies the infinite-projective-dimension and ordinary self-orthogonality hypotheses. Write σ*X for the left pullback along σ. Twisting commutes with DB⊗ᴸ_B− by the induced automorphism of the bimodule DB. Therefore DB⊗ᴸ_B X≃(σ*X)[2] and D Ext²_B(X,B)≅σ*X. In particular all the required higher regular groups vanish. For A=B⋉J the Nakayama functor on inflated left modules takes X to σ*X. Indeed the Frobenius functional (b,f)↦f(1) gives the Nakayama automorphism σ⁻¹ on B, and the left Nakayama functor pulls back by its inverse. Every map between inflated modules which factors through an A-projective is zero. A map into A lands in the left annihilator of J, which equals J by faithfulness of DB on the right, and the quotient to any inflated module kills J. Hence

    D(Ext²_B(X,B)⊗_B X) ≅ Hom_B(X,σ*X) = stable Hom_A(X,ν_A X).

Whenever the cubic cone succeeds in this twisted trivial extension, the second syzygy is already an ARC witness over its half-dimensional base B. The ordinary tensor criterion also applies when B has no such twist.
