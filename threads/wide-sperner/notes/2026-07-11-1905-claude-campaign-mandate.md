Date: 2026-07-11 19:05 JST
Agent: claude
Type: handoff

# Wide-Sperner full-proof campaign — approved mandate (control record)

Owner approved this campaign in conversation 2026-07-11 ~19:00 JST ("so aligned,
go ahead! I'm looking forward to your proof or counterexample"), lifting the
2026-07-09 park for this campaign. This note is the durable mandate per
`docs/CAMPAIGN-TEMPLATE.md`; standing research conventions's wide-sperner directive points here.

## Target (exact)

MAIN CONJECTURE (ledger row 31; Enomoto). For every τ-tilting finite algebra
Λ, the poset wide(Λ) of wide subcategories (graded by rk(W) = |S(W)|, the
number of simple objects of W; conventions as in `threads/wide-sperner/LEDGER.md`)
is **strongly Sperner**: for every k, no union of k antichains exceeds the sum
of the k largest Whitney numbers. Equivalently **Peck**, because rank symmetry
and unimodality are known (owner affirmed 2026-07-10/11 as literature-known;
row 1 — any final proof records this dependency instead of re-deriving it).

Resolution = full proof for all τ-tilting finite Λ, or a certified
counterexample (explicit Λ + antichain family beating the Whitney bound +
certificate in `data/wide-sperner/` + re-verification script in
`experiments/wide-sperner/`).

## Owner scope rulings (2026-07-11 conversation)

- Prove or disprove the conjecture itself. Proving the stronger "SBD always
  exists" also completes; SBD is a means, never the required form.
- An algebra with no SBD does NOT disprove the conjecture (kills only the
  strongest form); record it and continue.
- **Computations may restrict to rep-finite algebras over any convenient field
  (alg. closed / finite / whatever), and QPA may be used fully** on that scope.
- EXCLUDED: the Exchange-Rule Problem (row 28) as target or committed route —
  owner: "I don't want you to spend for exchange-rule problem." Only touch an
  induction of that flavor if a proof route independently demands it.
- P27 (narrow three-simple package) stays archived; n=3 residues (rows 12/17
  gaps) are not campaign work.

## Does not count as completion

Narrower-class theorems (special-biserial-only, string-only, hereditary,
bounded n); verification through bounded size; equivalent-strength reductions
without independent proof of the remainder; candidate counterexamples missing
note/certificate/script; status narratives.

## Stance

SPLIT, prove-major. Sustained PROVE effort; standing REFUTE hunt on the live
falsification frontier (non-hereditary, non-preprojective, n ≥ 4; rep-finite
computational scope per owner ruling).

## First-contact battery (from ledger; any new mechanism must pass before sustained work)

Ψ(D₄) (the NMP-killer — any proposed sufficient condition must HOLD there
while normalized matching fails, row 3); the 32-wide out-fork witness
k(1→2→{3,4})/rad², γ=(1,4,0) and the mixed fork γ=(1,5,1) (SBD-transfer
killers, rows 21–22); kA₄/rad³ (γ=(1,5,1)); Ψ(F₄) (large control, 1152 elts);
hereditary Dynkin sanity (NC(W)); n=3 loop-coatom examples (degree-5/6
phenomena, row 30).

## Route registry (wave 1; grouped by mechanism)

- **R1 nested/flexible chain decompositions.** Strongly Sperner via chain
  partitions with nested rank-ranges (Griggs) or Greene–Kleitman-dual chain
  families built from the core fibration — strictly more flexible than
  SBD/SCD; NOT in the dead-end list. First contact: construct on Ψ(D₄).
- **R2 sl₂ / order-raising operators with algebraic gauge.** Proctor: Peck ⟺
  ∃ order-raising U with U^{n−2k}: V_k → V_{n−k} bijective. Build U from
  module data (brick/Hom/Ext weights) over the free-cube stratification
  (rows 5–6); the P2 palindromicity of the c_F is the numerical shadow of a
  hoped-for sl₂. Dead-end guard: raw BB torus gauge on X_{S₄} is dead (row 7);
  frontier 8 explicitly sanctions a *different* compatibility structure.
- **R3 global SBD by a new mechanism** (rest-fixed CJR moves, row 29;
  Petersen-style constructions generalized). Low priority; anything that
  reduces to exchange-rule-style surgery stops there (owner exclusion).
- **R4 fibration/interval induction.** Lower intervals of wide(Λ) should be
  wide posets again (τ-perpendicular reduction; verify precisely — upper
  intervals are FALSIFIED, row 24/W2); Peck-transfer along the core fibration
  with Boolean fibers (ties into R2 via tensor-of-sl₂ arguments).
- **R5 REFUTE sweep.** Three arms: (a) applet: τ-tf special-biserial zoos
  n = 4–6, wide posets + direct strongly-Sperner check; (b) QPA: curated
  non-SB rep-finite families n ≥ 4 (feasibility per tooling recon); (c)
  combinatorial posets: Ψ(H₄) direct d_k check (SBD undecided there — a
  strongly-Sperner verdict by flow would be new), larger Coxeter CLOs.
- **R6 literature.** Sufficient conditions beyond NMP (nested CDs, flows,
  quotient/product theorems), shard/CLO Sperner results, Greene–Kleitman
  algorithmics. Anything found is literature-reported until source-checked.

Binding dead ends (do not re-enter without a materially new mechanism):
Griggs NMP as uniform strategy; raw BB Lefschetz gauges; naive layer-split
SBD transfer; T1-only SBDs; end-peel; membership-only coatom-newness; pure
layer-Hall; W2; the row-69/76 list.

## Tooling guardrails

Owner's Kotlin FD-applet (SB-only enumerators) and QPA only; **no hand-rolled
algebra arithmetic**; FDB-Applet fork banned; the 231-case wide3s dataset is
SUSPECT — do not build on it. Poset-level combinatorics (flows, LP/ILP,
matchings, shard-order generation) is unrestricted. Python via `uv run`.

## Statement-check results (turn 1, recorded)

- Ledger row 28 §10.3 cross-check passed; minimal-witness arithmetic verified:
  [1,8,14,8,1] = (1+t)⁴ + 4t(1+t)², 32 elements, γ=(1,4,0). (Historical now —
  ER dropped as target.)
- This ledger has NO "Adversarial checklist" section; campaign audits run
  against the Dead ends list + conventions block + CAMPAIGN-TEMPLATE
  completion contract.
- Peck ⟺ strongly Sperner here rests on row 1 (rank symmetry + unimodality),
  status unverified/literature, owner-affirmed known. Final write-up must cite
  it as an input.

## Stop conditions

(a) proof surviving audit; (b) certified counterexample; (c) forced handoff —
all live routes blocked at conjecture-strength gaps, with failed-route
registry and exact remaining gaps; (d) owner interrupt. One failed wave is
never a stop. Intermediate lemmas → append-only notes at `proved/agent`,
without interrupting the owner. Multi-agent waves authorized; coordinator
(this session lineage) commits; no owner-imposed resource cap (none named).

## Proposed ledger changes

- Thread Status line: parked → active (full-proof campaign, owner-approved
  2026-07-11; mandate = this note). standing research conventions already updated (authorized
  lasting instruction); LEDGER/INDEX status lines await next consolidation.
- No mathematical rows change yet.
