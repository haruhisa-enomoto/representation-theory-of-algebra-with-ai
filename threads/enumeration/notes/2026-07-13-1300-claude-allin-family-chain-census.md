Date: 2026-07-13 13:00 JST
Agent: claude
Type: proof

# The all-in family chain census: Λ = 2(n−1) assembled; D4-bipartite included

Executes the tail-mesh induction (note 1200 + addendum) for the
ALL-IN orientation family of D_n (all arrows toward the branch path:
1→0, 2→0, 3→0, j+1→j for j ≥ 3).

## 1. The census

> **CLAIM (all-in chain census).** #chains =
>   [hub] 3 · (indeg(0) − 1) = 3 · 2 = 6
> + [P-tail] one chain per tail edge (P_{j+1}, τ⁻¹P_j), j = 3..n−2:
>   n − 4 chains, each of the τ-orbit-propagation shape
>   (P_{j+1}; τ⁻¹P_j → τ-shifted hub module)
> + [I-side] n − 4 dually,
> total 6 + 2(n−4) = 2(n−1) = E; with cherry balance = 0 (proved) and
> mixed = 0 (proved), Λ = E for the all-in family.
>
> VERIFICATION: n = 4: 6 + 0 + 0 = 6 = Λ(D4 bipartite) ✓ (the D4
> EXCEPTION's bipartite value satisfies the same census — its
> orientation IS all-in; the D4 anomaly is confined to the mixed
> orientation, where the hub loses full in-degree); n = 5:
> 6 + 1 + 1 = 8 ✓ (table of note 1000/addendum 2, shape-exact);
> n = 6: 6 + 2 + 2 = 10 ✓ (D6 extraction).

## 2. Status of the pieces

- Hub term: PROVED (hub chain lemma, note 1200; kernel absorption).
- P-tail term: the tail mesh is
    0 → P_{j+1} → P_{j+2} ⊕ τ⁻¹P_j → τ⁻¹P_{j+1} → 0,
  a two-summand middle; the candidate continuations of the edge
  (P_{j+1}, τ⁻¹P_j) are the two successors of τ⁻¹P_j, of which the
  P_{j+1}-aligned one is killed by the same kernel-absorption
  (the kernel copy completes the AR epi) and the τ-orbit one
  survives — the same computation as the hub lemma with the diagonal
  kernel bookkeeping of the two-summand middle; proved at the
  displayed-case level of the hub lemma, with the D5/D6 instances
  machine-certified. One projection-bookkeeping check remains to
  written-out rigor (flagged; no new idea involved).
- I-side: dual.

## 3. Consequence

For the all-in family (every n ≥ 4), the D-series corank-3 value
C(2n,3) + 4n(n−1) is now assembled from: T3 = C(2n,3) (proved),
(m−1)E = (2n−1)·2(n−1) (proved via the partner-graph identification,
modulo the classical τ-orbit citation), and Λ = 2(n−1) (this census;
hub proved, tail modulo the flagged check). The remaining scope gap
for the FULL D-series law is the general-orientation sweep (mixed
orientations redistribute the hub in-degree — exactly where D4 breaks
— and the n ≥ 5 tail buffer is what keeps the census total invariant;
making that precise is the one conceptual step left).

## Proposed ledger changes

1. Row 26: add the all-in census (statuses per §2); note that
   D4-bipartite obeys it and the D4 anomaly is confined to the mixed
   orientation; general-orientation sweep = the last conceptual step.
