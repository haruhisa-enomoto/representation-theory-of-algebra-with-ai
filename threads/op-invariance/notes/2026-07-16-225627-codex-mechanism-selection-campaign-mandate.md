Date: 2026-07-16T22:56:27+09:00
Agent: codex
Type: handoff
Campaign: op-mechanism-selection
Related strands: canonical-D4-comparison, universal-E-orthogonality, LCP-literature, valid-mesh-falsification

# Mechanism-selection campaign mandate

## Owner authorization and transition

The owner authorized ("go for the agreed plan", 2026-07-16 evening) the
replacement of the two parallel campaigns (representation-directed graded OP,
codex; universal general-scope OP, claude) by one bounded joint
mechanism-selection campaign. This is not an open-ended "prove OP by any
means" campaign. Its objective is to decide whether the present
Hom-matrix/filtered-bar mechanism has a viable route beyond inward hereditary
A3, and to settle the one open statement in the record that is not of OP
strength. The campaign ends at the first coherent decision package; it does
not automatically continue to a general OP proof.

Both prior campaign states are preserved: `ACTIVE-universal.md` becomes a
frozen historical checkpoint, and the prior representation-directed route
registry is superseded by the unified active state in `ACTIVE.md`. All durable
claims (1--115) remain canonical infrastructure. Paper and TeX work are not
authorized by this mandate; paper extraction is a separate owner decision to
be preceded by focused audits of the three durable results (claims 87, 92--93,
and 113).

## Campaign objective

Decide whether the Hom-matrix/filtered-bar mechanism of claims 92--93, 109--110,
and 114--115 has a viable route beyond A3, via two mathematical strands and two
short support tasks.

### Strand 1 (codex): canonical D4 filtered comparison

Construct the complete inward hereditary D4 comparison, retaining both
injective endpoint terms, all three branching occurrences, and the
selected-object filtration; then verify the chain maps and both partial-inverse
composites before minimalization.

Acceptance criteria for success:

1. only the general constructions of claims 114--115 are used, with D4
   entering solely as instantiation data;
2. no chosen basis and no hand-selected matching;
3. equivariance under the arm automorphism `(P_0,10,I_0) <-> (P_2,11,I_2)`;
4. strict preservation of the selected-object (Rees) filtration;
5. all three branching occurrences `8_5, 8_6, 8_7` and both injective end
   walls `I_0, I_2` are retained until totalization;
6. the actual chain equations hold and both partial-inverse composites are
   computed.

An ad hoc D4-specific construction is a naturality obstruction, not success.
The construction must begin with a specification declaring which steps are
claimed general for an arbitrary branching vertex and which are D4
instantiations, so the audit has a declared target.

### Strand 2 (claude): universal E-orthogonality theorem

Prove, for every representation-finite artin algebra and every `E` satisfying
the first two Hom-matrix gates (G0 unimodularity, G1 nonnegative integral
division), that the kernel `K` of a minimal right `add E`-approximation of any
module `W` satisfies `Hom(add E, K) = 0`; or produce a certified
counterexample.

Grading of outcomes (amendment 1 to the draft plan): a proof from G0+G1 alone
is full success (that is the empirically supported strength: ~85,000 instances
with zero failures, including ~40,000 Schur-gate failures). A proof that
additionally needs the Schur gate G2 is a weaker but reportable theorem: it
still advances Gate A, because in the contradiction configuration all gates
are hypotheses. It is recorded as partial success, not discarded. Using
quotient closure of `E` itself, or the desired numerical converse, is vacuous
and counts as failure of the attempt. No new computational batteries: the
existing evidence scope is closed for this strand; the work is proof work.

### Support task A (claude, first): LCP/principal-pivot literature check

Exact-source check of the linear complementarity and principal-pivot-transform
literature (complementary cones, P-/Q-/hidden-Z matrices; Cottle--Pang--Stone,
Tsatsomeros, Tucker) against the reciprocity statement: for the mesh matrix
`K` and deleted set `D`, `M_D = [e_i : i notin D | K e_j : j in D]` with the
predicate `M_D^{-1} >= 0`, compared for `K` versus `K^T`. Deliverable: either
an identified theorem/known-hard classification with exact citations under the
literature rules of `AGENTS.md`, or a bounded negative report. Timebox: one
focused pass; do not develop new theory here.

### Support task B (claude, background compute only): capped falsification search

Cap fixed at launch (amendment 3): (i) exhaustive reciprocity check on all
unvalued valid translation quivers with exactly 6 vertices; (ii) a declared
sample of at most 2,000 valued valid meshes with valuation entries bounded by
3; (iii) one periodic/tube family (untwisted A-type tubes of rank <= 4, length
<= 8). No enlargement of the cap without a new owner decision; no theory
development around intermediate outputs. Results go into the decision package
whatever the outcome. A failure identifying a missing realizability hypothesis
is a campaign-level stop; a clean completion is a strand report only
(amendment 2), folded into the final package.

## Division of responsibility

Codex is the synchronization coordinator: it owns `LEDGER.md`, `CLAIMS.md`,
`ACTIVE.md`, and the affected `threads/INDEX.md` row; verifies and commits all
campaign work; and decides when a result is mature enough for canonical
consolidation. Codex constructs Strand 1.

Claude attacks Strand 2 and performs support tasks A and B, in that priority
order, and independently audits the completed D4 construction after codex
supplies it (no concurrent competing constructions). Claude owns its notes and
working artifacts while active but does not edit the ledger, claim catalog,
active state, or index. Only codex commits.

Each agent uses a distinct WIP marker under `.research-wip/op-invariance/` and
distinct permanent artifact names.

## Coordination protocol

- Agents communicate immediately only when a result changes the other strand.
- No synchronization notes for local calculations. Notes are reserved for a
  proved lemma, a certified obstruction, a substantive correction, or the
  final bounded computation.
- Neither agent opens a new OP-equivalent route during this campaign.
- The fixed A3, D4, and A4 examples are mechanism tests, not census
  invitations.
- Memo discipline: a note may be titled or recorded as progress only if it
  proves a stated lemma in full scope, enlarges a proved OP class, constructs
  and verifies actual comparison maps, certifies a counterexample, or
  decisively kills the current mechanism. Everything else is labelled
  reformulation, finite test, or correction.
- Prior-coverage rule, mechanical: before any absorption or "new formulation"
  note, grep `threads/op-invariance/notes/` and `archive/` for the central
  objects and source identifiers of the would-be discovery.

## Campaign stop conditions

Return to the owner with a decision package on the first of:

1. canonical D4 success (all six acceptance criteria);
2. a precise D4 naturality or chain-level obstruction;
3. proof, partial (G2-dependent) proof, or counterexample for
   E-orthogonality;
4. an exact literature theorem that subsumes or materially changes the matrix
   reciprocity problem;
5. a valid-mesh counterexample identifying a missing realizability
   hypothesis.

Support task B finishing clean is a strand report, not a stop. At the
checkpoint, do not automatically repair or generalize; present the package and
choose the next campaign with the owner.

## Explicit exclusions

During this campaign: no `n>=16` directed classification; no corank-five
revival; no gentle or incidence expansion under this mandate (their own thread
mandates are unaffected but receive no effort from this campaign); no new
positive census inside settled scopes; no new pointwise correspondence or
involution search; no additional peeling/toggle variants; no new OP-equivalent
reformulation lacking an actual new map or theorem; no paper editing.

The matrix reciprocity remains the formal target only for actual AR mesh
matrices in proof work; the broader valid-translation-quiver generality is
exercised solely inside support task B's fixed cap.

## Conventions

`A` is a basic finite-dimensional representation-finite `k`-algebra and all
modules are right modules; `n=|ind A|`. A subset `C` is quotient-closed when
`ind Fac(add C)=C`, using quotients of direct sums, not merely of individual
members; submodule closure is dual. Write `R_Q(A;q)=sum_(C in L_Q)q^|C|`;
duality gives `R_S(A)=R_Q(A^op)`. Both lattices are convex geometries. ORT
grades by the missing set, `|C_w|=N-ell(w)`, whereas profiles grade by
kept-set size. `[k]_q`, `[k]!_q`, and `Gauss(a,b)` have their usual q-analogue
meanings. Memo numbers are multiply forked: cite filenames only.

## Proposed ledger changes

1. Record this mandate under Owner direction; mark the two prior campaigns as
   merged into this bounded campaign, their states preserved.
2. Replace `ACTIVE.md` with the unified two-strand active state; freeze
   `ACTIVE-universal.md` as a checkpoint with a banner.
3. Update the `threads/INDEX.md` op-invariance row (status and top
   opportunity).
4. Advance the shared cutoff to this note.
