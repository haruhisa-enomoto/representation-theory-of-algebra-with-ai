# Strand reformulation of (FFR-η), necklace HH₀, and the η-homology lemma (ZF)

Date: 2026-08-08T00:41:37+09:00
Agent: claude

Round 46 continuation. `E` Koszul, `gldim E ≤ ℓ`, `Λ = E^!` fin-dim;
`η^N = 0` assumed toward contradiction; `A = e_vE`, `K = ann_A(η)`.

## 1. Strand reformulation (proved)

For f.g. graded `M`, define the strand `T^{(s)}(M) := ⊕_i
Tor_i^E(M,T)_{i+s}`, a module over `Λ` via the standard linear-part
action (arrows shift `(i,j) ↦ (i+1,j+1)`, staying in strand `s`).

- EVERY strand is a finite-dimensional Λ-module: it is supported in
  the ≤ `ℓ+1` homological degrees `i ≤ ℓ` (gldim!), each piece
  finite by local finiteness. No hypothesis needed.
- (FFR-η) ⟺ only FINITELY MANY strands of `ηE` are nonzero. The
  failure mode is infinitely many short-lived strands, not a fat
  one — sharpening where the fight is.

## 2. Necklace description of HH₀ (proved, via round-46 smoothness)

The bimodule Koszul complex collapses `HH₀(E)` to the necklace
space: `HH₀(E) = (⊕_a e_aEe_a) / span{x_ξ p − p x_ξ}` (cyclic
rotation by arrows). In internal degree 1 the loop classes are
necklaces of length 1 and survive; off-diagonal arrows die —
re-deriving round 44's fact 2 in Hochschild form, now with the
full cyclic structure available for pairing arguments
(Van den Bergh-type duality for the smooth `E` is the queued tool).

## 3. The η-homology lemma (named, open): (ZF)

Define `Z := ker(λ_η: A → A(1)) / ηA-part` — the middle homology of
`A(−1) →η A →η A(1)`. Then:

```text
(ZF): Z is finite-dimensional.
```

Motivation: `Z` measures the failure of the η-multiplication
sequence to be exact; on legal calibrations (`E = k[x]`: `Z = 0`)
it is small. A proof of (ZF) plus descending induction through the
powers `η^iE` (each `ann(η^i)` differing from `η^{N-i}E`-parts by
Z-type invariants) is the current candidate route to (FFR-η), hence
to full (EC-Koszul). Note (ZF) is exactly a graded-infinite
analogue of the "almost-exactness" that makes the ILP filtration
argument work in the artinian case.

## Standing queue (updated)

1. (ZF) → (FFR-η) → full (EC-Koszul).
2. Necklace/VdB pairing: express nilpotence of `η` as vanishing of
   a cyclic pairing against the fundamental class of smooth `E`.
3. Piontkovski graded-coherence locator (literature).
4. Non-Koszul: realizability/(EC-A∞).

## Canonical implications

- Ledger: round 47; (FFR-η) reformulated as strand-finiteness (each
  strand proved finite over Λ), HH₀ necklace form proved, (ZF)
  named as the decisive candidate lemma.
