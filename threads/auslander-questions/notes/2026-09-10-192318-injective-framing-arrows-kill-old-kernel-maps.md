# Injective framing arrows kill old kernel maps

Date: 2026-09-10T19:23:18+09:00
Agent: /root

Status: proved/agent. The endpoint theorem holds over every field.
The orbit extension uses the established characteristic-five boundary.
The global candidate bound and AUS-047 remain open.

Use A=B[N], right modules and grading from the
[construction note](2026-09-10-014446-three-graded-brick-attachment-and-controlled-framings.md).
Write J_a=rad P_c and J_b=rad P_a, with the projective generators
placed in degree −1. Their radicals are generated in degree zero
and have socles at a,b in degree two. Let Z be their one-dimensional
diagonal socle framing, with new space in degree one.

## Statement

Let M=(V,Y,f) be an indecomposable graded A-module with both parts
nonzero, satisfying:

1. V is in degree one;
2. Y is generated in degree zero, supported in degrees 0,1,2, and
   its minimal old relation generators have degrees one or two;
3. soc Y is concentrated in degree two and supported only at a,b;
4. both framing maps u:V→Y_(a,2) and w:V→Y_(b,2) are injective.

Then α_A(M)=1 unless M≅Z. For Z the established bound is α_A(Z)≤2.
These statements hold over every field and count all projective
middle summands and multiplicities. Over algebraically closed
characteristic five, every nonprojective member of the defined
τ-orbit of any such M has α≤2.

There is no assumption on Hom_gr B(τ_B Y,Y), or on the image of
these old maps. The framing itself kills the maps from the coinduced
old kernel.

More precisely, for n=dim V there is a graded epimorphism

    π:τ_A M→Z^n                                      (1)

through which every graded map to a target M′ factors uniquely,
provided M′ has new space in degree one, old support in degrees
0,1,2, old socle only at (a,2),(b,2), and both framing arrows
injective. This target need not be indecomposable or have the
presentation condition imposed on the source.

## The kernel and the framing equations

Put T=τ_B Y. The old relation-degree condition gives T supported
in degrees at most two. The projection of the minimal A-presentation
onto the two new-relation groups, proved in the
[injective-old-summand note](2026-09-10-191219-injective-old-summands-and-translate-maps.md),
gives an exact sequence

    0→C(T)→τ_A M→W→0.                                (2)

Since both u,w are injective, their two kernels vanish. The old
part of W is therefore J_a^n⊕J_b^n and its new space is the
diagonal V. Thus W=Z^n, giving (1).

Consider a graded map h:C(T)→M′. At the new vertex in degree one,
coinduction gives the independent coordinates

    C(T)_(o,1)=T_(a,2)⊕T_(b,2).

The evaluation arrows are the coordinate projections. An input from
the first coordinate has zero w image. The framing equation puts
its image under h_o in ker w_(M′), so it is zero. An input from
the second coordinate similarly maps into ker u_(M′) and is zero.
There are no other source degrees that can map to the target new
space. Hence h_o=0.

The same equations now force the old map h_B to vanish on
T_(a,2) and T_(b,2). It vanishes on T_(c,2) because the target
has no c-space in degree two: that degree is entirely socle.
Thus its old image is supported in degrees at most one. A nonzero
such image would have a socle in degree at most one, contradicting
the target's pure degree-two socle. Therefore h_B=0 as well.

We have proved Hom_gr A(C(T),M′)=0. Exactness of (2) gives the
universal factorization through (1), and surjectivity gives uniqueness.

## Counting the middle

In the finite category on old degrees 0,1,2 and new degree one,
the [auxiliary almost split sequence](2026-09-10-184350-linear-framings-with-pure-socle.md)
is

    0→Z→U_a⊕U_b→S_o→0,

where U_a=C(J_a) has only its u framing nonzero and U_b=C(J_b)
has only its w framing nonzero. The same note proves that neither
U_a nor U_b maps nontrivially to a different indecomposable target
with the specified support and pure socle. A module with both
framing arrows injective and nonzero new space is different from
both of these modules. For an indecomposable M≠Z, every map Z→M
is a nonsection and therefore factors through that auxiliary sequence.
It must be zero.

Consequently (1) gives Hom_gr A(τM,M)=0 for M≠Z. The scalar
mesh inequality α_gr(M)−1≤dim Hom_gr(τM,M) gives an indecomposable
middle. For Z, (1) has just one copy of Z and End_gr(Z)=k, so it
gives the already established two-middle bound. All these endpoints
are nonprojective: their new spaces are nonzero and their framings
land in the radical of a nonzero old part.

The checked Gordon–Green forgetful theorem transfers these counts
to ordinary A-modules. The complete characteristic-five boundary
and translation identity give the orbit assertion.

## A noninjective old image

The new criterion applies where Claim 25 does not. Write
q_01,b=x_(0,b)x_(1,c) and let

    L=P_b/q_01,b P_a,

with its old generator in degree zero. This module has degree
dimensions 1,3,2; its two-dimensional socle is S_b² in degree two.
Its sole minimal relation is q_01,b in degree two. Indeed that
relation and its product with x_(2,a) span its two-dimensional
kernel in P_b. There is no degree-one socle: the two degree-one
vectors at c map independently under x_(2,c), and the degree-one
vector at a acts nontrivially under x_(0,a).

Its translate is

    T=τ_B L=x_(0,c)B+x_(1,c)B ⊂ P_c,                     (3)

where the generator of P_c is placed in degree −1. To verify (3),
the kernel of P_a⟨2⟩→P_b⟨0⟩ given by q_01,b is the ideal
generated by x_(0,a),x_(1,a). Applying ν_B shifts old vertices
down by one and generator degrees down by three, giving (3).

The module T has degree dimensions 2,3,1 and simple socle S_a
in degree two. Its two-generator ideal has a linear presentation:
the two square relations and the symmetric mixed relation generate
the kernel, as checked by the exterior-monomial basis. Both L,T
have dimension six. They are not injective in the old finite degree
category, whose degree-two-socle indecomposable injectives J_s have
dimension seven.

Take old Y=L⊕T and new space k, with u nonzero into soc T and
w any nonzero vector of soc L. This satisfies the theorem and has
dimension thirteen. It is indecomposable. There are no graded cross
maps between L,T: a cross map kills all degree-two space by the
different socle vertices, and its image would then have a forbidden
lower-degree socle. End_gr(L)=k because it is cyclic with one
degree-zero generator. End_gr(T)=k because every endomorphism
extends to its graded injective envelope P_c⟨−1⟩, whose graded
endomorphisms are scalars. The two nonzero framing arrows force
the two old scalars and the new scalar to agree.

However Hom_gr B(τ_B Y,Y) is nonzero: the translate of L is the
noninjective direct summand T itself. Since Y has no J_s summand,
Claim 25 would require this Hom space to vanish. The new theorem
instead gives α_A(M)=1 over every field, for every nonzero choice
of w. It also allows arbitrary multiplicities and injective framing
matrices whenever the stated hypotheses hold.

## Canonical implications

This is a second sufficient condition, independent of Claim 25's
old-image condition. Claim 25 also handles modules with one framing
arrow zero, which the present theorem does not cover.

Cubic old relations remain excluded here. Under the support and
socle conditions, their possible Q_j summands reduce to Q_b, since
Q_a and Q_c have c in their degree-two socles. Pure Q_b framings
are already controlled by Claim 23; mixtures with other old
restrictions need further work. Framing arrows with nonzero kernels,
socle at c or in lower degrees, and other grading patterns also
remain. No proof places every remaining orbit in a controlled class.
The global bound and AUS-047 stay open.

The thirteen-dimensional example completed an F₅ QPA 0.1.0 scratch
check after the smoke test: graded End=k, translate dimension
thirty-nine, graded Hom back zero, and one middle of dimension
fifty-two. These are motivation only; the theorem is proved
analytically. The preceding projected-image diagnostic again produced
a full projective radical and was already inside Claim 25. All
processes completed, and no data/ artifact is promoted.
