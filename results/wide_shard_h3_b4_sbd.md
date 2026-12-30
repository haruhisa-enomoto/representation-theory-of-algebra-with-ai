# P1/P2 hold beyond algebras; SBDs for Ψ(H₃) and Ψ(B₄)

Date: 2026-07-02
Time: 16:28 JST

Scripts: `scripts/python/shard_general.py` (weak order from reflection
representations — exact Q(√5) arithmetic for H₃; CU labels; core
stratification; SBD search), `scripts/python/b4_sbd.py`,
`scripts/python/b4_sbd_ilp.py` (exact ILP decision via HiGHS).
Data: `data/wide_shard_sbd_b4.json`.

## Headline 1: the core stratification is NOT intrinsically algebraic

For the NON-CRYSTALLOGRAPHIC shard order Ψ(H₃) (|W| = 120, Whitney
(1,59,59,1)) — where no τ-tilting-finite algebra and no toric variety
exist — the P1 bijection, the P1 fiber identity, and P2 palindromicity ALL
HOLD, computed purely lattice-theoretically (semibrick := canonical
joinands = CU cover labels; support := parabolic support of the
join-irreducible; free := atom-joinand whose generator avoids the others'
supports; core := join of non-free joinands). Same for Ψ(B₄)
(|W| = 384, Whitney (1,76,230,76,1)).

Consequence: P1/P2 should have a purely lattice/Coxeter-theoretic proof
(CJR + parabolic support in finite semidistributive lattices), and the
Paired-Core Exchange program extends to all finite Coxeter groups.
New target: prove P1/P2 for the CLO of any finite Coxeter weak order
(or any finite semidistributive lattice with a compatible support map).

Core censuses (rk, |supp|) → count:
- H₃: (0,0):1, (1,2):8, (1,3):48, (2,3):48.
- B₄: (0,0):1, (1,2):8, (1,3):18, (1,4):46, (2,3):18, (2,4):172, (3,4):46.

## Headline 2: new SBDs — H₃ (non-crystallographic!) and B₄

Both constructed explicitly and exactly verified (partition; induced
Boolean blocks; symmetric placement); subposet-sense SBD ⇒ SCD ⇒ Peck.

- **Ψ(H₃) = B₃-skeleton + 56·B₁** (γ = (1,56)). First SBD for a
  non-crystallographic shard order; shows the SBD phenomenon transcends
  algebras and toric geometry, and answers the H₃ stress test: the
  combinatorial conjecture does NOT break where the algebraic/geometric
  proofs cannot reach.
- **Ψ(B₄) = B₄-skeleton + 72·B₂ + 80·B₀** (γ = (1,72,80)). Decided by
  exact ILP (HiGHS) after backtracking stalled; note for future sessions:
  use ILP for these searches. First rank-4 SBD beyond the ad-hoc D₄ one.

## Status of the SBD conjecture for shard orders

Ψ(W) now has an SBD for: type A all n (Petersen), B₃, B₄, D₄, H₃.
Remaining finite types of rank ≤ 4: F₄ (1152; pipeline ready, labels loop
needs a longer run), H₄ (14400; ILP plausible), plus rank ≥ 5 escalation.
Natural conjecture, now well-supported: **Ψ(W) admits an SBD for every
finite Coxeter group W** — and the doc's wide(Λ) SBD hope is its
τ-tilting analog, both instances of the Paired-Core Exchange.
