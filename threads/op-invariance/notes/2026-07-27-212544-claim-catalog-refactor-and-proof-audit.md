# Claim catalog refactor and proof audit

Date: 2026-07-27T21:25:44+09:00
Agent: codex
Type: canonical correction and proof audit

## Outcome

The live `CLAIMS.md` has been reduced from 142 headings (including the
nonintegral labels `5a` and `23a`) to 18 consecutive prerequisite claims.
The new catalog applies strict subsumption: once a theorem contains its
bounded stages or special cases with the same conclusion and scope, only the
stronger theorem remains.  Git and the permanent notes, not the live catalog,
preserve the route by which it was found.

The surviving entries are limited to:

- broad, non-subsumed OP class theorems;
- the universal coefficient and annihilator-localization packages;
- two sharp mechanism boundaries;
- one general perpendicular-category theorem;
- the independently reusable Coxeter-mesh and categorical closure theorems;
- the representation-directed classification; and
- the proved covering reductions that define the current universal frontier.

Special-case formulas, proof-internal lemmas, closed computations, stalled
programs, open conjectures, and cross-thread summaries were removed even when
their underlying notes remain mathematically useful.

## Proof-surface correction

`paper/op_invariance/op_theorem.tex` is not the most recent OP manuscript.  Its
last commit is `3ac6f23` (2026-07-11), and it remains the relevant source for
the older in-degree-one acyclic/loop reduction, radical-square-zero theorem,
and branch-separated theorem.

The current representation-directed proof is
`threads/op-invariance/representation-directed-graded-op-categorical-proof.tex`;
its last commit is `133a319` (2026-07-20).  That thread-local TeX, together
with `2026-07-17-185208-representation-directed-graded-op-complete-proof-audit.md`
and the 2026-07-20 streamlined audits, is the primary proof surface for the
current representation-directed theorem.  The older paper must not be cited
as if it contained that later proof.

## Mathematical audit verdict

The broad class theorems retained as new claims 1--8 were checked against
their proof or independent audit records.  In particular:

- the Nakayama proof handles quotients and submodules of direct sums by
  uniserial image/kernel comparability and is field-independent;
- the radical-square-zero proof has the repaired algebraically closed scope,
  full separated graph, idempotent-lifting step, and correct ORT grading;
- the branch-separated formula uses the exact `i_0` and meeting-vertex
  correction from the current theorem statement;
- the cyclic in-degree-one extension has both required parts: the flag
  telescope and the proved Theta-constancy/product formula for its descent
  lemma;
- the projective-injective-middle theorem was independently reconstructed
  over an arbitrary Artin base;
- the Dynkin-quotient proof includes the repaired all-ADE heap argument and
  the exact factor-algebra passage;
- the level-four entry is the conjunction of the audited lower-level,
  corank-three, bottom-four, and corank-four results, not a new extrapolation;
  and
- annihilator localization retains the essential quantification over every
  quotient `A/I`.

For the directed package, the interval-alternating mesh proof, trace/right-
rejective criterion, mixed-basis criterion, and final Bruhat classification
were checked through the independent complete reproof and the later
streamlined dependency audit.  No circular use of full-word reducedness
remains: it is obtained after the closure equivalence by applying it to the
full omitted set.

For the covering package, the push-down proof correctly replaces a map
downstairs by a finite direct sum of its lifted components, so collective
generation is preserved.  The full-cover classification states its local
finiteness, brick, mesh, and simply-laced ladder hypotheses explicitly.  The
free-deck checkpoint proves only the voltage-matrix, translation-incidence,
automaton, and exterior-Lefschetz reductions retained in the new catalog.
The cyclic reversal identity, the arbitrary-free-group network identity, and
universal OP remain open.

Large census claims were not recomputed.  Their exact scopes remain in their
notes and certificates, and no universal theorem was inferred from them.

## Quarantined and corrected lineages

The following old catalog lineages must not be used as live prerequisites.
They remain recoverable here, in their original notes, and in Git history.

1. **Old 23 and 137: stale open wording.**  Old 23 had status
   `proved/agent` while its statement still said the assembly telescope was
   missing; old 137 likewise described F3 as open after it had been proved.
   The consolidated theorem is new claim 4 (old 138).
2. **Old 78--87 and 119: bounded stages.**  These dimension-by-dimension
   representation-directed milestones are strictly subsumed by new claim 14
   (old 124) and have no independent live scope.
3. **Old 135: duplicate theorem.**  It explicitly rederived old 2.  Only new
   claim 1 remains.
4. **Old 132: stable/full-orbit conflation.**  Its former claim that the
   Coxeter model disappears upstairs was false because it omitted
   projective/injective boundary orbits.  New claim 16 retains only finite
   canonicity and the genuine restriction obstruction; new claim 17 contains
   the corrected full-orbit theorem.
5. **Old 133: false self-opposite shortcut.**  Equality of Riedtmann type does
   not imply `A ~= A^op`, and standard self-injective algebras are not a
   trivial OP class.  The locality observation and Nakayama calibration are
   either subsumed or remain historical; no new claim depends on the
   retracted shortcut.
6. **Old 114--115: failed filtered-bar globalization.**  Their local bar maps
   survive in the notes, but the proposed global recipe failed its canonical
   `D_4` acceptance test and lacks the required filtration, projector lifts,
   reverse map, and composites.  No live claim depends on that globalization.
7. **Old 134: false and wrong-primary shape conjecture.**  The q-integer
   factorization is refuted, while the correct profile-shape work belongs to
   `bh-campaign`.  It has no place in this catalog.
8. **Old 136: computational converses.**  Only the easy directions of its
   collapse criterion were proved universally; the converses were a
   58-algebra computation.  The standing direct-sum warning is already
   represented more sharply by new claim 10 and the project foundations.
9. **Old 140: mixed proved/open checkpoint.**  New claim 18 retains only the
   proved reductions.  Its conjectural reversal and network identities are
   current opportunities, not established claims.

No surviving claim was found to depend on any of these false, stale, or
unproved parts.  Therefore a separate contaminated theorem catalog is not
needed: this correction note is the quarantine record, while the live
catalog contains only the audited survivors.

## Coordinate reconciliation

The principal old-to-new coordinates are:

```text
old 2            -> new 1
old 4            -> new 2
old 5            -> new 3
old 138          -> new 4
old 37 (PI part) -> new 5
old 34           -> new 6
old 10,29,35     -> new 7
old 11 + 12 core -> new 8
old 55           -> new 9
old 77 + 93 no-go-> new 10
old 113          -> new 11
old 122          -> new 12
old 126 + 93 core-> new 13
old 124          -> new 14
old 131          -> new 15
old 132 core     -> new 16
old 139          -> new 17
old 140 proved   -> new 18
```

All other old identifiers intentionally have no live replacement.  Historical
notes need not be rewritten; present-facing foundations, ledgers, and claim
dependencies must use the new coordinates.

## Canonical implications

- Replace `threads/op-invariance/CLAIMS.md` by the 18-entry current catalog.
- Rewrite `threads/op-invariance/LEDGER.md` as a present-facing map using the
  new coordinates.
- Update present-facing cross-thread references and project foundations.
- Keep the thread parked and universal OP open.
