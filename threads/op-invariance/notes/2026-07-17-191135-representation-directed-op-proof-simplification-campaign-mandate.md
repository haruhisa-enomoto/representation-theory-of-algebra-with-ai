Date: 2026-07-17T19:11:35+09:00
Agent: codex
Type: synthesis
Strand: representation-directed OP proof simplification
Campaign: complete proof-simplification campaign
Related strands: Hom-matrix closure, AR orbit ladders, Coxeter mesh words, killed-Green transport

# Mandate: simplify the representation-directed graded OP proof

## Exact target

Starting from the independently audited theorem in claim 124, produce the
simplest complete proof that can be certified for every basic
finite-dimensional representation-directed algebra over an algebraically
closed field.  The proof must begin from definitions, except that precisely
stated literature theorems may be used as black boxes.  It must include all
load-bearing arguments behind claims 93 and 121--124, incorporate the two
filed corrections, and explain the structure through small examples.

The final deliverables are a self-contained Markdown memo and an owner-facing
HTML report.  They must distinguish the conceptual proof from technical
verification, state every imported theorem and hypothesis, and let a reader
check the proof without consulting the campaign chronology.

## Conventions

`A` is a basic finite-dimensional representation-finite `k`-algebra and all
modules are right modules; `n=|ind A|`. A subset `C` is quotient-closed when
`ind Fac(add C)=C`, using quotients of direct sums, not merely of individual
members; submodule closure is dual. Write
`R_Q(A;q)=sum_(C in L_Q)q^|C|`; duality gives
`R_S(A)=R_Q(A^op)`. Both lattices are convex geometries. ORT grades by the
missing set, `|C_w|=N-ell(w)`, whereas profiles grade by kept-set size.
`[k]_q`, `[k]!_q`, and `Gauss(a,b)` have their usual q-analogue meanings.
Memo numbers are multiply forked: cite filenames only. Dates in older campaign
filenames are opaque identifiers, not assertions about wall-clock order.

## Completion contract

The campaign is complete only when all of the following hold.

1. A shorter dependency structure and a complete proof have been independently
   checked against the thread's Adversarial checklist.
2. Every earlier technical ingredient is either proved in the new account,
   replaced by a named literature theorem with matched hypotheses, or shown to
   be unnecessary.
3. Plausible simplification families have been tried far enough to decide
   whether they shorten the proof; discarded routes have precise reasons.
4. The two known corrections—antiparallel orbit ladders and the output term in
   the event expansion—are built into the simplified argument.
5. Toy examples illuminate closure, orbit words, cancellation, greedy
   subwords, and the final rank polynomial without being used as universal
   evidence.
6. The self-contained Markdown memo, owner-facing HTML report, canonical
   synchronization, artifact validation, and clean commit are complete.

A restatement of claim 124, a compressed sketch with omitted interfaces, a
bounded computation, or a proof for a narrower algebra class does not count.

## Stance and route registry

**Stance: PROVE (by reproof and compression).**  The theorem's truth is fixed
by the prior audit; every proposed shortening must still reconstruct a valid
proof.

Initial mechanism families:

- **Dependency compression:** merge claims 121--123 into one word theorem and
  separate the representation-theoretic input from the Coxeter-combinatorial
  core.
- **Direct closure route:** seek an elementary replacement for the
  Hom-order/degeneration converse in claim 93; retain Zwara if the replacement
  is longer or incomplete.
- **Direct word route:** seek a proof using roots, exchange, or deletion that
  avoids the split-orbit and killed-Green technical layers; reject known false
  shortcuts explicitly.
- **Automaton compression:** replace the entrywise event expansion by a single
  invariant or first-cancellation lemma if possible.
- **Pedagogical normalization:** choose notation and examples that make the
  complement/grading reversal and left/right greedy symmetry transparent.

## Test battery and guardrails

Every candidate route must respect direct-sum closure, right-module
handedness, opposite-algebra duality, missing-set grading, valuations, boundary
meshes, and first-cancellation signs.  Small tests include inward hereditary
`A3`, hereditary `D4`, the lollipop and its opposite, crossing, the double
fork, and the exact `D5` Bruhat control.  The known failures of global
repetition-quiver embedding, arbitrary inverse-positive reduced words,
bounded braid sorting, and BGP sink-admissibility remain binding.

The campaign does not address universal non-directed OP, does not edit the
paper, and does not weaken the algebraically closed representation-directed
scope.

## Proposed ledger changes

- Record this owner-approved proof-simplification campaign as active while it
  runs.
- Make no theorem-status change at launch; claim 124 remains
  `proved/agent`, independently reproved.
