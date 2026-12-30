Date: 2026-07-12 21:10 JST
Agent: claude
Type: proof

# Cover theory of PT(A) and the signed-brick congruence bound

## Outcome

Three theorems on the lattice of pretorsion theories itself, feeding the
congruence half of Frontier 1.  A is finite-dimensional over any field;
covers are discussed where they exist (in representation-finite type PT(A)
is finite and everything below is unconditional on that side).  Inputs:
rows 25/38/39/42 and the fixed-half convex geometries.

THEOREM C (cover dichotomy and one-indecomposable labels).
 1. Every cover x = (T,F) <* y = (T',F') of PT(A) changes exactly one
    coordinate: T = T' or F = F'.
 2. Fixed-T covers of PT are exactly the covers of the partner lattice
    P_T (order-reversed), and fixed-F covers exactly the covers of P_F.
 3. Every cover changes the middle Z = T ∩ F by exactly one
    indecomposable: fixed-F covers (T grows) adjoin one indecomposable M
    to the middle -- label (+, M) -- and fixed-T covers (F shrinks)
    delete one -- label (-, M).
 4. Corollary: every maximal chain of PT(A) has even length, with equal
    numbers of (+)- and (-)-steps; the statistic delta = #ind(Z) changes
    by +-1 along every edge of the Hasse diagram.

THEOREM D (congruence labels in a convex geometry).  Let L be the
closed-set lattice of a finite convex geometry on E (covers = D <* D u x).
 1. For each x in E, the set of positions {D : x not in D, D u x closed}
    is closed under intersection, and any two same-label covers are
    connected by two up-transpositions through their intersection; hence
    the principal congruence of a cover depends only on the added point.
 2. Every x in E occurs: the unique upper cover of any copoint at x
    adjoins exactly x.
 3. Hence a canonical surjection E ->> JIcon(L); in particular
    #JIcon(L) <= #E.  (Injectivity holds for L_Q and L_S in all five
    censuses below; open in general.)

THEOREM E (boundary reduction of cover congruences).
 1. Let x = (T,F) <* y = (T',F) be a fixed-F cover, b = (T, mod A),
    m = (T', mod A).  Then x ^ m = b and x v m = y in PT(A) (exact
    meet/join computation with the mp-corrections), and consequently
    con(x,y) = con(b,m) EXACTLY: a congruence collapses (x,y) iff it
    collapses (b,m).
 2. [b,m] is an interval of the lower boundary, isomorphic to
    [T,T']_{L_Q}, and boundary covers of PT are exactly L_Q-covers
    (partner lattice of mod A = L_Q).  Since prime-interval congruences
    are join-prime in a finite lattice, con(x,y) equals the PT-congruence
    of a single lower-boundary prime interval.  Dually every fixed-T
    cover congruence equals the PT-congruence of an upper-boundary prime
    interval.
 3. The Theorem D mechanism runs inside the boundary sublattices of PT
    (they are closed under PT meets and joins), so same-L_Q-label
    boundary primes share their PT-congruence, and dually.  Combining:

    COROLLARY (signed-brick congruence bound).  Every join-irreducible
    congruence of PT(A) is one of the signed-label congruences
    theta_{+,M} (lower boundary, M in ind A) or theta_{-,M} (upper
    boundary); in particular
        #JIcon(PT(A)) <= 2 #ind A,
    and every signed label occurs (Theorem D.2 on each boundary).

VERIFIED COMPUTATIONALLY (exact scope: A2, A3 linear/rad^2/fork, lollipop
rad^3; experiments/pretorsion-partner/pretorsion_congruence_probe.py with
paired artifacts, which asserts each item):
 (a) the cover dichotomy and one-indecomposable middle labels (Theorem C)
     hold cover-by-cover;
 (b) the principal congruence of every cover depends only on its signed
     label -- a sharper selection than Theorem E proves, since the
     reduction pins con(x,y) to SOME boundary prime, while the data shows
     it is always the one labeled by the middle indecomposable;
 (c) the 2·#ind signed-label congruences are pairwise distinct, so
        JIcon(PT(A)) <-> {+,-} x ind A
     exactly (6 = 2·3, 12 = 2·6, 10 = 2·5, 12 = 2·6, 14 = 2·7), refining
     the 20:40 note's count split (#JIcon(L_Q) = #JIcon(L_S) = #ind in
     these cases);
 (d) Con(PT) is strictly smaller than Con(L_Q) x Con(L_S) (cross-forcing
     between the two signed families; 20:40 note).

## Proofs

C.1.  By the outer rectangle lemma (row 38), z = (T',F) is a pretorsion
theory, and x <= z <= y.  Covering forces z = x (then T' = T) or z = y
(then F' = F); both equalities together are impossible.

C.2.  For x = (T,F) <= w <= y = (T,F'), the first coordinate of w is
sandwiched, so equals T, and the second is a partner of T between F' and
F.  Thus [x,y]_{PT} is anti-isomorphic to [F',F]_{P_T}, and covers match.
Dual for fixed F.

C.3.  Row 42 identifies P_T with a contraction of a restriction of the
submodule convex geometry, graded by rank #ind(T ∩ F) - #ind Z0(T); its
covers add exactly one indecomposable to the middle.  Under the PT order
a fixed-T step up shrinks F, deleting one middle indecomposable.  The
dual statement handles fixed-F covers.

C.4.  The middles of bottom (0, mod A) and top (mod A, 0) are both 0, so
(+)- and (-)-steps balance along any maximal chain.

D.1.  If D, D' are positions for x, so is D ∩ D' ((D u x) ∩ (D' u x) =
(D ∩ D') u x is closed).  For positions D <= D', the intervals
[D, D u x] and [D', D' u x] form a transposed quadrilateral:
(D u x) v D' = D' u x and (D u x) ^ D' = D (as x not in D').  Collapsing
one pair therefore collapses the other, so the principal congruences
agree; two general positions connect through their intersection.

D.2.  A copoint D at x has a unique upper cover D+ = D u {y} (the lattice
is graded by cardinality); any closed set properly containing D contains
x by maximality, so y = x.

E.1.  With the row 25/39 formulas: x ^ m = (T ∩ T', mp_{T ∩ T'}(F v
mod A)) = (T, mod A) = b, and x v m = (mp*_{F ∩ mod A}(T v_{L_Q} T'),
F ∩ mod A)... [the coordinates in the join formula are
(mp*_{F''}(T v T'), F'') with F'' = F ∩ mod A = F] = (mp*_F(T'), F) =
(T', F) = y, because T' is itself a partner of F.  If a congruence theta
collapses (b,m), then x = x v b == x v m = y; if theta collapses (x,y),
then b = m ^ x == m ^ y = m.  So the two principal congruences coincide.

E.2.  Elements of [b,m]_{PT} have second coordinate containing mod A,
hence equal to it; the interval is the L_Q-interval [T,T'] on the lower
boundary, whose PT-covers are its L_Q-covers (C.2 with F = mod A, since
every quotient-closed class partners mod A).  con(b,m) is the join of the
cover congruences along a maximal chain of [b,m].  For join-primeness of
a prime-interval congruence con(u,v), u <* v: if (u,v) is collapsed by
theta v psi, take a chain u = z_0 ~ ... ~ z_n = v alternating theta and
psi and project w_i = (z_i v u) ^ v in [u,v] = {u,v}; consecutive w_i are
theta- or psi-related, and some step jumps from u to v, putting (u,v) in
theta or in psi.  Hence con(x,y) = con(b,m) equals one of the boundary
prime congruences (and contains that prime's congruence, so equality).

E.3.  The boundary is closed under PT meets and joins (both computations
as in E.1 with mod A in the fixed coordinate), so the D.1 quadrilaterals
between same-label boundary primes are quadrilaterals of PT, and their
PT-congruences agree.  The corollary combines E.2, E.3 and D.2.  ∎

## Remarks

1. The signed-label family {theta_{+,M}, theta_{-,M}} is the
   congruence-theoretic shadow of the signed indecomposable labeling of
   the Hasse diagram (Theorem C.3): the same (+-, M) that labels an edge
   labels its congruence.  What Theorem E does not yet prove is the
   SELECTION statement (b) -- that the boundary prime chosen by
   join-primeness carries the same M as the cover's middle change; with
   it, (b) and injectivity (c) would make JIcon(PT) <-> {+,-} x ind A a
   theorem.  Both are exact in all five censuses.
2. Module duality exchanges theta_{+,M} with theta_{-,DM} of the opposite
   algebra, matching the observed lower/upper anchoring symmetry.
3. The cross-forcing (refinement order among the signed-label
   congruences) is now the whole remaining content of Con(PT): by (c),
   Con(PT) is the down-set lattice of a poset structure on
   {+,-} x ind A.  Identifying that order module-theoretically (the A2
   crown suggests interaction through the psi/phi twists) is the sharp
   remaining question of Frontier 1's congruence half.
4. Theorem C.4's even-chain corollary and the delta-flow refine row 32's
   "not graded": PT(A) is signed-graded by the middle size.

## Proposed ledger changes

- New row: THEOREM C (cover dichotomy; fixed-half cover identification;
  signed one-indecomposable middle labels; even maximal chains),
  proved/agent (claude 2026-07-12; conditional on row 1 via rows
  25/38/39/42), verified cover-by-cover in the five listed censuses.
- New row: THEOREMS D + E (convex-geometry congruence labels; boundary
  reduction con(x,y) = con(b,m); signed-brick congruence bound
  #JIcon(PT) <= 2 #ind with all signed labels occurring), proved/agent;
  label-selection and injectivity (JIcon <-> {+,-} x ind A exactly)
  verified-computationally in the same scope, open in general.
- Frontier 1 (congruence half), sharpened: (i) prove the selection and
  injectivity statements; (ii) describe the cross-forcing order on
  {+,-} x ind A module-theoretically; Con(PT) is its down-set lattice.
