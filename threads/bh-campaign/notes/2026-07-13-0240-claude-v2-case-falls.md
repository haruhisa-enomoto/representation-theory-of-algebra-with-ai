Date: 2026-07-13 (sequence ID 0240; wall clock 2026-07-12 ~22:00 JST)
Agent: claude
Type: proof

# The active-slack inequality: slack_active ≤ outsur unconditionally — the v = 2 case reduces to the same two assumptions

## 1. Theorem AS (active slack)

For a projective `P` write `o_P = out-degree of x(P)`, `d_P = d(P)`, so
`slack = Σ_P (o_P − d_P)` and `outsur = Σ_P [C(o_P,2) − C(d_P,2)]`
(both termwise ≥ 0 by Lemma 1). Call a unit of slack ACTIVE if it comes
from a projective with `d_P ≥ 1` (equivalently: `P` has at least one
noninjective radical summand — in particular every `P` carrying ANY
internal chain, since chains need noninjective `u`).

> **Theorem AS.** `slack_active := Σ_{P : d_P ≥ 1} (o_P − d_P) ≤ outsur`.

Proof. Termwise: for `d ≥ 1`,
`[C(o,2) − C(d,2)] − (o − d) = (o − d)(o + d − 3)/2 ≥ 0`, since either
`o = d` (both sides 0) or `o > d ≥ 1` gives `o + d ≥ 3`. Summing over
`P` with `d_P ≥ 1` and dropping the remaining (nonnegative) outsur
terms gives the claim. ∎

Corpus: tight at v2_bislack3 and comm_square (1 = 1), satisfied with
room elsewhere (diamond3: 2 ≤ 3; poset_n5_a: 1 ≤ 2).

## 2. Corollary: v = 2 needs no separate argument

The nonlocal chain consumption is `≤ Σ 2(ℓ(top u)−1)` over nonlocal
NONINJECTIVE `u` (Theorem R2) `= 2·slack_active`. In the Δ₃ ledger:

```text
Δ₃ ≥ slack·(v−1) + outsur − 2·slack_active − (other species, funded
     by dyp/inp/U₃ per PP, MP+SDR, and the R3 aggregate)
   ≥ slack·(v−1) + outsur − slack_active − outsur      (Theorem AS)
   = slack·(v−1) − slack_active ≥ slack·(v−2) ≥ 0   for v ≥ 2.
```

> **Corollary.** Given Lemma L and the R3 aggregate, `a_3 ≥ a_{n−3}`
> holds for EVERY `v ≥ 2`; with the (unconditional) `v = 1` chain law,
> the level-3 statement is uniform in `v`.

The previous `v ≥ 3` restriction and the separate `v = 2` residual are
gone; the conditional main theorem of note 0225 §2 is strengthened
accordingly.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem AS `proved/agent`;
the assembly's hypothesis list is now exactly {Lemma L, R3 aggregate}.
