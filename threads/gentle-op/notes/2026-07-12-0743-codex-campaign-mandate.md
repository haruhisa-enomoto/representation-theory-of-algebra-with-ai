Date: 2026-07-12 07:43 JST
Agent: codex
Type: handoff

# Gentle OP full-proof campaign mandate

Owner approval was given in conversation on 2026-07-12: create a thread distinct
from `op-invariance` and begin a campaign for OP or weak OP on a nice, recognized
class of algebras. The owner further corrected the completion condition: any
counterexample is genuinely important and the campaign should stop and report it.

## Target and conventions

**Target:** For every representation-finite gentle algebra `A` over an
algebraically closed field, prove

`R_Q(A;q) = R_S(A;q)`.

If the graded theorem remains inaccessible, proving
`|L_Q(A)| = |L_S(A)|` for the same full class also resolves the campaign.

Conventions: `A` basic f.d. rep-finite `k`-algebra, **right** modules, `n = |ind A|`. `C ⊆ ind A` quotient-closed iff `ind Fac(add C) = C` (quotients of DIRECT SUMS, not single members); submodule-closed dually. Profile `R_Q(A;q) = Σ_{C∈L_Q} q^{|C|}`; `R_S(A) = R_Q(A^op)` ALWAYS via D-duality (the trivial half). Both `L_Q`, `L_S` are convex geometries. `[k]_q`, `[k]!_q`, `Gauss(a,b)` q-analogues. ORT grades by the MISSING set (`|C_w| = N − ℓ(w)`); profiles grade by size. Cite memos by FILENAME only (CODEX.md milestone numbering is forked and duplicated across MANY ranges — verified duplicates include 1-56, 78-96, 240-242, 256-266, 271-274, 284, 295-298, 306-308, 314-324 — never resolve "memo NNN" by number alone). 2026-07-11/12 file dates are opaque campaign IDs, not future dates.

## Counterexample stop rule

A certified counterexample to graded OP or weak OP for any representation-finite
algebra completes the campaign immediately, whether or not it is gentle. A
graded-OP counterexample is sufficient even if weak OP survives. Certification
means a minimal note, a machine-readable certificate, and an independent
re-verification script under this thread's `data/` and `experiments/` paths.

## Does not count

- a theorem only for an ad hoc quiver shape or another proper gentle subclass;
- the already proved in-degree-one/shared-arrow/branch-separated scopes;
- bounded census agreement or a finite transfer table;
- reduction to the full string PV identity or another target-strength statement
  unless that statement is independently proved;
- an unwritten gluing, overlap, or global-compatibility assertion.

## Stance

**SPLIT, strongly weighted to PROVE.** Maintain independent gentle boundary,
coupled-Horn, and surface/dissection routes. Keep a smaller mechanism-guided
refutation route alive. Do not enlarge the closed gentle census merely to collect
more positive cases.

## Principal routes

1. A finite decorated boundary-transfer system for permitted/forbidden threads,
   with reversal invariance proved after total contraction.
2. Coupled deletion--contraction for peak-stem versus valley-costem Horn systems,
   using the degree-two gentle incidence at genuine crossings.
3. A blossoming/surface/non-kissing aggregate model, if literature or direct work
   connects it to quotient-closed and submodule-closed subcategories.
4. At `q=1`, an ungraded transfer identity if rank is the sole obstruction.
5. A structurally targeted counterexample search outside already exhausted
   positive census cells.

## Battery and guardrails

Use the full battery and Adversarial checklist recorded in `../LEDGER.md`.
Especially: direct-sum quotients, side conventions, A3-fork failure of individual
fibers and brick labels, crossing failure of the uncrossed nerve, and the
equivalent-reduction filter. Literature search is active and exact-source checks
are required before any `proved/literature` claim.

## Completion behavior

Continue across failed proof waves. Return only for a full theorem, certified
counterexample, or a genuine forced handoff. Preserve rigorous intermediate
lemmas and precise blocked routes in append-only notes without treating them as
campaign completion.

## Proposed ledger changes

- Create the active `gentle-op` thread with the exact target, counterexample stop
  rule, route registry, first-contact battery, and initial inherited state in
  `threads/gentle-op/LEDGER.md`.
