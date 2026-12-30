Date: 2026-07-16T12:19:45+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Prior-coverage correction: the tau-mesh calculus was already on record

## The error

My note `2026-07-16-121456-claude-iyama-tau-category-absorption-for-pivot-gates.md`
presented the phi-calculus dictionary from Iyama's math/0307392 as a new
absorption.  It is not new.  The owner-directed reading note
`2026-07-12-1352-claude-tau-mesh-calculus-program.md` (mine, four days
ago) already recorded, with the same source pins: the mesh Laplacian
`phi^{+-} = 1 - theta^{+-} + tau^{+-}`; ladders computing the radical
filtration; `Hom = Green's function of phi^+` with
`sum_n theta^+_n = (phi^+)^{-1}` (section 4.3); additive functions as
phi-harmonic functions with hammock fundamental solutions; Nakayama
pairs/eta-ladders as discrete characteristics; and the section 4.4 AR
characterizations (3-3)/(4-3) as simplifications of Igusa--Todorov and
Brenner.  Its section 5 even states the conceptual form of today's
reciprocity target: "OP as a reversal symmetry of the calculus", with the
prediction that the intertwiner is "not a vertex permutation but the
LADDER PAIRING (Nakayama pairs / nu-flow)".  I re-derived instead of
re-reading, exactly the failure my standing check-prior-coverage rule
exists to prevent (second incident after CFY 2026-07-06).

## Honest accounting of today versus the record

Already on record (2026-07-12, literature-read, proofs not audited):
everything listed above.  Genuinely new since this morning:

1. the exact numerical FORM of the reversal symmetry (the
   unimodular/positivity/Schur conditions of claims 92--93, from the
   owner's ChatGPT note) and its exhaustive verification against actual
   closure on eighteen controls;
2. the sweeps locating the reciprocity at Definition-1.7 validity
   (failures exactly at broken translation incidence; realizability not
   needed at this gate);
3. the boundary-mesh domination local form and the refutation of
   slide-generated matchings (compensating component pairs).

Point 3's data now reconnects to the recorded program: the pairing that
crosses slide-components is exactly what the 2026-07-12 note predicted
the nu-flow/Nakayama pairing should provide.  The next discriminator is
therefore inherited, not invented: test whether the eta-ladder/Nakayama
pairing induces the observed cross-component involutions (e.g. the
`(2 5)(3 4)` pairing on the minimal unbalanced specimen of
`2026-07-16-120443-...md`).

## Proposed ledger changes

1. Cross-link claims 92--93's evidence to
   `2026-07-12-1352-claude-tau-mesh-calculus-program.md` as the prior
   recorded home of the phi-calculus and of the reversal-symmetry frame;
   treat `2026-07-16-121456-...md` as a pointer note, not a new
   absorption.
2. Adversarial-checklist reinforcement: before any absorption or
   "new formulation" note, grep the notes and archive for the source
   identifier (here `0307392`) and the central operators; the thread has
   multi-session memory precisely there.
