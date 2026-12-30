Date: 2026-07-17T17:34:46+09:00
Agent: codex
Type: synthesis
Campaign: representation-directed graded OP
Related strands: killed-Green duality, Coxeter/mesh sorting, E-orthogonality, source-hammock currents

# Synchronization: representation-directed graded OP is proved at agent status

This synchronization covers every OP note after
`2026-07-17-005302-merged-mechanism-selection-campaign-decision-and-synchronization.md`
through the same-day G6 absorption note.  It consolidates the two parallel
representation-directed campaigns, the intervening bounded mechanism tests,
and both final corrections.  The owner has said not to relaunch the parallel
agent after its rate-limit stop.

## New established boundary

Let `A` be a basic finite-dimensional representation-directed algebra over an
algebraically closed field and put `N=|ind A|`.  The package ending in
`2026-07-17-170538-representation-directed-graded-op-proof-synthesis.md`, with
the two corrections cited below, proves at `proved/agent` status that there are
a finite simple orbit graph `Delta`, its Coxeter group `W(Delta)` (possibly
infinite), and a reduced full Auslander--Reiten mesh word `R` spelling an
element `w_A` of length `N`, such that

```text
R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)).
```

The principal Bruhat interval is finite even when `W(Delta)` is infinite.
Quotient-closed subcategories are the complements of the greedy-left reduced
supports `left_R(u)`; submodule-closed subcategories are the complements of
the greedy-right supports `right_R(u)`.  The map

```text
ind A-left_R(u)  ->  ind A-right_R(u)
```

is therefore an explicit cardinality-preserving bijection.  Disconnected
algebras follow by products.  This subsumes the earlier representation-directed
boundary through fifteen indecomposables but does not change the status of OP
for arbitrary representation-finite algebras, which remains open.

## Proof mechanism consolidated

The proof has four load-bearing pieces.

1. Intrinsic two-orbit ladder geometry holds in the finite acyclic
   Auslander--Reiten quiver.  Every adjacent pair of translation orbits has a
   unique maximal alternating ladder; parallel and antiparallel competitors
   both create oriented cycles.  This supplies the interval geometry without
   a global embedding in one repetition quiver.
2. Splitting selected translation-orbit runs produces an interval-alternating
   Coxeter word whose graded local word mesh is the selected principal
   Auslander--Reiten mesh.  For interval-alternating words, reducedness is
   equivalent both to nonnegativity of the inverse mesh at `t=1` and to
   coefficientwise nonnegativity of its graded inverse.
3. The killed-Green row automaton and its exact event expansion identify the
   remaining off-diagonal signs with Coxeter cancellation.  A reduced support
   is quotient-good exactly when it is greedy-left; passage to `A^op` gives
   greedy-right supports on the submodule side.
4. The Hom-matrix principal-pivot characterization of closure identifies these
   matrix packages with the actual quotient- and submodule-closed
   subcategories.

The completed argument has been independently attacked at the local-ladder,
interval-mesh, event-expansion, and final-interface levels.  The interrupted
parallel G6 round also reran and refereed the committed G4--G5 calculations;
its useful conclusions are absorbed in
`2026-07-17-172821-claude-g6-audit-absorption-and-campaign-closure.md`.

## Corrections incorporated

- `2026-07-17-163931-converse-pairing-vector-convention-correction.md`
  fixes the vector convention in the interval-word converse.
- `2026-07-17-170853-opposite-orbit-ladders-exclusion-correction.md`
  supplies the missing antiparallel-ladder exclusion.
- `2026-07-17-171410-event-expansion-output-index-correction.md` adds the
  output mask term `-d_x` to the scalar event expansion.  At every cancellation
  used by the proof `d_x=0`, so no downstream sign argument changes.

No correction lowers the theorem's status or scope.

## Other durable results in the covered period

- Under `G1`, every restricted representable on `add E` is projective for a
  representation-directed algebra over an algebraically closed field.
  Equivalently, kernels of minimal right `add E`-approximations are
  Hom-orthogonal to `add E`.  This proves Gate A's former `(A1)` target at its
  empirically predicted strength in the directed scope.  The earlier brick
  strata and Auslander-corner reduction remain useful outside that scope.
- The unique nonhereditary fifteen-object binomial control has an exact `D5`
  Bruhat model: all 840 quotient and 840 submodule states are complementary
  greedy supports for each of 492 Hom-compatible reduced words, and the
  inverse Hom matrix is the local Coxeter-word mesh.
- Universal source-hammock current nonnegativity is refuted by the certified
  `poset_n5_a` source.  The order-averaged Shapley current is canonical at
  `q=1`, but independent characteristic-cycle cancellation and the simpler
  constant/reflection-symmetric interpolation mechanisms are also refuted.
- Three tempting Coxeter shortcuts are false: arbitrary reduced words need
  not have greedy-support inverse positivity; a positive root-basis cone need
  not be an inversion set in any chamber; and a reduced selected mesh word
  need not be BGP sink-admissible.  A global full repetition-quiver embedding
  is likewise not implied by the bare local translation axioms.  The
  interval-alternating and intrinsic-ladder hypotheses are the correct repair.

The five new computation packages for these finite controls have matching
scripts, JSON data, and result summaries, and were rerun successfully during
cleanup.

## Claim consolidation

Add stable claims 117--124 for, respectively:

- the E-orthogonality strata/Auslander-corner package;
- representation-directed `G1` projectivity and E-orthogonality;
- the exact nonhereditary `D5` Bruhat model;
- the Coxeter/realizability shortcut counterexamples;
- intrinsic two-orbit ladders and the global-embedding no-go;
- split-orbit interval-alternating mesh positivity;
- killed-Green row transport and the greedy-support dictionary;
- representation-directed graded OP and its Bruhat formula.

Update claims 77, 87, 93, 100, 109, and 112 only along their existing
lineages.  In particular, claim 87 remains as an independent classification
result but is subsumed as the representation-directed boundary by claim 124;
claim 93's broader arbitrary-valid-mesh reciprocity remains open; and Gate A
E-orthogonality remains open outside the proved representation-directed and
special strata.

## Intentionally note-only work

The two campaign mandates, the exploratory split-orbit/reflection-functor
route, the duplicate intrinsic-ladder derivation, and the narrow unfinished G6
hourglass subcases remain notes rather than separate claims.  The imported
`2026-07-17-170000-chatgpt-rep-directed-new-response.md` anticipated the
Bruhat formula but is superseded by the checked synthesis; in particular its
finite-Weyl wording is not retained.  Source/Shapley finite controls enter only
as evidence for the amended mechanism claims, not as new OP claims.

## Campaign disposition

Both representation-directed campaigns are closed and inactive.  Their
durable result is the theorem above; the unfinished G6 residue and its planned
holonomy round are unnecessary.  Universal OP remains an active mathematical
question, but no proof campaign is currently running.  Owner praise does not
upgrade any proof from `proved/agent` to `proved/owner-checked`.

## Proposed ledger changes

- Replace the representation-directed `n<=15` boundary in the theory map by
  the full graded theorem and Bruhat-interval formula, while retaining the
  small-size classifications as independent results.
- State that actual representation-directed AR-mesh reciprocity is proved;
  keep broader valid-mesh reciprocity open.
- Remove the completed interacting-mesh opportunity and rewrite the Gate A
  opportunity for the genuinely open non-directed scope.
- Add the four false-shortcut cautions to the durable dead-end map.
- Set `Active mode: none`, keep the thread `active`, and record that the
  parallel agent is not to be relaunched.
- Synchronize `CLAIMS.md`, `LEDGER.md`, and the OP row of `threads/INDEX.md`
  through this note.
