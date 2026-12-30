Date: 2026-07-16T17:56:41+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Dichotomy: the factoring inequality, and a scope clarification

## Proved: the factoring inequality

For 0 -> A -> X -> Q -> 0 with X in E and u(Q) >= 0 defining the fake
trace T ([X', T] = [X', Q] on E, [W, T] <= [W, Q] globally):
restriction along iota: A -> X gives dim(Hom(X,T) o iota) =
[X,T] - #{f: X -> T factoring through pi} >= [X,T] - [Q,T], hence

    [A, T] >= [X, Q] - [Q, T]        (using the E-equality at X), so
    Schur(A, Q) = [A,Q] - [A,T] <= [A,Q] + [Q,T] - [X,Q].

COROLLARY: whenever [A, Q] + [Q, T] < [X, Q], branch (b) of the
dichotomy fires.  In the A3 witness (E = {[1,1],[1,3]}) this holds
with equality budget 0 + 0 < 1.  The remaining case of the dichotomy
is [A,Q] + [Q,T] >= [X,Q] — where the collision must instead use the
minimality of Q (all proper quotients of a minimal-dimensional
missing Q lie in add E, so E contains Q's top simples and the
approximation kernel's counts are pinned).

## Scope clarification (important bookkeeping)

Hereditary trees are representation-directed, so the dichotomy's
first ladder rung is ALREADY COVERED by codex's directed knitting
converse.  The dichotomy route's genuine value: (1) a UNIFORM proof
replacing the directed case's Zwara/Schur-orbit argument, and (2) the
only known route into the NON-directed (periodic) mixed-E stratum —
the campaign's actual remaining knitting scope: self-injective-type
algebras with E mixing projectives and tau-periodic stables, where
the atlas/E-layer kills are per-family and the singleton theorem is
the only uniform stratum so far.

## Proposed ledger changes

- Record the factoring inequality at proved/agent; dichotomy's open
  case narrowed to [A,Q] + [Q,T] >= [X,Q] under Q-minimality; scope
  note as above.
