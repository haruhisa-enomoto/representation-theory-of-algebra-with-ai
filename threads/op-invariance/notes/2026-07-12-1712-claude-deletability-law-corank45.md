Date: 2026-07-12 17:12 JST
Agent: claude
Type: computation

# The deletability law: exact at corank 4, pattern-determination persists at corank 5, and the mesh-collapse recursion appears

Companion to `2026-07-12-1608-claude-cbhr-triangle-vanishing-simplification.md`
(whose §3 posed the candidate law) and
`2026-07-12-1450-claude-corank4-pattern-determination.md` (the 143-class
table). Normal-session continuation of the owner-directed τ-mesh program.

## 1. Law L4, exact on the corank-4 table (143/143)

For a deleted set `D` (any size) with projective part `P_D`, nonprojective
part `W`, and `N_D(w) := N⁻(w) ∩ D`, define:

- **fed**: every `w ∈ W` has `N_D(w) ≠ ∅`;
- **founded**: iterating "anchored := has a projective member in `N_D`",
  then "fed by an already-founded member", exhausts `W` (excludes mutual /
  unfounded feeding cycles);
- **τ-chain kill**: for `w ∈ W` with a SINGLE deleted in-neighbour, form
  the maximal single-fed chain `w ← u₁ ← u₂ ← ⋯` (each `uᵢ` the unique
  member of `N_D(u_{i−1})`, stopping at a multi-fed or projective member);
  `w` is killed iff `τw ∈ {u₁, u₂, …}`.

**Law L4:** `D` deletable ⟺ fed ∧ founded ∧ no member killed.

Checked against the committed corank-4 pattern table
(`data/op-invariance/corank4_pattern_recon_v1.json`): **143/143 classes
correct** (the earlier first-order law of the 1608 note §3 scored 129/143;
its 14 misses split into exactly two families, both now covered: (a)
multi-anchored feeders rescue chains — an extra deleted anchor of the
feeder leaves an unfillable hole; (b) the τ-kill extends along single-fed
chains — `τw` = any chain ancestor, e.g. the feeder's feeder, kills, not
only the terminal projective). At corank 3, L4 specializes EXACTLY to the
proved characterization (chains bad ⟺ `τz = P`; τ-fixed good; mutual
excluded by foundedness).

## 2. Corank 5: pattern-determination persists; L4 is incomplete

Scratch diagnostics (session scripts under
`.research-scratch/op-invariance/fable-20260712-opweak/`, runnable against
the cached mesh data; scope: all 5-subsets passing the necessary filters):

- **Pattern-determination holds**: over the algebras A5_zigzag, crossing,
  lollipop_dual, loop_two_exits, comm_square, A4_mixed, A4_line, A3_fork,
  nak2c3 (n ≥ 6), the decorated 5-patterns split into 223 classes,
  **0 mixed** — closedness is still a function of internal arrows +
  proj/inj markers + internal τ-relations.
- **L4 misses 15 subsets** (out of ≈ 14,000), ALL in one direction (a kill
  L4 does not see). Generated-member diagnostics identify the mechanism in
  every case. Representative (loop_two_exits, `D = {P₀, 3, 7, 8, 10}`,
  `τ7 = P₀`, `τ3 = 10`, feeders: `3 ← 7`, `7 ← {8,10}`, `8,10 ← P₀`):
  the generated member is `3`. Mechanism: because `τ7 = P₀ ∈ D`, the
  almost-split sequence `0 → P₀ → E(7) → 7 → 0` has BOTH deleted feeders
  `8, 10` among its middle summands, and the mesh relation `e∘ℓ = 0`
  makes `im(irr 8→7) ⊆ im(irr 10→7) + t_C(7)` whenever the relevant
  ladder component is epi — the two coordinate-holes of `7` COLLAPSE into
  one. Then `τ3 = 10` fills the single remaining hole and `3` is
  generated. So the τ-kill propagates through a multi-fed member `m`
  whenever `τm ∈ D` (internal-τ mesh-collapse), which L4's single-fed
  chains do not traverse.

## 3. The emerging shape: a recursive hole calculus

The corank-3 proof, the L4 clauses, and the §2 mechanism all compute the
same thing: for each `w ∈ D` the hole module `H(w) = w / t_C(w)`, with
covering contributions (i) from internal irreducible arrows (`Irr` is
1-dimensional, so each internal arrow contributes one canonical image),
(ii) from ladder termination at internal τ-links (the unit trick), and
(iii) mesh relations `e∘ℓ = 0` collapsing coordinates at members whose τ
is internal. Deletability ⟺ no `H(w)` is fully covered. CONJECTURE
(uniform, all coranks): this coverage computation is decorated-pattern
computable — consistent with pattern-determination at coranks 3 (proved),
4 (verified, 143 classes), 5 (verified, 223 classes) — and the proofs of
its clauses are the already-proved Lemmas A1–A4, B1–B2, C–D, E plus one
new lemma family for the mesh-collapse step.

## 4. Status and next steps

- Corank-4 characterization: L4 is now a precise conjecture matching all
  observed classes; its proof should be assembled from the existing
  machinery clause by clause (the multi-anchored rescue and chain-kill are
  direct extensions of Lemma E; foundedness is the (M′) argument).
- Corank-5+: formalize the hole calculus with the mesh-collapse rule;
  re-test; then attempt the uniform pattern-determination theorem.
- The identity side (counts) is untouched today; once the characterization
  is a theorem at corank 4, the count assembly uses (K, k ≤ 2) +
  CBHR-vanishing as in the simplified corank-3 proof.

## Proposed ledger changes

None without owner instruction. If recorded: annotate row 29's frontier
with "corank-4 deletability law L4 (statement §1) matches all 143
committed pattern classes; corank-5 pattern-determination verified (223
classes, 0 mixed, scratch scope §2); internal-τ mesh-collapse identified
as the missing recursive clause".
