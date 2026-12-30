Date: 2026-07-16T19:04:17+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# The reduced polynomials n_Q, n_S: reciprocity's final reduction system

Same deep-work round, third checkpoint.  All statements below are
proved except where marked; every consequence machine-verified.

## Theorem (reduced polynomial invariance)

For any valid unimodular Gamma possessing a unit-column vertex
(simple projective): (1+q) divides R_Q(Gamma, q), and the quotient

    n_Q(q) := R_Q/(1+q) = the omega-free Q-package polynomial

is INDEPENDENT of the choice of unit-column vertex omega (each choice
gives a free involution by the toggle theorem, and all quotients
equal R_Q/(1+q)).  Mirror: unit-row vertices (final sinks) give
n_S = R_S/(1+q), independent of the choice.  Verified: A2, A3-linear,
A3-inward, D4 (three sinks — all quotients agree; e.g. R_Q(D4) =
(1+q)(1,3,6,10,13,15,15,13,10,6,3,1)).

    RECIPROCITY  <=>  n_Q = n_S.

## The two-peel reduction system (proved recursions)

With z a final sink and omega a simple projective (both exist in the
directed case; z-freeness/omega-freeness anchor-independent by the
theorem):

    n_Q(Gamma) = q n_Q(Gamma-z)     + Y_Q(Gamma-z),
                 Y_Q = #[omega-free Q ^ C1 ^ C2]
    n_S(Gamma) = q n_S(Gamma-omega) + Y_S(Gamma-omega),
                 Y_S = #[z-free S ^ D1 ^ D2]

so by strong induction (reciprocity on all smaller valid quivers),
reciprocity for Gamma reduces to the CROSS-IDENTITY relating
Y_Q(Gamma-z) and Y_S(Gamma-omega) through Gamma'' = Gamma-z-omega —
which is exactly the identity already machine-verified 6/6 (note
185926).  The remaining mathematics: prove that Gamma''-identity in
general.  Its ingredients are all entry-signs of the Schur complement
K_0/K_FF; the peel operations act as REWRITING RULES on Z-linear
combinations of sign-constrained pattern counts (each peel decomposes
every pure term via the four package lines + toggle splittings, both
proved).  Gate B's directed case therefore = termination of this
rewriting at verified base identities — a formalizable finite
program, with no unidentified objects remaining.

Also corrected en route: an earlier debug session's A2 package list
came from the pre-fix knitting matrix; with the corrected K the
package families match hand-computed closure exactly (all simples'
singletons in both L_Q and L_S, |L_Q(A2)| = 6).

## Proposed ledger changes

- Record the reduced-polynomial theorem ((1+q)-divisibility,
  anchor-independence, reciprocity <=> n_Q = n_S) and the two-peel
  reduction system; remaining: the Gamma''-cross-identity via the
  sign-pattern rewriting engine.
