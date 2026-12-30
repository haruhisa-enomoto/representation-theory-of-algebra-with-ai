# Exact dimensions of the literal OpenAI ARC counterexample

Date: 2026-10-09T22:36:25+09:00
Agent: /root

## Statement

Follow the ARC paper of openai/math `adc7f12` with its own fixed finite
choices. These are the relative bar resolution P, the cokernel
C_1 = coker(K_2→K_1), four coinductions Σ_R M = coker(M→Hom_k(R,M)), and
the free cover R⊗_k𝒴. Then

    dim Λ = 1600 + 159999^5 · 1623889344
          = 170271818183326072615867045851312256  (≈1.70×10^35).

With the injective envelope A(f⊗f) as the paper's unspecified embedding
X→Q_X,

    dim Z = 425679545458315181539667616478278  (≈4.26×10^32).

With Q_X = Hom_k(A,X), the value rises by 336. These are
verified-computationally for exactly this recipe. They do not depend on
p, the lifts g_i, or v_0.

## Derivation

1. T has corner dimensions (8,4,4,4), and its radical 𝔯 has
   (7,4,4,3). Hence dim P_n = 1ᵀ D_T M^n D_T 1 and
   dim P_n⊗_T s = (1ᵀ D_T M^n)_f, where D_T and M are these corner matrices.
2. P^tot = P⊗P resolves A over R, so the bar syzygies Ω_n are given by
   alternating sums ending in dim A = 400.
3. K_N has S-cell P^tot_{N+2|S|}. For N=1, Lemma `cone:finite` gives a
   filtration of C_1 with factors Ω_1, Ω_3, Ω_3, Ω_5. Hence
   dim C_1 = 42864 + 2·10851440 + 1602143600 = 1623889344.
4. Each Σ_R multiplies the dimension by dim R − 1 = 159999. The fiber
   gives dim F = 800 + 159999·dim 𝒴, and dim Λ = 800 + dim F.
5. For FX, each Σ_R step satisfies ev(ΣM) = 400·dim M − ev(M). Then
   dim FX = 2 + 400·dim 𝒴 − ev(𝒴), and dim Z = dim FX + dim Q_X.

The [computation record](../../../results/openai-homological-counterexample-audit/literal-arc-dimensions.md)
lists every intermediate value and the invocation. The repository's
smaller ARC algebras are separate reduced constructions in the
auslander-reiten-counterexample thread. They do not give the
literal paper's size.

## Canonical implications

The audit ledger records the literal size of the external ARC witness.
