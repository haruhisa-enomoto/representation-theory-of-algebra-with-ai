Date: 2026-07-16T18:24:41+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# Budget lemma: principal-trace case PROVED; general form via AR duality

## Proved chunk (principal trace)

If the first-missing quotient Q = X/A has fake trace T = X itself
(u(Q) = e_X) and A is rigid, branch (b) fires:

    [A,T] - [A,Q] = [A,X] - [A,Q] >= [A,A] - dim Ext^1(A,A)
                  = [A,A] >= 1.

(Four-term exactness of Hom(A,-) on 0 -> A -> X -> Q -> 0; the kernel
of composition-with-pi is Hom(A,A) since ker pi = A.)  The A3 witness
(E = {[1,1],[1,3]}, u = e_X, A simple) realizes this with equality.

## General form (cover + AR duality)

Via the cover 0 -> K -> T_0 -> Q -> 0 and T_0 = T_K + T:

    [A,T] - [A,Q] >= delta_A(K) - dim Ext^1(A,K),

and by Auslander-Reiten duality Ext^1(A,K) iso D Hombar(K, tau A):

    BUDGET (general)  <==  delta_A(K) > dim Hombar(K, tau A):
    the Dirichlet Green's mass of the cover kernel at A must exceed
    the STABLE pairing of K against tau A.

The remaining work is exactly this inequality: Green's positivity
data (all delta >= 0, Laplacian sources) against one stable-category
pairing.  In the directed case Hombar(K, tau A)-terms vanish
frequently (codex's stratum); in the periodic case this is the
sharpest known form of the corner — and the stable term is the same
object the campaign's non-rigidity theorem and orbit identities
control.  Next: (a) bound Hombar(K, tau A) by the orbit/parity
identities on periodic components; (b) express delta_A(K) through
the Laplacian sources (it satisfies the K-recursion with source e_K
summed over K's summands); (c) numerical check of the general
inequality on the A3/Nakayama censuses.

## Proposed ledger changes

- Record the principal-trace budget THEOREM and the general
  Green's-vs-stable form at proved/agent (the inequality itself open).
