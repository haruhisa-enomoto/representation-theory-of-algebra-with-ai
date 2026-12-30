Date: 2026-07-16T08:16:07+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: long-pivots, boundary-signed-cancellation

# The partner must be an output: equivariance forces the normal-form design

## The argument

The doubled targets of
`2026-07-16-081402-claude-endpoint-acceptance-noninjectivity.md` are not
random: on inward `A3` every collision is a pair `{E, sigma(E)}` forced
onto a `sigma`-fixed target, where `sigma` is the quiver flip
automorphism (e.g. `E = {S_1}` and `{S_3}` both uniquely accept
`F = {S_2}`).  Every ingredient of the construction and of the acceptance
battery is equivariant under algebra automorphisms.  Consequently:

> Any construction of the form "for each candidate F, normalize and test"
> whose tests are automorphism-equivariant will, whenever it uniquely
> accepts a sigma-fixed `F` for some `E` with `sigma(E) != E`, also
> accept it for `sigma(E)` — so it can never induce a bijection.  No
> refinement of F-parametrized acceptance can repair this; refinements
> only empty one claimant's option set.

This refutes the F-as-input design as such, not merely the current tests.

## The corrected design (v4)

The partner must be read off, not guessed:

1. Start from the honest dual-rotated object of `E` alone: the Tr-block
   complexes, the degree-zero stalks at the `Eperp`-vertices, and the
   shifted stalks at the `E`-vertices (the rotated boundary, which is
   where the `E`-provenance lives — the v3 implementation erased it by
   re-parametrizing shifted stalks over the candidate `F`).
2. Exchange (complex-level, per
   `2026-07-16-081019-claude-loop-sector-hom-vacuum-obstruction.md`)
   until stable, with badness defined intrinsically (nonvanishing
   `H^(-1)`, acceptance-obstructions), never with reference to a target
   `F`.
3. Read `F` from the terminal object: the removed support (complement of
   `Supp H^0`, equivalently the shifted-stalk vertices after
   minimization).  The faithful-endpoint lemma then certifies that this
   `F` is submodule-closed; `|F| = |E|` should be forced by the silting
   rank invariance of the exchanges.

The mathematical content becomes exactly termination plus confluence of
the intrinsic exchange — the USO lemmas in their correct home, with
`E`-provenance structurally retained.  Equivariance is then harmless:
`sigma(E)` produces the `sigma`-image of `E`'s terminal object, and the
induced map is automatically equivariant AND injective if normal forms
are unique.

## Proposed ledger changes

- Update O13/G3's design: F-as-input acceptance search is refuted by
  equivariance (this note); the v4 target is the intrinsic terminal
  normal form with the partner read off.  No claim-status changes.
