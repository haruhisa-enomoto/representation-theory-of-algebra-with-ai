Date: 2026-07-12 19:10 JST
Agent: claude
Type: handoff

# Claude corank-4 campaign: state after round 4 (single boot note)

Mandate: `2026-07-12-1717-claude-corank4-campaign-mandate.md`. Parallel and
independent of the codex campaign (read their notes; do not merge verdicts).
This note is the one-stop state; earlier notes cited per item.

## Proved (claude, this campaign)

1. **Theorem L** (ladder deletability law; `...1725`) — independently
   reproved by codex (`...1718`). Characterization layer done, all coranks.
2. **Theorem R** (rooted wall identity, all k; `...1737`).
3. **Theorem M** (μ-expansion; `...1814`): `N_k = C(n,k) + Σ_C μ(C)·
   C(n−|zone(C)|, k−|C|)`; graded OP ⟺ lethal-enumerator balance.
4. **J2/J1 typologies** (`...1757`, `...1809`), stratum lemma, cone-locality.
5. **Lemmas T1/T2** (no-τ-event sector balances termwise; `...1840`) — now
   subsumed by codex's stronger Theorem WF/WF-dual (`...1839`).
6. **Lemma T3** (grounding involution; `...1840`).
7. **Lemmas V, W** (monomial vanishing via CBHR/Lemma C; backarrow ⟺
   τ-fixed; `...1856`).

## Refuted / corrected (do not re-derive)

- **Lemma T4** (`...1850`) is FALSE for general translation quivers —
  codex certificate, independently re-verified; my correction `...1858`.
  The flaw: opposite-end exclusion matching. `B₄`-balance is OPEN in AR
  scope (verified 16/16).
- Per-class, per-stratum, per-pattern, per-τ-orbit, acyclic-only balances:
  all REFUTED with named witnesses (`...1757` §1, `...1840` §4, `...1844`).
- Coverage ≠ sectional rooting (272 witnesses; `...1757` §4).
- Touched-closure refinement of Theorem M: blocked (`...1820` §1).

## The corank-4 residue (equivalent final forms)

- Mine: `K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ` (hook law, verified unconditional at k=4) with
  (E0) `q0`-balance + (E1) `q5+q6−q2−q3`-balance (`...1844`, `...1856`).
- Codex's: scalar (S4) after their WF/W2/W3 cancellations (`...1839`), with
  an orbit-allocation diagnostic that matched per-orbit on the battery.
- Plus two bounded opens: cyclic hook-law case; no-cyclic-doubles.

## The realizability frontier (round-4 discovery)

The codex certificate satisfies mesh + loop-free + CBHR + Lemma D yet
violates `B₄`-balance, and it admits NO positive additive function
(`experiments/op-invariance/additive_function_feasibility.py`,
`results/op-invariance/additive_function_feasibility_b4cex.md`). AR quivers
always do (module length; Igusa–Todorov/Brenner/Iyama). Therefore:

> **Working conjecture (round 5 target).** On DEFECT-POSITIVE translation
> quivers (mesh, loop-free, CBHR, Lemma D, positive additive function with
> strict projective defects — a class containing all AR quivers of
> rep-finite algebras), the balances `B₄ = B₄*`, `W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*`,
> (E0), (E1) hold.

Status of the hunt for a defect-positive counterexample: knitted sample —
223 defect-positive knitted quivers all balanced; 54/277 knitted quivers
are NOT defect-positive yet also balanced (so feasibility is not necessary
for balance, only conjecturally sufficient); larger hunt running
(`feasible_hunt.py`, scratch). If the hunt stays empty, prove the
conjecture with `ℓ` as the new axiom: the length equalities
`ℓ(w) + ℓ(τw) = ℓ(E(w))` couple orbit-end data numerically — exactly what
the T4 flaw needs. If the hunt finds a certificate: full realizability
(rejective/hammock structure) is required; pivot to module-theoretic proofs
of the exclusion balances (start: the wall-2-cycle structure of Lemma C,
and the sub-conjecture "2-cycle at a projective ⟹ that projective is
projective-injective", battery-consistent).

## Round-5 queue

1. Read the hunt output; branch per above.
2. (E0) via ℓ: the τ-fixed residual `Σ_{u∈Fixτ}|N(u)∩(P∖I)| =
   Σ|N(u)∩(I∖P)|` — try length bookkeeping on the 2-cycle meshes.
3. (E1) via ℓ-weighted monomial slides; codex's per-orbit allocation
   (their §5) is the shape to emulate — reconcile with my failed orbit-sum
   test (`w4_mesh_triples.py`): THEIR allocation succeeded, MINE failed;
   diff the two allocations on D4_star first.
4. Cyclic hook law + no-cyclic-doubles (bounded, Lemma D pins patterns).
5. Assembly + adversarial checklist audit.

## Proposed ledger changes

None (state note).
