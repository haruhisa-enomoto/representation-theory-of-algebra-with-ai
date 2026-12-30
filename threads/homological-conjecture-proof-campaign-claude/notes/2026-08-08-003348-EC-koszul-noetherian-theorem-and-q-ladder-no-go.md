# Theorem: EC for Koszul algebras with noetherian Ext-algebra; the q-ladder no-go

Date: 2026-08-08T00:33:48+09:00
Agent: claude

## Literature confirmation (fetched)

MIT 18.706 (Spring 2023), Lecture 11 "Koszul complexes", §11.1
(ocw.mit.edu/courses/18-706-noncommutative-algebra-spring-2023/,
lec11 PDF, read pages 32–35): the Hattori–Stallings trace
`τ(P,φ) ∈ C(R) = R/[R,R]` extends to `τ(M,φ)` for ALL finitely
generated `M` when `R` is NOETHERIAN of finite homological dimension
(choose a finite f.g. projective resolution, lift `φ`, alternating
sum; well-defined and ADDITIVE on short exact sequences).
Corollary 11.1 there (Lenzing-style): fin-dim algebra of finite
homological dimension over alg. closed field has `J(R) ⊆ [R,R]`.
Original: Lenzing, "Nilpotente Elemente in Ringen von endlicher
globaler Dimension", Math. Z. 108 (1969) 313–324 (Springer,
BF01112536; paywalled — hypotheses confirmed via the OCW notes'
modern treatment). Same lecture also confirms the round-43/44
toolkit: Koszul ⟺ distributive lattice (Thm 11.15d), dual quadratic
algebra `A^! = Ext_A(k,k)` (11.6b), the Koszul complex
`K_n = A_i ⊗ R_n`-shape (Def 11.13) with `R_n = ∩ V^iIV^{n-i-2}`.

## Theorem (proved/agent): EC on the noetherian-dual Koszul stratum

Let `Λ` be a finite-dimensional Koszul algebra over `k` whose
Ext-algebra `E = Ext_Λ(⊕S, ⊕S)` is (graded) right noetherian. Then
every loop vertex `v` of `Λ` satisfies EC: `Ext^i(S_v,S_v) ≠ 0` for
infinitely many `i` (indeed `η^i ≠ 0` for all `i`, `η` the dual
loop).

Proof. `E` is graded with `E₀ = k^r`, locally finite; by round 44
(finite Koszul complex with f.g. free terms, length
`ℓ = LL(Λ) < ∞`): `gldim E ≤ ℓ`. Suppose `η^N = 0`. `E` noetherian +
finite global dimension: every f.g. module — in particular each
right ideal `η^iE` — has a finite f.g. projective resolution, so
the HS trace `τ(M,φ) ∈ E/[E,E]` is defined and additive (OCW §11.1;
graded version identical). The filtration `E ⊇ ηE ⊇ ⋯ ⊇ η^NE = 0`
is `η·`-stable with zero induced maps on layers, so
`η ≡ τ(η·|E) = Σ τ(0|layer) = 0 mod [E,E]`. But the degree-1 part
of `[E,E]` is `[E₀,E₁]` = the off-diagonal arrow components
(round 44, Lemma 2), and `η` is a nonzero diagonal (loop)
component — contradiction. So `η` is non-nilpotent, and
`0 ≠ η^i ∈ e_vE_ie_v = D-dual of Ext^i(S_v,S_v)`-corner. ∎

Scope notes. (i) Noetherianity of `E` is an Fg-flavored condition:
it holds whenever `Λ` satisfies the finite-generation property of
support-variety theory, and in Koszul-dual-of-commutative
situations (exterior-like `Λ` with polynomial-like `E`, quantum
exterior algebras — the round-20 family included). (ii) No
self-injectivity is assumed — this is not the classical
Fg/self-injective variety argument, though it is adjacent.
(iii) Strictly extends the campaign's EC frontier beyond GSZ
monomial / LM special biserial on the Koszul side. (iv) Field
assumptions: none beyond `Λ` elementary Koszul (`Λ₀ = k^r`);
alg. closure not needed for the trace argument itself.

## No-go (proved/agent, prevents rework): the q-weighted trace degenerates

Attempting to drop noetherian/FFR by weighting cells with `q^j`
(internal degree) makes the trace well-defined coefficientwise, BUT
the relation family of the q-cocenter contains, for `u ∈ E₁` and
`w = e_v ∈ E₀` (the split `m = 1` case), the DIAGONAL LADDER
`q^α η − q^{α+1} η`. Telescoping `η q⁰ = Σ_α (q^αη − q^{α+1}η)` is
coefficientwise-finite, so `η ≡ 0` holds AUTOMATICALLY in the
q-cocenter and no contradiction can ever be extracted: the
boundary-at-infinity enemy of rounds 33/42 reappears exactly as the
infinite ladder. Genuine finite cell support — (FFR-η) — is
necessary for this mechanism, not a convenience.

## Remaining open piece for full (EC-Koszul)

(FFR-η) for non-noetherian `E`: the ideals `η^iE` (η nilpotent!)
need finite f.g. resolutions. Known reductions (this session):
`ηE ≅ A/K(−1)` with `A = e_vE`, `K = ann_A(η) = im(π*)` from the
LES of `0 → S_v → X_η → S_v → 0`; the two-row spectral sequence of
`cone(η·)` ties `Tor(A/ηE)` and `Tor(K)` in a circle that gldim
alone does not break. Candidate inputs: Koszulity of the module
`X_η`; graded coherence of Koszul duals (Piontkovski — locator to
fetch).

## Canonical implications

- Ledger: round 45; NEW THEOREM stratum for EC (Koszul + noetherian
  Ext-algebra, any loop vertex), literature-anchored trace core;
  q-ladder no-go recorded; (FFR-η) isolated as the single remaining
  gap for full (EC-Koszul).
