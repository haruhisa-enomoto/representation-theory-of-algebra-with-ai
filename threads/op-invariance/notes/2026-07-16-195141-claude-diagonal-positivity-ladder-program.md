Date: 2026-07-16T19:51:41+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Diagonal positivity: (**) 's rigid core; directed case PROVED;
# ladder-termination program for the periodic case

Continuing the (**) reduction (194756).  Structure of the attack:

## (D) Diagonal positivity

    For E passing the gates and any W notin E:
        Schur diagonal delta_W(W) = (K_FF^{-1})[W, W] >= 1.

(D) is (**) 's rigid core: delta_K(K) >= #(out-of-E summands of K)
via (D), which gives (**) whenever Ext^1(K, K) < that count (in
particular rigid K with K notin add E).

## Directed case of (D): PROVED

In a directed valid quiver, order F topologically: K_FF = I + T - A
is unit-triangular (tau and arrow entries both point one way), so
K_FF^{-1} = sum of powers of a nilpotent matrix and its diagonal is
IDENTICALLY 1 (no closed mesh paths in a DAG).  This also explains
the universal "gap = 1": on the directed strata the Green's diagonal
carries exactly the trivial ladder.

## Periodic case: verified + proof program

Machine census on Lambda(2,2), (3,2), (2,3), (3,3), (2,4) — every
gates-passing E (8, 26, 15, 63, 24 of them), every outside member:
min diagonal = 1 EXACTLY.  Proof program (ladder termination):
E-avoiding ladder sums Lambda(V,W) satisfy the same mesh relations as
G = K_FF^{-1}; when they are FINITE, uniqueness of the inverse forces
G = Lambda >= 0 with diagonal >= 1 (trivial ladder).  So (D) reduces
to: gates-passing E cuts every tau-cycling ladder (else a pumping
argument should contradict finiteness of G through unimodularity +
positivity) — the same "trace budget cuts the tube" mechanism as the
tube-exclusion theorem, now in ladder form.  Iyama's ladder calculus
([I1-I3], absorbed 2026-07-12) supplies the recursion; this is the
designated proof route.

## Honest hole (flagged)

The (**) chain needs K to have an out-of-E summand (or an Ext-margin
argument when Ext^1(K,K) > 0 cross-terms exist).  K in add E entirely
is NOT yet excluded in general (the sliver argument excluded it only
under Schur-degeneracy); in all 30+ verified feasible instances it
never occurs.  Sub-target: prove K in add E at a minimal missing Q
contradicts the gates (candidate: then Q has an add-E-resolution of
length 1 and u(Q) = m(T_0) - m(K) makes delta_Q(Q) = ... the
no-splitting bound forces delta_Q(Q) >= 1, then run (D)'s argument
at Q itself instead of K — W = Q is also outside E!).

ACTUALLY: (D) at W = Q directly gives delta_Q(Q) >= 1... which is
NOT yet a contradiction by itself.  Note for next round: check
whether the (**) chain can run with W = Q + the AR-mesh of Q instead
of K, removing the K in add E hole entirely.

## Proposed ledger changes

- Record (D), its directed proof, periodic verification (5 algebras,
  min exactly 1), the ladder-termination program, and the flagged
  K-in-add-E hole with the W = Q repair candidate.
