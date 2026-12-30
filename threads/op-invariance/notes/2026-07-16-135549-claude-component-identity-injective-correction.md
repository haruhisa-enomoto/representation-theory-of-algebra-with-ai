Date: 2026-07-16T13:55:49+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Correction: the component identity carries an injective boundary term

`2026-07-16-135352-claude-component-defect-identity.md` overlooked that
middles of stable-component meshes may be PROJECTIVE or INJECTIVE
vertices lying outside the stable component `C`.  Corrected bookkeeping
(same derivation, middles split):

    sum_(Z in C) (2 - outdeg_C(Z)) delta(Z)
      - sum_(projective middles P) m_P delta(P)
      - sum_(injective middles I)  m_I delta(I)  =  1
                                    (E-disjointness hypotheses as before).

In the BASE CASE the projective term vanishes identically: `delta(P) =
[P, Y] - [P, T_Y]` is a coordinate of `dvec Y - dvec T_Y = 0`.  The
injective term does NOT vanish in general, so the correct identity is

    sum_(Z in C) (2 - outdeg_C(Z)) delta(Z)
      = 1 + sum_(injective middles) m_I delta(I)  >= 1,

with `delta(I) >= 0` under the package.  The orbit-level identities of
`2026-07-16-135125` are unaffected except that their middle sums also
include such boundary vertices (where they were already evaluated
correctly; only the ALL-ORBITS summation needed the split).

Effect on the endgame: the leaf-squeeze now also carries injective
boundary mass — the finite Riedtmann-class analysis must track, per
tree class and admissible group, both the leaf-orbit weights and the
injective attachment points.  The `k[x]/x^2` model remains the guide
(there the identity's entire right side concentrates on the single
mixed vertex and unimodularity fails first).

## Proposed ledger changes

- Correct the recorded component identity to the boundary-corrected form
  above (projective term proved zero in the base case; injective term
  retained); endgame description updated accordingly.
