Date: 2026-07-11 16:36 JST
Agent: claude
Type: handoff

# Weak-OP campaign mandate (owner-directed, count version)

Owner directive (this session): tackle, as a campaign, the weaker version of
Conjecture OP — the NUMBER of quotient-closed subcategories equals the number
of submodule-closed subcategories. Owner approved launch at xhigh effort.

## Target

**Conjecture WOP.** For every basic finite-dimensional representation-finite
algebra `A` (right modules, conventions copied from the op-invariance ledger
header): `#L_Q(A) = #L_S(A)`, equivalently `R_Q(A;1) = R_S(A;1)`,
equivalently `#L_Q(A) = #L_Q(A^op)`.

WOP is the `q = 1` evaluation of Conjecture OP. Every proved OP class theorem
(ledger rows 1-6, 5a, 9, 10 incl. `n <= 6`) already implies WOP on its class;
those classes never count as campaign progress.

## Stance

PROVE. A WOP counterexample is an OP counterexample; the 300+-algebra census
(row 19) and today's equivariant hunt make small refutation implausible.
Refutation effort is limited to mechanisms that arise anyway inside the PROVE
probes.

## Completion contract

Full proof of WOP for every rep-finite algebra surviving the ledger's
Adversarial checklist, or a certified counterexample (note + certificate in
`data/op-invariance/` + re-verification script). Not completion: narrower
class theorems (recorded as intermediate results); bounded verification;
reduction to the faithful-count identity `f_Q(A) = f_S(A)` for all rep-finite
`A`, which is EQUIVALENT to WOP by the bi-closure localization (row 11 at
`q = 1`), unless that identity receives an independent proof.

## What is genuinely new at q = 1 (route registry)

- **R1 — Ringel filter upgrade (faithful counting).** The bottom cell of the
  WOP faithful normal form is literature: `|ind Fac(inj)| = |ind Sub(proj)|`
  (Ringel torsionless duality, ledger row 13). WOP is exactly this aggregate
  equality upgraded from the minimal faithful cell to the full faithful
  filters `{C in L_Q : C ⊇ inj}` vs `{D in L_S : D ⊇ proj}`. Seek an
  Auslander-Bridger/homological counting mechanism; equivalently, count
  right- vs left-projective idempotent trace ideals of the Auslander algebra
  (flag/incidence versions are dead per note 2026-07-11-1617 — only the bare
  count can survive).
- **R2 — Finite-field species WOP via descent.** At `q = 1` the orbit-weight
  obstruction of note 2026-07-11-1553 Cor. 3.2 VANISHES: counting invariant
  closed sets upstairs suffices. Descent + ORT over the splitting field +
  sigma-equivariance of `w -> C_w` should give `#L_Q = |W^sigma| = #L_S` for
  hereditary algebras over finite fields — a WOP class theorem where graded
  OP (row 26) is open. Requires an independent audit of the descent note's
  Theorem 2.1/Prop 3.1 first.
- **R3 — q=1 shadows of gradedly-dead refinements.** Killed already:
  maximal-string contraction fibers differ at q=1 too (A3 fork 8 vs 4, memo
  2026-07-07-2027). Still untested at q=1: per-E line fiber counts; support-
  only refinements; candidate natural bijections between faithful strata
  (tau-shift-then-close). Test on the battery before theory investment.
- **R4 — Weak string PV at q=1** (row 25 shadow): only via mechanisms that
  keep deletion/contraction coupled or find an unmarked Tutte-style
  evaluation; single-fiber matching is dead even for counts.

## Battery (from the ledger checklist)

Hereditary A3 fork `1->2<-3`, A3-zigzag, D4-star, lollipop + op, crossing,
cycle/crossed bowties, loop_x2, commutative square, Brauer star/line
quotients.

## Guardrails

ORT/Weyl is benchmark, never proof input, EXCEPT where explicitly imported as
literature with exact-source audit (R2 uses ORT as a cited theorem over the
splitting field, which is legitimate literature use, not benchmark leakage —
flagged for owner review). Closed census scopes are not extended. Dead ends
are binding. Shared mode with the live codex graded-OP campaign; no file or
frontier collisions: this campaign owns the count-only target.

## Proposed ledger changes

None yet (mandate only).
