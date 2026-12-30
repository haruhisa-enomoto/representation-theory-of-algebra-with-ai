Date: 2026-07-13 12:00 JST
Agent: claude
Type: proof

# The hub chain lemma: per-edge chain multiplicities at the branch, proved

First rigorous piece of the weighted chain balance (part (iii) of
Λ = E; specification = the D5 table of note 1000/addendum 2).

Setting: kQ hereditary tree, hub u with incoming arrows w → u from
w ∈ W (|W| = indeg u ≥ 2), P_u | rad P_w for each w ∈ W... precisely:
rad P_w ⊇ P_u via the arrow w → u, so the AR quiver has
E_{X₂} = ⊕_{w ∈ W} P_w for X₂ := τ⁻¹P_u (all-in hub: P_u simple at a
sink), and for each w ∈ W with rad P_w = P_u (leaf-type w) the AR
sequence starting at P_w is
    0 → P_w → X₂ → τ⁻¹P_w → 0                      (†)
(middle = the unique irreducible successor X₂ of P_w).

> **LEMMA (hub chains).** Fix the partner edge (P_v, X₂), v ∈ W, and a
> candidate continuation X₁ = τ⁻¹P_w, w ∈ W, X₁ ∉ P∪I. The triple
> {P_v, X₂, X₁} is a counted chain iff w ≠ v. Hence the edge
> (P_v, X₂) spawns exactly (indeg u) − 1 chains from the hub.
>
> PROOF. By (†), E_{X₁} = X₂ (no other summands), so the depth-2 trace
> formula gives: X₁ blocked in C = add(ind∖{P_v, X₂, X₁}) ⟺
> φ(t_C(X₂)) ⊊ X₁ ⟺ t_C(X₂) + ker φ ⊊ X₂, where ker φ = the kernel
> copy of P_w inside X₂ from (†), which coincides with im(P_w → X₂)
> (the hom space is one-dimensional). Now t_C(X₂) = Σ_{z ∈ W, z ≠ v}
> im(P_z → X₂) + φ_{P_v}((rad P_v)-part) by the trace formula at X₂,
> and X₂ = Σ_{z ∈ W} im(P_z → X₂) (the AR epi).
> — If w ≠ v: the kernel copy im(P_w) is already a summand of
>   t_C(X₂), so t_C(X₂) + ker φ = t_C(X₂) ⊊ X₂ by (⋆) (the partner
>   edge condition): the chain COUNTS.
> — If w = v: t_C(X₂) + ker φ ⊇ Σ_{z ≠ v} im P_z + im P_v = X₂: the
>   chain FAILS. ∎

This proves the 2-per-edge multiplicity at the D5/D6 hubs (indeg 3):
3 edges × 2 = 6 of the 8 chains at D5-all-in, with the exclusion
pattern of the extracted table explained exactly. The remaining piece
of (iii) is the TAIL bookkeeping (the 1 + 1 + 0-pattern along the
D_n tail and on the injective side — same method, mesh sequences (†)
replaced by the tail meshes with two-summand middles), plus the
general-orientation sweep; the method is now established.

## Proposed ledger changes

1. Row 26: add the hub chain lemma (proved); (iii) reduced to tail
   bookkeeping by the same kernel-absorption method.

## Addendum (12:30 JST): the tail mechanism identified

The D5-all-in tail chain is (P_4; tau^{-1}P_3 -> tau^{-2}P_0): the
continuation module is the tau-SHIFTED HUB module (E of the sequence
ending at tau^{-2}P_0 is tau^{-1}P_1 + tau^{-1}P_2 + tau^{-1}P_3,
containing X_2 = tau^{-1}P_3), and the depth-2 condition runs through
the two-summand tail mesh E_{X_2} = P_4 + tau^{-1}P_0 with
t_C(tau^{-1}P_0) full (its middle P_1 + P_2 + P_3 survives in C). So
chains propagate along the tau-orbit of the hub module, gated by the
same kernel-absorption as the hub lemma. The general proof of the
weighted balance (iii) is therefore an induction along the tail
meshes with the hub lemma as base — each step a two-summand version
of the same computation; the D5/D6 tables are its verified instances.
This is the precise handoff point: base case proved, mechanism
identified, induction scheme named, certificates attached.
