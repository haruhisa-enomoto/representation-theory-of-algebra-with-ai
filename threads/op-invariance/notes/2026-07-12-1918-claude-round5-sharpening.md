Date: 2026-07-12 19:18 JST
Agent: claude
Type: computation

# Round-5 sharpening: the defect-positive conjecture survives 876 quivers; the packet localization is per σ-ARROW-orbit

Addendum to `2026-07-12-1910-claude-campaign-state-round4.md`.

## 1. Hunt result

`feasible_hunt.py` (scratch): 3716 knitted translation quivers (n ≤ 12,
seeds 0–3999), of which 876 are DEFECT-POSITIVE (admit a positive additive
function with strict projective defects). `K₄` reversal balance: **0
violations** among the defect-positive ones. Together with the certificate
analysis (`results/op-invariance/additive_function_feasibility_b4cex.md`),
the working conjecture "defect-positive ⟹ corank-4 balance" stands
unfalsified on ~900 quivers while its negation is REALIZED outside the
class. Caveat: the knitted generator also produced 54/277 non-defect-positive
quivers that balance anyway — feasibility is conjecturally sufficient, not
necessary.

## 2. Reconciliation of the two orbit localizations

My per-τ-vertex-orbit sums fail (`w4_mesh_triples.py`; D4_star 18/9 etc.).
Codex's per-orbit allocation succeeds (their `orbit_packet_scalar.py`
scratch, read 19:0x): the differences are

1. the orbit objects are σ-ORBITS OF ARROWS (rotation `(u→v) ↦ (τv→u)`),
   not τ-orbits of vertices;
2. each (S4)-term is allocated through its HOOK ARROW `(P, y)` (cores and
   unique-core 4-configs) or its kill-witness hook (end-chains);
3. the S-side is mapped into the SAME orbit space by endpoint transposition
   `(x, u) ↦ (u, x)` read in the original quiver.

With that allocation the battery balances ORBIT-BY-ORBIT. So the corank-4
endgame statement is:

> **Packet conjecture (per-arrow-orbit).** On defect-positive translation
> quivers, for every σ-arrow-orbit `O`: the (S4)/(E1)-weight allocated to
> `O` from the Q-side equals the weight allocated from the S-side (via
> transposition into `O`).

The T4 counterexample necessarily violates this at some orbit (it violates
the total), so defect-positivity is genuinely load-bearing for the packet
statement — the length function `ℓ` (mesh-additive, wall defects) is the
axiom the per-orbit proof must consume. Mechanism sketch to develop in
round 5: along a chain σ-orbit, mesh additivity telescopes
`ℓ`-relations between consecutive hook positions; the satellite counts
(monomials `q2, q3, q5, q6` of `...1856`) differ between consecutive
positions by boundary terms controlled by `ℓ`-degeneracies (which vertices
achieve `ℓ(E) = ℓ(w) + ℓ(τw)` with wall summands), and the two ends' totals
are forced equal by the defect equations rather than by combinatorial
end-matching (the step that broke T4).

## Proposed ledger changes

None (addendum).
