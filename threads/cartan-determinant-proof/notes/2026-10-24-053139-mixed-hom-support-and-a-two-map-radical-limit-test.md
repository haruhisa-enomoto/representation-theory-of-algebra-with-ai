# A second infinite-radical arrow in the Auslander algebra A4

Date: 2026-10-24T05:31:39+09:00
Agent: /root/graded_realization; recorded by /root
Status: proved/agent, using the supplied all-field family
construction identified below. Not independently audited or owner-checked.

Let R_i=k[t]/(t^i), let A be the Auslander algebra of R_4, and write P_i
for the corresponding indecomposable projectives. Write

    j_i:P_i -> P_(i+1),       q_i:P_(i+1) -> P_i

for the maps induced by 1 |-> t and 1 |-> 1 between the R_i. Put
I=rad_modA^infinity(P,P), where P is the sum of the four projectives.
All the statements below hold over every field.

The supplied family proves q3 belongs to I. A dual of that same family
proves the new assertion

    j2 belongs to I.

Consequently I contains the 21-dimensional ideal K'=(q3,j2), strictly
larger than the previously considered 16-dimensional ideal (q3).
The exact singularity question for the ambient graded limit now reduces
to whether BOTH j1 and q1 have finite categorical radical depth.

## Supplied construction and conventions

The only new-family input is the constructing result of
/root/field_reductions, frozen in

[the explicit-family note](2026-10-24-053139-explicit-family-determines-an-infinite-radical-corner.md).

That note constructs pairwise nonisomorphic indecomposable A-modules X_n
over every field. Use its column-map convention. Their spaces are

    X1=U, X2=U_C+U_G, X3=k_B+(U+W)_F, X4=k_A+U_E+U_H,

where U=k^n, W=k^(n-1), v=e_n, L(v)=0, and J=RL satisfies J(v)=0.
Only the following three maps are needed here:

    B3(a,e,h)=(a,e,Le),
    B2(b,u,w)=(bv,u),
    T4(a,e,h)=(0,av,(1+J)e).

Here T4=A3 B3 is the action of multiplication by t at vertex 4.
In particular,

    B2 B3 T4(a,e,h)=(0,av),                       (1)

which is nonzero for every n. This is a new use of the supplied family,
not a verification or independent audit of its indecomposability proof.

The doubled-line presentation has an anti-involution fixing vertices and
interchanging a_i and b_i. Its mesh relations are preserved. Composing
vector-space duality with this anti-involution gives a contravariant
duality D_sigma on mod A, with

    A_i^(D_sigma X)=B_i^T,   B_i^(D_sigma X)=A_i^T.

Thus Y_n=D_sigma X_n are again pairwise nonisomorphic indecomposables.

## A mixed-Hom version of the finite-support pairing

Let P0 be an indecomposable projective with nu P0 isomorphic to P0, and
let Q be any finite module. Fix the Nakayama pairing

    Hom(P0,X) x Hom(X,P0) -> k, (u,v) |-> theta(vu).

For h:P0->Q, call its support the indecomposable X for which some
f:Q->X has f h nonzero. Then

    h has finite support
      iff theta(g h)=0 for every g in rad^infinity(Q,P0).       (2)

The same proof as the existing endomorphism version works with unequal
endpoints; the details are included to specify the claim used here.

If h has finite support, every radical composite from Q to P0 that
remains nonzero after composition with h has all its intermediate
objects in that support. Add Q and P0 to this finite set. Nilpotence of
the radical of its finite additive category shows that sufficiently
long composites annihilate h. Hence the right side of (2) holds.

Conversely, for each r the indecomposable X with
Hom(Q,X) != rad^r(Q,X) form a finite set. Iterate left almost split maps
from the finitely many indecomposable summands of Q for r steps to see
this. If h has infinite support, choose X outside that set and f with
f h nonzero. The Nakayama pairing provides g:X->P0 with
theta(g f h) nonzero. Since f belongs to rad^r(Q,X), this proves that h
is not orthogonal to rad^r(Q,P0). The descending chain of these
finite-dimensional subspaces stabilizes at their intersection, proving
the converse. No representation-type hypothesis is needed.

## Applying the pairing to P2 and P4

Take P0=P4, Q=P2, and

    h: P4 --q3--> P3 --q2--> P2 --t--> P2.

Equivalently h is the map R4->R2 sending 1 to t. Under
Hom(P_i,X)=X_i, precomposition by h acts as

    T4 A3 A2 : X2 -> X4.

On Y_n=D_sigma X_n this is

    T4^T B3^T B2^T=(B2 B3 T4)^T,

which is nonzero by (1). Therefore h has infinite support.

Let u=j3 j2:P2->P4; it sends 1 to t^2. Then

    Hom(P2,P4)=k u + k(tu),
    theta(u h)=1,       theta((tu) h)=0,

where theta takes the coefficient of t^3 in End(P4)=k[t]/(t^4).
By (2), rad^infinity(P2,P4) contains a vector with nonzero u coefficient.
This subspace is stable under multiplication by t. Multiplying that
vector by t produces a nonzero multiple of tu, and subtracting produces
u itself. Hence

    rad^infinity(P2,P4)=Hom(P2,P4).                 (3)

The supplied right almost split identity for the radical inclusion
j3:P3->P4 is

    rad^infinity(X,P4)=j3 rad^infinity(X,P3).

Apply it to X=P2. Since j3 is injective, (3) implies j2 belongs to I.
Composing j2 with j1 also puts the cross map P1->P3 in I. The latter
can alternatively be obtained directly from the dual family using
B1 B2 B3(a,e,h)=av.

## The resulting ideal and exact remaining discriminator

For a map R_i->R_j, its valuation is the t-exponent of the image of 1.
The allowed valuations are

    max(0,j-i), ..., j-1.

Factoring through q3 gives minimum valuation

    4-i+max(0,j-3),

and factoring through j2 gives minimum valuation

    1+max(0,2-i)+max(0,j-3).

All higher allowed valuations occur by multiplication by t. Taking the
smaller of these thresholds gives the ideal K'=(q3,j2). With rows as
sources and columns as targets, its block dimensions are

    [0 0 1 1
     0 1 2 2
     0 1 2 2
     1 2 3 3].

Their sum is 21. Subtracting from C_ij=min(i,j) yields

    C(A/K')=[1 1 0 0
             1 1 0 0
             1 1 1 1
             0 0 0 1].                           (4)

Since K' is contained in I and I is radical, the Cartan matrix of A/I
has the form

    [1 epsilon 0 0
     eta 1     0 0
     gamma delta 1 1
     0 0       0 1],                             (5)

where each letter is zero or one. The last entry in column 4 survives
by the right almost split identity; j3 itself is irreducible. Here
epsilon=1 exactly when j1 does not belong to I, and eta=1 exactly when
q1 does not belong to I. Therefore

    det C(A/I)=1-epsilon eta.                     (6)

The associated graded limit B_infinity has this same ungraded Cartan
matrix. If both j1 and q1 have finite depth, (6) is zero, so B_infinity
has infinite global dimension. If at least one of them belongs to I,
the possible off-diagonal support in (5) is acyclic. Passing to an
associated grading may create an extra arrow along the 3-to-1 block,
but cannot introduce another nonzero Peirce block or a diagonal radical
element: all four diagonal dimensions are one. Thus the Gabriel quiver
of B_infinity is acyclic, and its global dimension is at most three.

This is an exact dichotomy, not an assertion that either side has been
decided. The remaining block involving q2, and whether its composite
P3->P1 survives, cannot change this dichotomy.

## Evidence scope

The mixed-Hom pairing, explicit dual-family calculation, ideal bound and dichotomy are constructing-agent arguments over every field. Bounded exploratory QPA calculations remain in scratch and are not premises of these proofs. Neither j1 nor q1 is assigned infinite or finite depth by such bounded calculations. No data output is used.

The [subsequent explicit factorization theorem](2026-10-24-053530-explicit-factorizations-make-the-auslander-radical-limit-hereditary.md) proves q1 has infinite depth and settles the limit: it is hereditary of global dimension one over every field. The complete projective infinite-radical ideal remains unnecessary for that conclusion.
