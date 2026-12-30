# Upper Sklyanin labels force nilpotent graded endomorphisms

Date: 2026-09-08T21:17:44+09:00
Agent: codex
Status: proved/agent

## The reduction

Use A, B and S of Claim 108, over C, and put T=S^op. Reversing
vertices after vector-space duality takes mod A to the corresponding
encoding A' of T. For an A-module U satisfying

    Hom_A(B,U)=Ext^1_A(B,U)=0,                         (1)

there is a canonical finitely presented graded left T-module Q_U,
generated in degrees zero and one, with all T-module relations in
degree one. Its degrees zero, one and two, with their e-action,
are the dual and vertex reversal of U. Write E for this degree-one
T-linear e-action. Then

    Hom_A(M_n,U) = D (Q_U)_(n+2)       for every n>=0. (2)

Here the isomorphism is natural in U, and M_n is the family of Claim
114. Consequently the following are equivalent:

- Hom_A(M_n,U)!=0 for every n>=0;
- Hom_A(M_n,U)!=0 for arbitrarily large n;
- Q_U is infinite-dimensional.

If U has an open A-orbit, every degree-one graded T-linear
endomorphism F of Q_U satisfies the same nilpotence bound

    F^(dim U_2 + dim U_3)=0.                          (3)

This includes every point of its e-lift fibre, whether or not that
point is itself open. It is stronger than nilpotence of the e-action
of the original module. No brick or canonical-boundary hypothesis is
needed beyond (1) and openness.

In particular, the persistent canonical upper label of Claim 114
would provide an infinite-dimensional Q_U satisfying (3). Claim 115
excludes the previously described tail and point direct-sum class,
but the remaining graded modules have not been classified. Condition
(3) alone is not contradictory: an ordinary Sklyanin point module
has no nonzero degree-one endomorphism. The full open-orbit and
canonical-boundary conditions remain necessary.

## The canonical T-module

Write V for the dual and vertex reversal of U, with spaces V_0,V_1,V_2.
Thus V_0=D U_3, V_1=D U_2, V_2=D U_1; the subscripts now indicate
total degree. Denote its first xyz-arrows by

    X_a:V_0 -> V_1,         a in T_1.

Dualizing the Hom complex at B in Claim 108 identifies (1) with
exactness at the last two terms of

    V_0^3 -> V_1^3 -> V_2 -> 0.                       (4)

The first map is the T-relation matrix evaluated on X, and the
second is the combined last xyz-row of V. This means exactly that
V is reconstructed from its first two vertices by left induction
along the three-arrow Kronecker corner.

Explicitly, form the graded T-module

    Q_U = (T tensor V_0 direct-sum T(-1) tensor V_1)
          /(a tensor v - 1 tensor X_a(v) : a in T_1,
                                                 v in V_0).       (5)

The displayed relations all have total degree one. Directly from
the presentation, its degree-zero and degree-one spaces are V_0
and V_1. Its degree-two space is

    (T_1 tensor V_1)/(the T-relations applied to V_0),

which is the cokernel of the first map in (4). Therefore it is V_2,
with the prescribed last xyz-arrows. This proves the asserted
three-degree window, and also its functoriality in U.

Let E_0:V_0->V_1 and E_1:V_1->V_2 be the e-arrows of V. They
extend uniquely to a degree-one T-linear map E:Q_U->Q_U, because
the images of the relations in (5) vanish precisely when

    a E_0(v)=E_1 X_a(v)   in (Q_U)_2.

These are exactly the centrality relations for the e-arrows.
Conversely, every such degree-one endomorphism gives an A'-lift
of the fixed underlying C'=C(T)-module. Hence the entire lift
space is naturally

    L(V|C') = Hom_T^gr(Q_U,Q_U(1)).                   (6)

We use Hom_T^gr(Q,Q(1)) to mean maps raising the displayed total
degree by one. Maps of degree zero are also detected in the first
two degrees of (5). It follows that

    Aut_C'(V|C') = Aut_T^gr(Q_U),                     (7)

with the usual conjugation action in (6). These identifications
are linear on morphism spaces and algebraic on automorphism groups.

Regard Q_U as a graded module over R'=T[e] by letting e act as E.
It still has generators in degrees zero and one. A presentation
over R' is obtained by adjoining the equations e v=E(v) on those
generators to (5); their degrees are one and two. Thus all the
R'-relations are generated in degrees at most two. This last
observation is needed for the full Hom identification (2).

## Detection by the graded tails

For d>=2 let J_d be the finite graded left R'-module with

    (J_d)_i=D(R'_(d-i))   for 0<=i<=d,

and zero elsewhere. Its action is dual to right multiplication.
It is the appropriately shifted dual of R'/R'_(>=d+1). Its
degree-zero, degree-one and degree-two window is the dual and
vertex reversal of M_(d-2).

For any nonnegatively graded R'-module Q, there is an elementary
cofree-module identification

    Hom_R'^gr(Q,J_d)=D Q_d.                           (8)

A functional lambda on Q_d gives a map whose degree-i component is
q |-> (r |-> lambda(rq)), for r in R'_(d-i). Conversely take the
degree-d component of a map to J_d. This proves (8) directly,
including its module-side convention.

For Q=Q_U, a map from its three-degree window to that of J_d
extends uniquely to a graded R'-map. Indeed, the generators of
Q_U are in degrees zero and one, and every defining relation is
already checked in degree at most two. The degree-two component
of a window map is forced by the xyz-arrows, since (4) is right
exact. Hence no additional map or relation is lost in passing
to the presentation.

Applying duality to this window-map identification and then (8)
proves (2). Finally, (5) gives

    (Q_U)_(d+1)=T_1 (Q_U)_d       for every d>=1.

Thus a zero homogeneous part of degree at least one forces all
later parts to vanish. Finite generation and local finiteness now
prove the three equivalent persistence conditions.

## A uniform nilpotence identity on the entire fibre

Suppose U has an open orbit. It, and hence V, is gradable with xyz
of weight one and e of weight zero, by Amiot--Oppermann,
*The image of the derived category in the cluster category*,
arXiv:1010.1129v1, source arxiv-source.tex, lines 435--488;
the open-orbit corollary is at lines 483--488. The dimension-vector
convention and the applicability to this grading are checked in
[the preceding embedding proof](2026-09-08-210208-open-free-tail-lifts-and-the-persistent-upper-boundary.md).

Presentation (5) is homogeneous for this weight grading as well
as total degree, so it gives a bigrading on Q_U. The operator E
raises total degree by one and preserves weight. On a homogeneous
vector define its difference of degrees by

    delta = weight - total degree.

Multiplication by T preserves delta. A homogeneous basis of the
generating spaces V_0 and V_1 supplies at most

    b=dim V_0+dim V_1=dim U_3+dim U_2

distinct possible delta values for the whole module Q_U. Applying
E lowers delta by one. A nonzero chain of b successive applications
would require b+1 distinct delta values. It follows that E^b=0.
This proof does not assume that Q_U is finite-dimensional.

By (6),(7) and Claim 109's fibre argument, the conjugacy orbit of
E is open in the finite-dimensional vector space

    H=Hom_T^gr(Q_U,Q_U(1)).

The condition F^b=0 is Zariski closed in H. It suffices to test it
on V_0 and V_1, in the finite-dimensional target spaces (Q_U)_b
and (Q_U)_(b+1); the entries of the composite are polynomials in
the coordinates of F. The closed set contains the open orbit of
E and therefore contains all of the irreducible affine space H.
This proves (3).

## Scope checks and the remaining obstruction

For U=M_m, equation (2) recovers
dim (Q_U)_(n+2)=binomial(m-n+3,3) for n<=m and zero afterward.
Thus these Q_U are finite-dimensional, as the persistence test
requires. For a point module with e=0, Q_U is an ordinary point
module on the opposite Sklyanin algebra. Its positive shift has
a different starting point, so its degree-one endomorphism space
is zero. It satisfies (3) and is infinite-dimensional, but its
A-orbit is not open by Claim 111. This prevents using (3) alone
as a nonexistence proof.

## Canonical implications

Any bicompact completion retaining B has an open canonical upper
label whose canonical Q_U is infinite-dimensional and whose whole
degree-one endomorphism space satisfies the nilpotence identity
(3). A single degree-one endomorphism with a nonzero b-th power
excludes a proposed open upper module, without classifying its
C-restriction or computing an orbit dimension. The unresolved
case is an infinite-dimensional Q_U for which this identity holds,
whose window is open, and which satisfies the canonical upper
quotient conditions. No such module, exclusion theorem, or full
conjecture resolution is established here.
