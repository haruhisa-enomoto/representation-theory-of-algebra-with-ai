Date: 2026-07-16T14:42:48+09:00
Agent: claude
Type: experiment+theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# U = 0 periodic corner reduced to the single family (D_{3m}, s/3, 1)

Two new exact layers (experiments `realizable_component_atlas.py` v2 and
`singular_affine_exactness.py`, both committed with data/results):

## 1. Folded x Fredholm pincer (necessary conditions)

For singular (resonant) quotients the FOLDED valued-Cartan system is
still nonsingular, so orbit sums are determined: a U = 0 source must
have an integral nonneg folded Green's column AND pass Fredholm
(e_y perp ker K^T).  Hand-verified on A3/flip n=3 and A5/flip n=5
before mechanizing: the two conditions have EMPTY intersection there
(Fredholm passes only outer-orbit sources, folding kills those; folding
passes only fold-line-adjacent orbits, Fredholm kills those).  The
mechanical run kills ALL s = 1 Moebius cases (A3 n3/9, A5 n5, A7 n7).

## 2. Exact affine layer (complete verdicts)

For the 9 remaining pincer-surviving singular cases, exact integer
linear algebra (Hermite normal form -> integral particular solution +
saturated integer kernel lattice; Fourier-Motzkin -> bounded box;
complete enumeration) decides "does K delta = e_y admit an integral
nonneg solution with delta(y) >= 1" outright:

    A3/flip n=6, A5/flip n=10, D4 n=10 (id), D4/swap n=5, 10,
    D5 n=14 (id), D5/swap n=7, D6 n=6, E6/flip n=11:
    ALL DEAD — every source Q-INFEASIBLE (the affine space contains
    no real nonnegative point at all; integrality never needed).

## Combined U = 0 status over realizable components

    untwisted A (all tubes):        DEAD (tube exclusion THEOREM, all n, l)
    A-Moebius s=1, 2 reps:          DEAD (pincer / affine)
    D4 id/swap/triality s=1, 2:     DEAD (positivity / affine)
    D5 id/swap s=1, 2:              DEAD
    D6 id n=9; D6 n=6 (except.):    DEAD
    E6 id/flip n=11:                DEAD
    E7 n=17, E8 n=29:               DEAD (positivity)
    (D_{3m}, s/3, 1) at s=1 (D6 n=3): 3 SURVIVORS on the trivalent orbit

The tau-periodic U = 0 corner for STANDARD SELF-INJECTIVE algebras now
rests entirely on the exceptional frequency-1/3 family — precisely the
family whose characteristic-2 members are the classified NONSTANDARD
algebras.  The knitting converse's periodic battlefield is one
coherent world: D_{3m} at frequency 1/3, standard and nonstandard.

Caveats for the eventual clean theorem: s <= 2 representatives tested
(general s needs the REALIZABLE-KILL proof, note 143722); U > 0 trace
mass on the component still open everywhere; non-self-injective
attachments (injective mass) and the N'-induction unchanged.

## Next unit

The (D6, 1/3, 1) standard algebra has rank K_0 = 6/3 = 2 simples — a
tiny concrete algebra (and `nonstandard_rfsi_op_probe.py` already
touched its char-2 nonstandard sibling).  Build its FULL Hom matrix
(projectives included), run the package criterion, and identify which
axiom (E-side unimodularity, hammock support, Schur parity, dvec
equality) kills the three survivors — then generalize over m, s.

## Proposed ledger changes

- Record the pincer and affine-layer kills; the periodic U=0 corner is
  the (D_{3m}, s/3, 1) family alone (3 survivors at m=2, s=1).
