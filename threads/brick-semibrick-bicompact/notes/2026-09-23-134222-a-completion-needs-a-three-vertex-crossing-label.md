# A completion needs a three-vertex crossing label

Date: 2026-09-23T13:42:22+09:00
Agent: /root
Status: proved/agent

## Result

Work over C with the branching bypass algebra A_b and its thin brick B.
Write P={o,u1,u2,v1,v2,z} for the prefix and {x,y} for the tail.
Every hypothetical bicompact torsion pair having B as a canonical
lower label has another lower label whose support meets both P and
the tail and contains at least three vertices.

Thus arbitrary prefix-supported labels, together with crossing labels
on one or two vertices, cannot complete B. No bound is imposed on
their dimensions. The result does not exclude larger crossing labels
or settle a full campaign target.

## A quotient test for a finite lower semibrick

Let y be a sink vertex of an acyclic bound-quiver algebra A, and put
A_0=A/Ae_yA. Write q for deletion of the y-component. This is exact:
every path involving y ends there, and all the other vertex spaces
and arrow maps are retained. It is also the largest A_0-quotient
functor.

Suppose a finite lower semibrick is {B} union D, every member of D
is supported away from y, and B_0=qB is a nonzero brick. If

    Hom_A(D,B_0)=0 for every D in D,                    (1)

then {B_0} union D is a semibrick over A_0. The other required
vanishing follows by adjunction:

    Hom_(A_0)(B_0,D)=Hom_A(B,D)=0.

Exactness of q on quotient filtrations gives

    T_A(B,D) intersect mod A_0 = T_(A_0)(B_0,D).        (2)

Indeed, applying q to a filtration by quotients of the generators
gives one inclusion, while every q-generator is an ambient torsion
object and the subcategory mod A_0 is extension-closed. Therefore
B_0 is a canonical lower label of the restricted pair. If the
original pair is bicompact, Claim 82 makes that restriction bicompact,
and Claim 99 makes the orbit of B_0 open.

This test also gives a useful necessary condition without a support
classification: if B_0 is a brick with a nonopen orbit, some other
lower label either has a nonzero y-component or has a nonzero map
to B_0.

## The deleted brick is not open

Apply this to the sink y of A_b. The brick B_0 has one-dimensional
spaces on o,u1,u2,v1,v2,z,x, all prefix arrows and e_1 equal to one,
and its other arrows zero. Its socle is S_x: from every other
vertex an identity path leads to x.

All the old quadratic relations and the mixed bypass relation end
at y, so they disappear in A_0. Keeping the displayed identity arrows
fixed and setting s_1=lambda gives an algebraic family of bricks.
The identity arrows force every isomorphism between two members to
use the same scalar at every vertex, so two members are isomorphic
only when their parameters agree. The preimage of the orbit of B_0
in this affine line is {0}, which is not open. Hence B_0 has no
open orbit.

## All possible two-vertex crossing supports

By the [tail-support theorem](2026-09-23-123823-lower-companions-must-cross-the-bypass-prefix.md),
no other lower label is supported wholly on {x,y}. Suppose for a
contradiction that every crossing lower label has at most two
vertices in its support.

A brick has connected support in the full subquiver on that support.
The only arrows crossing from P to {x,y} are the six arrows z->x
and the bypass d:o->x. Thus only the supports {z,x} and {o,x}
need consideration. In particular, every other lower label has zero
y-component.

If D is prefix-supported, Hom(D,B_0)=0 because its image would have
to contain the socle S_x. If D is supported on {o,x}, it must be
the unique nonsimple indecomposable L on that single arrow, with
dimensions (1,1) and d=1. A map L->B_0 vanishes at o by the outgoing
prefix arrow and then at x by d. Thus Hom(L,B_0)=0 too.

Finally suppose D is supported on {z,x}, with dimensions (a,b).
The [preprojective exclusion](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md)
already rules out b>=a. Hence a>b. Every map D->B_0 factors through
its submodule R supported on z,x, with e_1=1 and its other arrows zero.
We show Hom(D,R)=0 using only the open-orbit condition on D.

The H-variety for the six-arrow quiver at (a,b) is affine, and the
orbit of D is open dense. There is a module D_0 at that dimension
with e_1=0 and z_1 surjective, since a>=b. Every map D_0->R vanishes
at z by e_1, and at x by z_1. Thus the Hom-vanishing locus is
nonempty and open. It meets the dense orbit of D, proving

    Hom(D,R)=Hom(D,B_0)=0.

All other lower labels consequently satisfy (1). The quotient test
would make B_0 an open canonical lower label, contradicting its
explicit family. This proves the three-vertex support requirement.

## Canonical implications

The previous preprojective exclusion rules out an individual family
of companions regardless of other labels. The present result also
excludes using only the remaining two-vertex crossing companions
together with arbitrary prefix-supported ones. The reverse-dimensional
labels on {z,x} are not individually excluded in the presence of
larger crossing labels.

This is a further application of Claims 82, 99 and 136, with no
additional catalog entry. No computation or data output is used.
The full-resolution goal remains active and unachieved.
