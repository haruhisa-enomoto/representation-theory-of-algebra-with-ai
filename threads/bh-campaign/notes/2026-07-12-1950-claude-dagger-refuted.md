Date: 2026-07-12 19:50 JST
Agent: claude
Type: counterexample

# Sharp (†) is refuted; the level-3 difference decomposition is validated on the 16-algebra battery

Refutation record for inequality (†) of
`2026-07-12-1910-claude-bh-level2-theorem-and-level3-reduction.md` §4:

```text
(†)   Ch ≤ Σ_x C(in_x,2) + Σ_y C(d_y,2) + U_3 + Σ_{P∈P∖I} d(P).
```

## Certificates

Three of the 16 battery algebras refute sharp (†), exactly the three with
level-2 slack `|Q_1| − a(A) = 1`:

| algebra | Ch | (†) rhs | deficit |
|---|---|---|---|
| comm_square (n = 11) | 6 | 4 | 2 |
| poset_n5_a (n = 18) | 8 | 6 | 2 |
| poset_n5_b (n = 19) | 8 | 7 | 1 |

Artifacts (counterexample protocol): this note;
certificate `data/bh-campaign/chain_inequality_v1.json`;
re-verification script `experiments/bh-campaign/chain_inequality_check.py`
(exact command and conventions in
`results/bh-campaign/chain_inequality_v1.md`).

## What survives

1. **BH at level 3 holds on the whole battery**: the deficit is covered by
   the level-2 slack term each time —
   `Δ₃ = (|Q_1|−a(A))(v−1) + [ΣC(out,2) − ΣC(d(P),2)] + (†)-slack ≥ 0`,
   and this exact decomposition (the §4 identity of the program note) was
   verified 16/16 against true profiles, alongside the level-2, corank-2,
   corank-3 closed formulas (16/16 each, both sides agreeing at the four
   extreme levels).
2. So the correct level-3 target is the FULL inequality `Δ₃ ≥ 0`, in which
   the chain excess over `[in-pairs + d_y-pairs + U_3]` must be funded by
   `(|Q_1| − a(A))(v−1)` plus the out-pair surplus. Observed sharper law on
   this scope (conjecture, not a claim):
   `Ch − B − [ΣC(in,2) + ΣC(d_y,2) + U_3] ≤ 2·(|Q_1| − a(A))`.
3. On 12 of the 13 level-2-tight battery algebras, (†) holds with
   EQUALITY; the only strict case is crossing (+1), the known
   non-palindromic acyclic gentle — whose `Δ₃ = 1` comes entirely from the
   chain-deficit side. Strong evidence for an exact transport
   `Ch − B ↔ in-pairs ⊔ d_y-pairs ⊔ uniserial-3s` with a structured defect;
   see the companion proof note
   `2026-07-12-2000-claude-chain-transport-bijection.md`.
4. New full-profile BH + unimodality data points with zero failures,
   beyond ledger row 4 populations: poset_n5_a (n=18), poset_n5_b (n=19),
   A4_mixed, A5_zigzag, crossing.

## Proposed ledger changes

None without owner instruction. If recorded: mark the §4 sharp inequality
(†) of the 1910 note as `refuted` (certificates above); keep BH level 3
open with target `Δ₃ ≥ 0` in the decomposed form, status: holds
`verified-computationally` on the 16-algebra battery scope (this run) and
on all row 4 populations (profiles only).
