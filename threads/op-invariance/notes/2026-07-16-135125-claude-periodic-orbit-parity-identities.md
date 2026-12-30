Date: 2026-07-16T13:51:25+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Parity identities on tau-periodic orbits (collision (i) structure)

Standardness reduction: for standard representation-finite algebras the
stable category is the mesh category, so a non-rigid indecomposable
(stable map `Y -> tau Y`) lies in a stable component with cyclic paths,
i.e. `Y` is tau-periodic; the nonstandard exceptions are the classified
characteristic-2 BGRS list.  So the non-rigid corner consists (in the
standard case) of TAU-PERIODIC violations.

## Orbit identities (proved)

Let `Y` be tau-periodic of period `m`, orbit sum `v = sum_i [tau^i Y]`,
middle sum `w = sum_i [theta(tau^i Y)]`.  Summing the mesh columns of
`K = H^{-1}` around the orbit and applying `H K = I`:

    2 H v - H w = chi_orbit          (indicator vector).

Consequences under the numerical package with `E` disjoint from the
orbit:

1. **Trace doubling** (rows restricted to `E`, then `H_EE^{-1}`):
   `u_(W_mid) = 2 u_(V_orb)` — the middles' numerical trace is exactly
   twice the orbit's, in particular even.
2. **Schur parity at orbit points**: for `Z = tau^j Y`,

       2 sum_i S_E(tau^j Y, tau^i Y) - sum_(mid) S_E(tau^j Y, mid) = 1,

   so the total Schur mass of the middles at each orbit point is ODD —
   in particular nonzero: the middles cannot be Schur-silent at the
   orbit.  (For `Z` off the orbit the same combination is even: total
   middle mass congruent to twice the orbit mass.)

These are the first exact parity constraints on the corner: any
tau-periodic violation forces specific odd/even structure on the Schur
complement along its orbit, precisely the arithmetic flavor by which
`k[x]/x^2` escapes (there the parity collides with unimodularity at
`H_EE = [2]`).  The remaining question is whether parity plus the
package's nonnegativity and the tower's limit profile close the corner:
the odd middle mass at every orbit point must be sourced by
`delta`-type obstructions that the trace-doubling constrains mod 2.
Also to handle: `E` meeting the orbit partially (the identity then has
boundary terms on `E cap orbit`), and the nonstandard char-2 list.

## Proposed ledger changes

- Record the standardness reduction and orbit identities 1-2 at
  `proved/agent`; the corner's collision (i) is now a mod-2 argument on
  these identities.
