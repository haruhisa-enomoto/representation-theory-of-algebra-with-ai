Date: 2026-07-16T18:13:52+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The budget lemma in mesh form: complement positivity as knittability

Joining the two afternoon reductions: by the K-side co-package
identities (note 153224), the knitting converse's remaining content
(budget lemma / sliver / non-rigid case) can be posed entirely on the
mesh matrix.  With F = complement of E:

    gates(E)  <=>  det K_FF = +-1,  (K_FF)^{-1} >= 0,
                   -K_{E,F} (K_FF)^{-1} >= 0,

so the converse says: IF the F-block of the AR mesh matrix is
unimodular with entrywise-nonnegative inverse and inward-nonnegative
boundary, THEN E is quotient-closed.  Route (the AR-mesh proof that
ChatGPT's campaign note also points to): K_FF with K_FF^{-1} >= 0 is
exactly the shape of a GENUINE mesh/Hom pair (H K = I with H >= 0 is
the defining global identity, Iyama's phi-calculus); the conditions
should force F to carry its own tau-category structure (partial
translation quiver with valid meshes = the restriction of the AR
quiver, with E-boundary folded in through the third condition), and
then the UNIQUENESS OF KNITTING (tau-categories are determined by
their mesh data — Iyama [I1-I3], already absorbed in the campaign's
2026-07-12 program notes) identifies F's pseudo-Hom (K_FF)^{-1} with
the genuine relative Hom of the subquotient category mod A/[E] —
making the Schur gate's positivity the actual Hom positivity of
A/[E], whence E closed.  In this frame:

- the singleton theorem = the one-point-removed case (F = all but X);
- the budget lemma's [X,Q] overcount = the mesh relation at Q's
  column crossing the E-boundary;
- the sliver's doubly-degenerate configuration = a candidate F-block
  that is NOT the restriction of any valid translation-quiver datum
  (the resonance/validity machinery of gate B applies!).

This makes gates A and B converge: BOTH now run through validity of
partial mesh data — the knitting converse needs "gates => F-block is
valid mesh data", reciprocity needs "valid mesh data => left/right
count symmetry".  The (STAR)/peeling apparatus and the
budget/dichotomy apparatus are the two halves of one theory of
E-boundary mesh blocks.  Next concrete unit: formulate the F-block
validity axioms (translation incidence at the E-boundary) and test
mechanically whether gate-passing F-blocks of the A3/Nakayama censuses
are exactly the valid ones.

## Proposed ledger changes

- Record the mesh-form convergence route; gates A and B share the
  E-boundary mesh-block theory as their common remaining core.
