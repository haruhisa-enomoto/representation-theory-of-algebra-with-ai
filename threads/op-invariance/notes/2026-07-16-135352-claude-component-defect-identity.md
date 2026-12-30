Date: 2026-07-16T13:53:52+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The component defect identity (mod-2 argument, first global form)

Setting as in `2026-07-16-135125` (standard case: tau-periodic violation
`Y`, stable component `C` of the AR quiver, defect column
`delta = H(e_Y - u~) >= 0`).  Two proved steps:

1. **Symmetrized orbit pairing.**  The reversed quiver has the same
   orbit sums and middle sums (`K^T` is the reversed mesh matrix, and
   the orbit's theta^+ and theta^- middle multisets agree), so BOTH
   `H(2v - w) = chi_O` and `H^T(2v - w) = chi_O`.  Pairing the second
   against `e_Y - u~`:

       2 sum_(i) delta(tau^i Y) - sum_(middles) delta(M)
         = [Y in O] - sum_(X in O cap E) u_Y(X).

   For `Y`'s own orbit disjoint from `E`: the middle defect mass is ODD;
   for any other `E`-disjoint periodic orbit: EVEN.  In particular some
   mesh middle of `Y`'s orbit carries strictly positive defect.
2. **Component identity.**  In the standard case every vertex of `C` is
   tau-periodic; summing the orbit identities over all orbits of `C`
   (assume `C cap E` empty; otherwise explicit boundary terms
   `- sum u_Y(X)` appear):

       sum_(Z in C) (2 - outdeg_C(Z)) . delta(Z) = 1.

   For the Dynkin tree classes this weights leaf-type orbits `+1`,
   valency-3 orbits `-1`, valency-2 orbits `0`: the defect must
   distribute over the component with alternating boundary weights
   summing to exactly one — an extremely rigid global constraint given
   that `delta >= 0` is also confined to the kernel tau-fan and to
   `{X : stable Hom(X, tau Y) != 0}`.

The corner's endgame is now: classify the possible `(C, E-boundary)`
configurations against identity 2 (finitely many Dynkin tree classes and
admissible groups), using the confinement to squeeze `delta` onto
leaf-orbits and then testing the leaf case against unimodularity (the
`k[x]/x^2` escape is exactly a leaf-orbit with `H_EE = [2]`).  This is
finite case analysis over the Riedtmann classification of stable
components — a bounded, checkable program, though not completed here.

## Proposed ledger changes

- Record identities 1-2 at `proved/agent` (with the stated
  `E`-disjointness hypotheses); the corner's remaining work is the
  finite Riedtmann-class case analysis plus `E`-boundary terms and the
  char-2 nonstandard list.
