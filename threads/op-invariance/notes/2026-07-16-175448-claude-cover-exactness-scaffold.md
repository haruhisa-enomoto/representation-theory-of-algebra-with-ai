Date: 2026-07-16T17:54:48+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Cover-exactness scaffold for the dichotomy proof

Setup for proving the absorption dichotomy (note 200240).  E passes
all gates; Q a missing quotient of some X in E.  Two proved
identities anchor the induction:

1. **Generation**: Q in Gen(X) <= Gen(E), so the minimal right
   add-E-approximation g: T_0 -> Q is EPI: 0 -> K -> T_0 -> Q -> 0,
   and by the approximation property Hom(X', g) is surjective for
   every X' in E, giving the exact count
       [X', T_0] = [X', K] + [X', Q]      for all X' in E.
2. **E-equality**: the gate-1 trace u(Q) >= 0 (assumed passing)
   defines T with [X', T] = [X', Q] on E and (Schur columns)
   T <=_Hom Q globally.  Combining with 1:
       [X', T_0] = [X', K] + [X', T]      for all X' in E
   — on E-functionals the cover decomposes numerically as K + T.

Induction frame (dim Q): if K = 0 then Q iso T_0 in add E, done.
Else K != 0 and the identity says the fake trace T "absorbs" the
cover minus the kernel.  The dichotomy's branch (b) (Schur(A, Q) < 0)
should emerge as: when u(Q) >= 0 AND unimodularity holds, apply the
identity to the FIRST-MISSING sequence 0 -> A -> X -> Q -> 0 —
right-minimality forces the composite count [A, Q] to fall short of
[A, T] by exactly the class of pi (the rank-one overcount of the
census), i.e. Schur(A, Q) = -[pi-obstruction] < 0.  The gap to
close: prove Hom(A, g)'s image misses the connecting class when
Q notin add E — candidate tool: the defect formula d(W) = [W,A] -
[W,X] + [W,Q] (>= 0, = 0 iff W-maps lift) evaluated against u and
against the cover kernel K (note d(X') for X' in E measures exactly
the non-approximating part of pi).

Everything above is hypothesis-free bookkeeping except the final
paragraph, which is the named remaining step (rank-one collision).
Ladder unchanged: hereditary trees -> directed mesh -> periodic.

## Proposed ledger changes

- Record identities 1-2 at proved/agent (cover-exactness scaffold);
  rank-one collision is the dichotomy's remaining step.
