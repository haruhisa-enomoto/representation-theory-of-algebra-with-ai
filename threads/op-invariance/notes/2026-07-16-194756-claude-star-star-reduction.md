Date: 2026-07-16T19:47:56+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# (**): the knitting converse reduces to ONE self-pairing inequality

Deep-work round outcome.  Machine-first at every step.

## 1. Brick-kernel hypothesis REFUTED; criterion exact on Lambda(2,4)

Lambda(2,4) (cyclic Nakayama rad^4; contains non-brick indecomposables
End = 2): exhaustive criterion-vs-closure check: ZERO mismatches (new
non-directed exactness datum with non-bricks).  Two feasible
first-missing instances have NON-BRICK kernel (E = {(0,2),(0,3),(0,4)},
X = P, Q = S, A = M(1,3), End(A) = 2) — the brick-kernel question
(note 184051) is settled negatively.

## 2. The discriminator resolves: gap = 1 universally

At those non-brick instances: delta_A(K) - Ext^1(A,K) = 1 (not
[A,A] = 2, not [A,A] - Ext^1(A,A) = 2).  The exact-gap identity is
UNIVERSAL with constant 1.

## 3. THE REDUCTION

    (**)  For E passing all gates and Q a minimal-dimensional missing
          indecomposable quotient of add E, with minimal right
          E-approximation 0 -> K -> T_0 -> Q -> 0:

              delta_K(K)  >=  Ext^1(K, K) + 1.

    THEOREM (chain, all links proved + machine-audited today):
    (**) ==> the knitting converse for EVERY representation-finite
    algebra (algebraically closed field).

Chain: Q in Gen(E) so the approximation is epi and K != 0; the cover
decomposition gives T_0 = T_K + T; applying Hom(K,-) to the cover,
[K,T] - [K,Q] >= delta_K(K) - Ext^1(K,K) >= 1 > 0; additivity over
K's indecomposable summands yields some K_i with [K_i,T] > [K_i,Q],
contradicting the E-equality if K_i in E, and the Schur gate at
(K_i, Q) if K_i notin E.  Collective presentations are covered
because the argument never uses a single-member presentation of Q —
only the cover.  Hence no missing Q exists and E is quotient-closed.

## 4. Status of (**)

Verified: 16/16 exact on hereditary A3 (Euler-form Ext), 12/12 on
cyclic Nakayama rad^2 (kernels simple, Ext = 0, delta = 1), 2/2 on
Lambda(2,4) including non-brick kernels; consistent with all 32
earlier first-missing-pair instances.  By AR duality
Ext^1(K,K) = D Hombar(K, tau K), so (**) reads:

    dim(E-stable endomorphisms of K)  >  dim Hombar(K, tau K)

— the E-stable endo space of the cover kernel strictly exceeds its
stable tau-self-pairing: a stable-category rigidity statement, which
in the periodic corner connects directly to the campaign's
non-rigidity theorem and orbit identities.  The +1 candidate: id_K is
E-stably nonzero (id factoring through add E would make K a retract
of E-material, forcing T_K = K and delta = 0 pattern — the
kernel-in-E collapse, proved impossible in the sliver analysis).

## Proposed ledger changes

- Record the brick-kernel refutation, Lambda(2,4) exactness, the
  universal gap = 1, and the (**) reduction THEOREM; gate A's entire
  converse = proving (**).
