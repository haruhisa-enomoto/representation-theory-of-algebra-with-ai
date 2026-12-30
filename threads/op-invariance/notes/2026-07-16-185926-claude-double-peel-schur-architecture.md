Date: 2026-07-16T18:59:26+09:00
Agent: claude
Type: theory+experiment
Campaign: universal-op-algebraically-closed
Strand: mesh-reciprocity

# Double-peel closure verified; the Schur sign-pattern architecture

Continuation of the toggle theorem (185235) in the same deep-work
round.  Three steps, each machine-verified before recording.

## 1. The omega-peel: a mirrored recursion (proved)

For a unit-COLUMN vertex omega (simple projective), the same block
algebra as Theorems 1-2 gives the exact mirror of the z-peeling
recursion (z = unit-ROW final sink):

    S(E u omega) <=> S_{Gamma''}(E)                    [free]
    S(E)         <=> S_{Gamma''}(E) ^ D1(F') ^ D2(E,F')
    Q(E u omega) <=> Q_{Gamma''}(E) ^ D1(F')
    Q(E)         <=> Q_{Gamma''}(E) ^ D1(F')

with D1 = [-K[omega,F']K_{F'F'}^{-1} >= 0] (omega's row pushed through
the complement) and D2 = [-K[omega,e] + K[omega,F']K^{-1}K_{F',e} >= 0].
Q and S swap roles exactly; the toggle theorem is the recursion's
degenerate half.

## 2. (T-b) reduces one level down — verified 6/6

Substituting the omega-peel decompositions into (T-b) (with C1 =
C1''(F') ^ (rho >= 0), C2 = C2'' from Theorem 2's derivation) yields
the Gamma''-identity (both z and omega removed):

    #[Q''^ D1 ^ not(C1''^ rho>=0 ^ C2'')](k)
      = #[S''^ not C1''](k-1) + #[S''^ D1 ^ D2 ^ not(C1''^ rho>=0)](k)

MACHINE-VERIFIED on every sink of A2, A3-linear, A3-inward, D4
(gradewise, exact match).  So the peeling induction genuinely closes
one level: (STAR) at (Gamma, z) follows from a same-flavored identity
at Gamma'' with boundary data {z-column; omega-row; scalar K[omega,z]}.

## 3. The unification: everything is Schur sign-data of K_0

Observation making the family finitely closed: EVERY condition in the
zoo is an entry-sign of the Schur complement of the ORIGINAL mesh
matrix K_0 with respect to the free block F:

    rho          = -(K_0/K_FF)[omega, z]
    C1-vector    = the (F,z)-block  -K_FF^{-1}K_{F,z}
    D2-entries   = -(K_0/K_FF)[omega, e]
    C2-entries   = -(K_0/K_FF)[e, z],   package gates likewise
    (and K_FF^{-1} >= 0 itself is the (F,F)-Green's block).

So the whole program is: for the unimodular mesh matrix K_0, count
subsets F by the sign-pattern of the Schur complement K_0/K_FF; the
reciprocity conjecture and every peeling identity are statements that
certain sign-pattern counts coincide gradewise, and BOTH peels
(unit-row and unit-column vertices) reduce them within this single
finite framework.  Remaining for gate B directed case: formulate the
general Schur sign-pattern identity G with arbitrary peeled boundary
(R, P)-blocks, prove the two peel-closure lemmas at that generality
(the block algebra visibly generalizes — the unit row/column
structure is all that was used), and check the base case.  Directed
quivers always admit a unit-row or unit-column vertex (sink/source of
the mesh DAG), so the induction always progresses.

## Proposed ledger changes

- Record the mirror recursion, the verified Gamma''-reduction, and
  the Schur sign-pattern architecture as the reciprocity endgame.
