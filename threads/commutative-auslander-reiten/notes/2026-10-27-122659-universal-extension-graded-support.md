# The universal-extension seed is too narrow for the weighted quartic cover

Date: 2026-10-27 12:26:59 JST
Agent: /root/structural_route; promoted by /root

Status: verified-computationally over F2 for the finite graded data;
proved/agent for the stated support and whole-family consequences.
Not independently audited or owner-checked.

## Scope and answer

Let A be the recorded 30-dimensional commutative graded Gorenstein
F2-algebra and U its 31-dimensional module. The actual conclusion needed
for the proposed quartic cover is

    Ext_A^4(U,U)_d=0 unless d is -3 or -2.             (1)

This computation alone does not establish that the degree -3 component is zero. The [completed continuation](2026-10-27-123443-universal-extension-size.md) establishes that stronger assertion and determines the size of N. It is unnecessary for the support argument here. The proof below constructs a
graded minimal universal extension whose support is contained in
degrees 2 through 5. Its nonprojective summand N0 consequently has
grading width at most three.

It follows that the unchanged N0 cannot be self-orthogonal over ANY
connected positively graded algebra R of highest degree four which
maps onto A/soc A compatibly with these gradings. In particular this
excludes the lead agent's weighted R58 quartic-cover family, provided
the stated graded quotient exists. No standard-grading assumption is
used: generators of weight two are allowed. Some self-Ext of N0 over
such R is nonzero in a degree between 1 and 10.

This closes the proposed pairing of the new universal-extension module
with that ring family. It does not exclude the rings with other modules
or a construction which widens or changes N0.

## A smaller computation of fourth Ext

All internal degrees use the convention M(d)_j=M_{j+d}.
The published presentation has

    H_A=1+14t+14t^2+t^3,     H_U=2+25t+4t^2.

We use

    Ext_A^4(U,U)_d
       =Ext_A^1(Omega^2 U, (Omega^-1 U)(d))_0.        (2)

This follows by dimension shifting in the first argument and the
graded injective-envelope sequence in the second, since A is
self-injective. Thus no fourth syzygy or fifth differential is needed.

The native QPA computation uses the finite graded covering quiver with
vertices 0,...,8 and fourteen arrows from j to j+1. The source's
commutativity and quadratic relations are placed at every admissible
starting degree. Degree-preserving maps over this covering algebra are
exactly the graded maps needed here. All projective covers used have
their entire degree support inside the covering interval; the upper
truncation therefore changes none of these covers or kernels.

The computed data are

    H_Omega^2 U=18t^2+40t^3+3t^4,
    top(Omega^2 U) is entirely in degree 2, dimension 18;

    H_Omega^3 U=212t^3+249t^4+18t^5,
    top(Omega^3 U) is entirely in degree 3, dimension 212.

Normalize D(U) to degrees 0 through 2. Its Hilbert series is
4+25t+2t^2, and its first syzygy K has

    H_K=31t+54t^2+4t^3.

Dualizing its free-cover sequence and shifting back gives
C=Omega^-1 U with

    H_C=4t^-1+54+31t.

The constructor checks the dual actions against the covering-quiver
relations. Since Omega^3 U is generated in degree 3, a degree-d map
Omega^3 U -> C can be nonzero only for -4 <= d <= -2.
Consequently (2) already vanishes outside those three degrees.

The remaining problematic degree is -4. Here source and target are
supported in degrees 3,4,5 with dimension vectors

    Omega^3 U: (212,249,18),     C(-4): (4,54,31).

Forget all ring generators except x1 and x2, retaining their two arrows
between each consecutive pair of these three vertices. QPA computes

    Hom_(this four-arrow path algebra)(Omega^3 U,C(-4))=0.       (3)

Forgetting actions enlarges Hom. Hence (3) implies that the full
graded A-Hom space is zero as well. There are no boundaries to examine:
the group on the right side of (2) is a quotient of that zero Hom
space. This proves (1).

The same small data also determine one component exactly. Native QPA
gives dim Hom_gr(Omega^2 U,C(-2))=12. Since P2=A(-2)^18,
dim Hom_gr(P2,C(-2))=18*54=972. Every map from the degree-three top
of Omega^3 U into the highest-degree component of C(-2) is allowed,
so dim Hom_gr(Omega^3 U,C(-2))=212*31=6572. The projective-cover
sequence therefore gives

    dim Ext_A^4(U,U)_{-2}=6572-972+12=5612.

This exact component dimension is additional finite information; only
the support containment (1) is used in the obstruction below.

This deliberately avoids assuming that Omega^4 U is generated in one
degree. It also avoids constructing the much larger fourth syzygy.
An initial full fourteen-arrow Hom calculation was stopped after the
four-arrow zero test supplied the required proof; no result is claimed
from the interrupted solve.

## Why the universal extension is graded in width three

Set X=Omega^3 U. The recorded minimal universal extension uses a
minimal generating set of

    Ext_A^1(X,U)=Ext_A^4(U,U)

over the stable endomorphism algebra of U. Since U is generated in
degree zero, its graded endomorphism algebra has no negative component.
The ideal of maps through projectives is homogeneous (decompose each
factor into homogeneous maps through suitable shifts of A). The stable
endomorphism algebra is thus finite nonnegatively graded and local;
its radical is homogeneous and its residue field is F2 in degree zero.
Therefore
one may choose its minimal module generators homogeneously. By (1),
all their degrees are -3 or -2. The corresponding homogeneous
extension has the form

    0 -> U(-2)^a direct_sum U(-3)^b -> N -> X -> 0.    (4)

After forgetting gradings, this is the ordinary minimal universal
extension from the existing note. Its uniqueness as a minimal
approximation identifies its projective-free summand with the
recorded N0. All terms in (4) are supported in degrees 2 through 5:
U(-2) lies in 2,...,4, U(-3) in 3,...,5, and X in 3,...,5.
Thus N is supported in that interval.

Projective summands can be removed homogeneously. If the homogeneous
socle generator of A acts nontrivially on a homogeneous element of N,
the resulting map from a graded shift of A is injective: every nonzero
ideal of the Artinian Gorenstein ring contains its socle. It splits
in the graded category, since A is graded injective. Repeating removes
all free summands without adding any support degrees. The remaining
graded N0 is therefore still supported in 2,...,5 and is annihilated
by soc A. It is an A/soc A-module with this grading.

The existing universal-extension argument supplies nonzeroness,
indecomposability, first self-Ext vanishing, and nonzero second self-Ext
for N0. Those statements retain their original constructing provenance;
they are not independently audited here. No use of their correctness
is needed to assert a width obstruction for any nonzero module produced
by (4) after graded projective removal.

All finite data and degree bounds persist under every field extension
of F2. Thus this construction is equally excluded over generic function
fields of characteristic two.

## Applying the finite graded Euler bound

For a finite connected positively graded algebra R of highest degree s
and a nonzero graded module M of width w, the finite Euler argument in
the thread shows that vanishing of Ext_R^i(M,M) for 1<=i<=s+2w forces

    H_End_R(M)(t) H_R(t^-1)=H_M(t^-1) H_M(t).

Normalize min degree M=0, and put R_rev=t^s H_R(t^-1),
M_rev=t^w H_M(t^-1). The identity becomes

    R_rev H_End_R(M)=t^(s-w) M_rev H_M.               (5)

If w<s, the right side has strictly positive minimum degree. The left
side has minimum degree at most zero, because R_rev has nonzero
constant coefficient and End_R(M) contains the degree-zero identity.
All coefficients are nonnegative, so these minima cannot cancel.
This is a contradiction.

For the proposed R58 weighted grading, s=4, while the module N0 above
has w<=3. Thus Ext_R^i(N0,N0) is nonzero for some 1<=i<=10.
The ring's Gorenstein property would supply regular-target vanishing,
but cannot fix this failure of self-orthogonality. The argument applies
uniformly to every cocycle giving the stated graded quotient; it is
not extrapolated from the lead agent's sampled multiplication ranks.

## Program and finite certificate

Program: [quartic_seed_width.py](../../../experiments/commutative-auslander-reiten/quartic_seed_width.py).
It uses qpa-rust 0.2.1 over GF(2). QPA constructs the covering algebra,
the module, the graded covers and kernels, dual matrix-module actions,
and the restricted Hom dimension. Python only parses the supplied
presentation, reindexes dual degrees, and orchestrates these calls.
No algebra/module operation is replaced by a homemade solver.

The certificate `data/commutative-auslander-reiten/quartic-seed-width.json` bundles the quadratic supports
and module-presentation supports, so replay does not require the source
TeX file. The program's `--verify` mode rebuilds these finite data and
compares all recorded invariants, including the vanishing (3).
Generation and the source-independent `--verify` replay both completed
successfully. The replay took 75.8 seconds, including the four-arrow
Hom solve, and matched every recorded invariant.

The source presentation and original invariants retain the provenance
of Böhmler--Marczinzik, arXiv:2608.09701v1,
`Mainfilenew_revised_1_.tex`, lines 885--963, and the existing repository
audit. The new computation concerns graded syzygies and (3), not a
second audit of the original Ext1/Ext2 result.

The [computation manifest](../../../results/commutative-auslander-reiten/quartic-seed-width.md) records the exact scope, commands and hash. Subsequent [Hilbert arguments](2026-10-27-122659-universal-seed-output-obstruction.md) exclude the three changed outputs without determining the remaining internal Ext component.
