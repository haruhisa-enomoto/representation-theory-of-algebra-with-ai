Date: 2026-07-16T20:02:52+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The exact anatomy of the Schur gate (claim 94 sharpened)

Derived and machine-verified (226/226 diagonal instances over all
gate-1-passing E on A3 and cyclic Nakayama rad^2):

    Schur(V, W)  =  dim Hom_{C/[E]}(V, W)  -  delta_V(K_W)

where C/[E] is the additive quotient (maps modulo those factoring
through add E), K_W = kernel of the minimal right E-approximation of
W, and delta_V(K_W) = the Schur pairing of V against that kernel.

Derivation (uses only proved pieces): dim[E](V,W) = [V, T_0(W)] -
[V, K_W] (factoring = composition with the approximation; kernel =
maps into K_W); cover exactness at W gives u(W) = m(T_0(W)) - u(K_W);
subtract.  Consequences:

1. dim End_{C/[E]}(W) >= 1 for W notin add E UNCONDITIONALLY (the
   identity map does not factor through add E — else W is a retract
   of E-material).  Hence

       (D)  <=>  delta_W(K_W) <= dim End_{C/[E]}(W) - 1,

   i.e. W's Schur pairing against its own approximation kernel is
   strictly dominated by its quotient-endomorphism space.  In the
   brick-in-quotient case: (D) <=> delta_W(K_W) = 0.
2. Iterating on K_W: Schur is the Euler characteristic of
   quotient-Homs along the approximation-kernel resolution
   W, K^{(1)}, K^{(2)}, ...: in the directed case the resolution
   terminates (proved by triangularity: diag == 1 forces the
   alternating tail to vanish); the periodic case's termination is
   exactly the ladder question — now posed as finiteness of the
   iterated E-approximation-kernel sequence under the gates.
3. The gates' Schur >= 0 reads: delta_V(K_W) <= Hom_q(V, W) for ALL
   pairs — a closed system of inequalities on the quotient category,
   the natural home for the off-diagonal accounting of (**).

## Proposed ledger changes

- Record the anatomy identity (verified 226/226) at proved/agent;
  (D) rephrased as kernel-pairing domination; termination of the
  iterated approximation kernels = the surviving analytic input.
