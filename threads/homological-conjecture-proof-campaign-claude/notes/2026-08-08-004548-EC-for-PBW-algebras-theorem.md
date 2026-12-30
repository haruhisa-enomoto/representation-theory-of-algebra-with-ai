# Theorem: EC for finite-dimensional PBW (G-quadratic) algebras; pure-square loops

Date: 2026-08-08T00:45:48+09:00
Agent: claude

`Λ = T(V)/(R)` finite-dimensional quadratic over `k^r`, loop
`x ∈ e_vVe_v`, dual `η = x*`, `E = T(V*)/(R^⊥)`.

## Theorem 1 (pure-square loops; proved, unconditional)

If `x⊗x ∈ R` and `Λ` is Koszul, then `Ext^i(S_v,S_v) ≠ 0` for all
`i` (indeed `η^i ≠ 0`).

Proof. For every window position `a`, the tensor `x^{⊗i}` has its
`(a+1,a+2)`-slots equal to `x⊗x ∈ R`, so
`x^{⊗i} ∈ V^{⊗a} ⊗ R ⊗ V^{⊗(i−2−a)}` for all `a`: hence
`0 ≠ x^{⊗i} ∈ K_i = ∩_a V^aRV^b`, giving a nonzero element of the
`(v,v)`-corner of `K_i = D(E_i)` pairing nontrivially with
`x*^{⊗i}`; Koszulness identifies the corner of `E_i` with
`Ext^i(S_v,S_v)`. ∎

Consequence: (EC-Koszul) is open ONLY for loops with `x̄² ≠ 0` in
`Λ` (`x̄² = 0 ⟺ x⊗x ∈ R`). The round-40 variant-2 phenomenon
(mixed relation `x² ≡ ab`) is the general enemy.

## Theorem 2 (PBW stratum; proved, no noetherianity)

Let `Λ` be finite-dimensional with a QUADRATIC GRÖBNER BASIS with
respect to some degree-compatible monomial order on paths
(G-quadratic/PBW algebra — hence Koszul by Priddy). Then EVERY loop
vertex satisfies EC; indeed `η^i ≠ 0` for all `i`.

Proof. (1) Normal words (those avoiding leading terms of the
quadratic GB) form a basis of `Λ`. If `x⊗x` were normal, then —
leading terms being quadratic — every power `x^{⊗i}` would be
normal (all its length-2 subwords are `x⊗x`), giving infinitely
many basis elements: contradiction with `dim Λ < ∞`. So `x⊗x` is a
leading term.
(2) PBW duality (Priddy; Polishchuk–Positselski, ch. 4 — exact
locators queued): `E = Λ^!` is PBW for the dual order, and its
normal length-2 words are DUAL TO THE LEADING TERMS of `Λ`
(counting check: `#E-normal₂ = dim E₂ = dim R = #Λ-leading₂` —
note `dim E₂ = D − dim R^⊥ = dim R` for `D = dim V*⊗V*`). Hence
`x*⊗x*` is `E`-normal, and since `E`'s GB is quadratic, `x*^{⊗i}`
is normal for every `i`: `0 ≠ η^i`-representative in
`e_vE_ie_v`-corner basis. Koszulness (PBW ⟹ Koszul) identifies the
corner with `Ext^i(S_v,S_v)`. ∎

Scope. Includes all QUADRATIC MONOMIAL algebras (re-derives the
quadratic case of GSZ by pure combinatorics) and every algebra
admitting any quadratic GB in any generator basis/order — a large
stratum where no noetherianity or trace machinery is needed. The
mechanism is the round-44 x²-lemma upgraded from degree 2 to all
degrees by confluence.

## Correction: the (ZF) lemma in N-complex form

Round 47's `Z` is well-defined only for `η² = 0`. For `η^N = 0`
the correct invariants are `Z_j := ann_A(η^j)/η^{N−j}A`
(`j = 1..N−1`; well-defined since `η^j·η^{N−j}A = 0`). (ZF) now
reads: all `Z_j` finite-dimensional.

## Updated frontier map for (EC-Koszul)

Proved strata at a loop vertex `v` of a fin-dim Koszul `Λ`:
1. `E` noetherian (round 45, trace);
2. `x̄² = 0`, i.e. `x⊗x ∈ R` (Theorem 1);
3. `Λ` G-quadratic/PBW (Theorem 2);
4. periodic / stratifying vertices (rounds 35, 31).

Open region: Koszul, NOT G-quadratic, `E` non-noetherian,
`x̄² ≠ 0`. Non-PBW Koszul algebras exist but are rare; the open
region is thin. Candidate finishing tools: (ZF)/(FFR-η) in
N-complex form, or a confluence argument replacing the quadratic GB
by the abstract distributive-lattice basis (Backelin), which every
Koszul algebra has — the PBW proof used the GB only through
"common basis compatible with all window subspaces", which
distributivity provides degreewise; the gap is compatibility of the
degree-`i` bases across `i` (a coherence-of-bases question, much
weaker than a GB).

## Canonical implications

- Ledger: round 48; two new unconditional theorem strata (pure
  square, PBW); (ZF) corrected to N-complex form; open region
  reduced to non-PBW/non-noetherian/`x̄² ≠ 0`; the
  distributive-basis coherence idea recorded as the finishing
  candidate.
