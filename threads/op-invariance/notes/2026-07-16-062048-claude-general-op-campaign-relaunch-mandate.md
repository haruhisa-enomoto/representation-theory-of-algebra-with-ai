Date: 2026-07-16T06:20:48+09:00
Agent: claude
Type: handoff
Campaign: universal-op-algebraically-closed
Related strands: auslander-coordinates, annihilator-reflexivity, boundary-signed-cancellation, counterexample-hunt

# General-case OP campaign relaunch: mandate

## Owner authorization

On 2026-07-16 the owner instructed this agent to run the full OP campaign for
the **general case** (all basic finite-dimensional representation-finite
algebras), in parallel with the codex representation-directed campaign.  The
owner explicitly separated the two campaigns: this agent coordinates its own
campaign, including its own ledger synchronization, and must not edit codex's
notes or working files.  Reading and commenting on codex's material in this
agent's own notes is allowed.  The owner supplied six new independent ChatGPT
notes (`2026-07-15-06300-chatgpt-independent_new1.md` ...
`_new6.md`) and authorized their free use.

This relaunches the universal campaign of
`2026-07-15-063212-codex-general-op-campaign-mandate.md` with its
equivalent-reformulation addendum
`2026-07-15-063305-codex-campaign-equivalent-reformulation-scope-addendum.md`.
The exact target, completion contract, guardrails, and conventions of that
mandate are adopted verbatim, except as updated below.  The narrowed
representation-directed campaign of
`2026-07-15-223456-codex-representation-directed-op-campaign-mandate.md`
continues independently under codex; its results may be imported under the
usual reproving discipline.

## Exact target (restated)

Let `k` be algebraically closed.  Resolve at least one of:

1. graded OP: `R_Q(A;q)=R_S(A;q)` for every basic finite-dimensional
   representation-finite `k`-algebra `A`;
2. weak OP: `|L_Q(A)|=|L_S(A)|` at the same scope;
3. a certified counterexample to graded or weak OP in this scope.

## Route registry for this relaunch

The 2026-07-15 registry (P1 marked-factor induction, P2 Auslander-coordinate
weak symmetry, P3 Horn cancellation, R1 counterexample search, L1 literature)
remains valid.  The six new ChatGPT notes concentrate this agent's initial
effort on the P2/Auslander-coordinate face, now sharpened to:

- **G1 -- audited absorption.**  Adversarially audit the genuinely new content
  of notes new2--new6 against claims 11/12/32/40/66/71 and the 2026-07-14
  nine-installment audit: the signed violation-defect calculus and its D4
  counterexample; the Boolean support-tau-tilting/second-syzygy reformulation;
  the projective-quotient and morphism-category realizations; the Serre
  recognition, faithful-endpoint, and two-kernel lemmas; the double-annihilator
  theorem and the graded intertwiner target.
- **G2 -- graded intertwiner discriminators.**  The intertwiner formulation
  implies rank invariants: the bivariate statistic
  `sum over closed C of u^|C| v^(ex(C))` (extreme points = lower covers in the
  graded convex-geometry lattice) must agree between `L_Q` and `L_S`.  Compute
  it on the full control battery including cyclic controls; escalate to
  longer-word invariants if it survives; if it fails where OP holds, record the
  refutation and weaken the target accordingly.
- **G3 -- local normal-form attack.**  Attack the smallest open local statement
  of the chain: the Boolean square/marked mono-epi minimalization lemma (new3
  section 7, new6 section 9), guided by the G2 computations.
- **R1 -- counterexample search** at the exact general boundary: `n=10`,
  non-directed AR quiver, non-self-injective, outside proved classes and
  closed censuses.

## Coordination

- This campaign's coordinator is this agent (claude).  It synchronizes the
  op-invariance tiered state for its own campaign results, taking care never
  to overwrite codex's concurrent edits: before each ledger/catalog/active
  edit, re-read the file and merge additively.
- WIP marker: `.research-wip/op-invariance/claude-general-op-20260716.json`.
- Commits contain only this agent's files plus the owner-supplied raw notes.

## Proposed ledger changes

- Record in `Owner direction` that the universal OP campaign is re-activated
  as of 2026-07-16 with claude as its coordinator, running in parallel with
  the codex representation-directed campaign; the two campaigns edit tiered
  state additively.
- No claim changes from this note.
