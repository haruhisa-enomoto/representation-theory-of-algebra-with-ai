Date: 2026-07-12 01:02 JST
Agent: codex
Type: handoff

# Ultra-campaign handoff: exact linkage target and first global congestion frontier

## Verdict

The field-flexible representation-finite conjecture is **not resolved** in
this campaign turn.  No counterexample was found.  The main advance is a much
sharper exact target, together with new categorical routing theorems, exact
counterexample certificates, substantially enlarged positive evidence, and
several sharp no-go results which prevent repeating equivalent or
insufficient routes.

The viable proof target is now:

> For every representation-finite `A`, every `i<n/2`, and every vertex cut
> between ranks `i` and `n-i` in the saturated wide-inclusion DAG, the cut has
> size at least `w_i`.

This statement is field-independent as a poset assertion.  The categorical
local inputs established here hold for tau-tilting-finite algebras over an
arbitrary field.

## 1. Exact criterion and exact failure certificate

`2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md` proves that a
finite rank-symmetric graded poset is Peck iff, independently for every
`i<n/2`, it has `w_i` vertex-disjoint saturated paths from rank `i` to rank
`n-i`.  This is strictly weaker than SCD: different `i` may use unrelated
path systems.  The proof is Stanley's order-raising criterion plus generic
cover variables and LGV.

`2026-07-12-0029-codex-linkage-cut-antichain-certificate.md` gives the direct
dual certificate.  If an `i`-flow has value `f_i<w_i`, a minimum cut `C`
produces, by longest-chain coloring of the surviving rank window, an explicit
union of `n-2i` antichains of excess exactly

    w_i-f_i.

Thus a failed linkage in a rank-symmetric unimodal wide poset is already a
certified disproof, not merely a failed sufficient test.  The reusable helper
`subcat.sperner.symmetric_linkage_cut_certificate` implements this conversion
and is covered by the Sperner test suite.

P1 Boolean fibers give a canonical partial linkage and the exact residual
deficit

    D_i = (1/2) sum_C |s_C(i)-t_C(i)|,

but routing this deficit is target-strength.  P1/P2 balance alone is
insufficient; direct canonical mirror routing is impossible in the stuck
cases (`2026-07-11-2320-...no-mirror...md`).

## 2. New categorical routing theorems

The tau-exceptional mutation route gives genuine, non-target-equivalent
structure.

- Mutation edges connect the saturated-chain graph of every wide interval;
  every rank-two wide interval has at least two middles.  Exact arbitrary-
  field literature inputs and the wording correction are in notes 0022 and
  0031.
- In a graded lattice, distinct rank-two windows share at most one middle.
  Hence frozen candidate windows form a linear hypergraph.
- Notes 0028 and 0048 prove that **any five feasible equal-rank source--target
  pairs in `wide(A)` admit pairwise vertex-disjoint saturated paths**.  The
  proof inserts a fifth path into four old disjoint paths.  A first five-path
  Hall lock would be `K_4-e`; a lattice triangle identity forces all its upper
  endpoints to coincide, contradicting the old-path disjointness.
- The first unresolved insertion lock has six windows on five middles and is
  necessarily `K_(2,3)`.  The common-join identity in note 0048 does not yet
  collapse its six window endpoints.  Excluding or globally unlocking this
  configuration by brick labels/exact sequences is the sharpest local
  theorem now visible.

The five-path theorem concerns already feasible fixed endpoint pairs.  Even a
solution of the local `K_(2,3)` problem would still need to be assembled into
the full all-endpoint linkage; it must not be advertised as the whole
conjecture without that global argument.

## 3. Core-fiber rigidity and collision evidence

`2026-07-12-0035-codex-residual-linkage-packets.md` proves **Filter-Top
Rigidity**: every wide above a full-support wide is the top of its P1 core
fiber.  Therefore a full/T1-stuck rank-one path changes core fiber at every
intermediate rank and uses exactly `n-3` distinct third fibers.  This kills
every rank-uniform bounded-bridge-fiber packet architecture.

On the full existing 654+183 applet-certified string corpus:

- all 613 full rank-one sources have an individual positive-target path with
  at most one T2 edge;
- all 1,714 genuine five-simple rank-two stuck cores have either a direct
  positive cover (1,390) or a one-Boolean-theft positive escape (324);
- relative to a fixed Boolean baseline, 121/183 five-simple cases have
  minimum total recutting cost strictly above the sum of individual shortest
  costs, with total excess 454.

Thus short local packets exist throughout the checked scope but do not
assemble greedily.  The solver-choice-dependent optimum depth histograms from
the first draft were withdrawn in the append-only correction note 0051; all
retained counts, costs, motifs, and witnesses agree across the two
hash-recorded raw runs.  The promoted verifier is read-only.  A fresh
end-to-end applet execution of that promoted verifier remains pending because
the execution-approval quota rejected the requested rerun; offline replay
against both raw outputs passed.

## 4. Counterexample search status

- The exact fresh n=4/n=5 census has 837/837 strong-Sperner passes and
  654/654 plus 183/183 explicit SCDs, including all three NMP killers.
- The QPA non-special-biserial Dynkin quotient pockets checked in this turn
  all pass (D4/D5/E6 scopes recorded in note 2334).
- The targeted complete one-arrow `n=6` extension family around five high-
  risk `n=5` bases has 49/49 applet-certified representation-finite cases and
  147/147 saturated symmetric linkages.  An independent fresh rerun reproduced
  every poset and path digest.  The tightest nontrivial interior separator
  still had slack 142.

These are bounded positive results, not evidence of exhaustiveness.  No exact
`d_k` or linkage counterexample arose.

## 5. Routes now sharply blocked

- Direct SMC/P2 mirror fibers cannot carry stuck residual paths; third fibers
  are mandatory, and full-support paths need a new core at every rank.
- A universal rank-one theorem applied recursively to every principal lower
  tau-perpendicular interval does not formally imply higher linkages.  Note
  0034 gives a rank-six lattice with Boolean proper lower intervals and a full
  rank-one linkage but an 84-vertex cut against an 85-demand `i=2` linkage.
- Shellability, Cohen--Macaulayness, balanced rank coloring, and interval
  chamber connectivity do not force the cut bound.  Note 0055 gives an
  explicit 42-element rank-symmetric unimodal EL-shellable distributive
  lattice with a five-vertex deficient cut; a twofold expansion retains the
  topology and adds rank-two thickness while still failing.
- The canonical g-complex shelling-restriction Lefschetz basis is obstructed
  already by the 32-wide out-fork (note 2358).  Arbitrary basis freedom makes
  the question equivalent to Peckness.

Hence neither broad topology, interval-only induction, direct mirrors, nor a
bounded local packet is the missing mechanism.

## 6. Recommended next attack

The most focused continuation is:

1. classify the `K_(2,3)` six-window configuration inside wide lattices using
   brick labels of the six covers and the two rank-two reductions;
2. prove either that it is impossible in representation-finite scope or that
   a bounded adjacent-rank backtrack replaces it by an augmentable family;
3. lift that local exchange to arbitrary locked Hall sets, while separately
   controlling endpoint matching; and
4. audit the resulting theorem directly against the min-cut formulation and
   the NMP-killer/large-`n=6` batteries.

Any claimed final lemma must genuinely imply all cut bounds, rather than
rename the residual max-flow assertion.

## Proposed ledger changes

- Keep the MAIN CONJECTURE `open`.
- Add the symmetric-linkage characterization and cut-to-antichain certificate
  as `proved/agent`.
- Add the arbitrary-field interval thickness, five-demand routing theorem,
  triangle collapse, and exact `K_(2,3)` six-path frontier as `proved/agent`,
  with note 0031's wording correction applied.
- Add Filter-Top Rigidity and its exact `n-3` third-fiber corollary as
  `proved/agent`; record the packet counts/collision costs only at their exact
  verified-computational scope and apply note 0051's withdrawal.
- Add the interval-localization and topology constructions as dead-end guards,
  explicitly marked abstract and not asserted to be `wide(A)`.
- Add the 49-case `n=6` one-arrow family as bounded verified-computational
  evidence.  No general consolidation or ledger edit was made in this turn.
