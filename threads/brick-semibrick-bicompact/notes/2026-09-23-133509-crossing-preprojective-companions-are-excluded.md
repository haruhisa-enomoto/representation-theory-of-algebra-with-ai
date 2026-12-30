# Crossing preprojective companions are excluded

Date: 2026-09-23T13:35:09+09:00
Agent: /root
Status: proved/agent

## Result

Work over C with the 195-dimensional branching bypass algebra A_b and
its thin brick B in the [input note](2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md).
Suppose B is a canonical lower label of a bicompact torsion pair.
There is no other lower label D supported on {z,x} with

    dim D_x >= dim D_z.

This excludes the entire preprojective family for the six arrows z->x,
not merely the first candidate of dimensions (1,6). It permits arbitrary
additional labels elsewhere. Together with the earlier
[tail-support exclusion](2026-09-23-123823-lower-companions-must-cross-the-bypass-prefix.md),
the remaining companions supported on {z,x}, if any, must have
dim D_z>dim D_x. More general crossing supports remain open.

The proof removes D by Claim 136. Its perpendicular has many free
arrows, and the transported B cannot have an open orbit. All dimensions
below follow from the argument; exploratory rational QPA checks are
not needed as evidence.

## Two surjective arrows in the old injective

Let C be the old 36-dimensional algebra on z,x,y. Write H for the
hereditary six-arrow algebra on z,x, and set

    J=I_y^C,       N=J/S_y.

Thus dim J=(21,6,1), and N is an H-module of dimensions (21,6).
Both N(e_1) and N(z_1) are surjective. Here z_1 is the old arrow,
not a prefix vertex.

To verify this directly, the degree-two path space has dimension 21.
The six paths e_1 b_2, for b=e,s,t,u,v,z, are linearly independent.
Indeed, in a relation combination supported on those six paths,
comparison first with z_1 s_2 and s_1 z_2 eliminates the two
additional z-relations, after which comparison with the five positive
a_1 e_2 terms eliminates the commutation relations. The remaining
eight relations have neither e nor z in their words and cannot
contribute to the proposed combination.

The six paths z_1 b_2 are independent too. Modulo the relations,

    z_1 e_2=e_1 z_2,
    z_1 s_2=e_1 z_2-e_1 s_2,

and the other four paths z_1 t_2,z_1 u_2,z_1 v_2,z_1 z_2 occur
in no relation. Independence follows from that of e_1 s_2,e_1 z_2.
Dualizing these two injective path-multiplication maps gives the
asserted surjectivity on J and hence on N.

Let R be the H-brick of dimensions (1,1), with e_1=1 and all other
arrows zero. These surjections imply

    Hom_H(N,S_x)=0,       Hom_H(N,R)=0.                 (1)

For the first, e_1 generates the target component of N. For the
second, commutation with z_1 forces the map at x to vanish, and
commutation with e_1 then forces the map at z to vanish.

## Dimensions and ambient projective dimension of D

Put a=dim D_z, b=dim D_x. A canonical lower label has an open orbit
by Claim 99. In this support the representation variety is exactly
the affine H-variety, so D is rigid and

    a^2+b^2-6ab=1.                                    (2)

If a=0, D=S_x, already excluded by the tail-support theorem. Thus
assume a>0 and b>=a. Equation (2) gives b>5a. Since an indecomposable
H-module other than S_x is generated at z, b<=6a. Set

    c=6a-b,       0<=c<a.                             (3)

We next prove pd_C D<=1; this is not automatic for a module supported
on the first two vertices of C. Let P be the z-projective of H and
let Q=P/S_x be its quotient obtained by killing the e_1 basis vector
at x. Thus dim Q=(1,5), e_1=0, and its other five arrows are coordinate
inclusions. The H-projective presentation of Q gives

    Ext_H^1(Q,N)=coker N(e_1)=0.

The module

    D_0=P^(a-c) direct-sum Q^c

has dimensions (a,b) and Ext_H^1(D_0,N)=0. Vanishing of this Ext
space is open on rep_H(a,b): the hereditary Euler formula expresses
its dimension as dim Hom_H(-,N) minus a fixed integer. The dense
orbit of D therefore meets this nonempty open set. Consequently

    Ext_H^1(D,N)=0.

From 0->S_y->J->N->0, injectivity of J and extension-closedness
of the H-support give

    Ext_C^2(D,S_y)=Ext_C^1(D,N)=Ext_H^1(D,N)=0.

Every second projective term over C is supported at y: C has three
successive levels and only relations from z to y. Thus the last
vanishing kills the second term of the minimal resolution of D.
It proves pd_C D<=1. The old suffix is successor-closed in A_b, so
its projectives are the ambient ones and pd_(A_b) D<=1 as well.

## The old perpendicular is a large Kronecker category

First take the Hom--Ext perpendicular of D inside mod H. The finite
model and rank theorem of Claim 136 makes it a one-simple finite
module category. It is hereditary: its finite projective generator
has ambient projective dimension at most one, so the derived inclusion
argument of that claim applies to this wide subcategory. Hence the
perpendicular is add V for a rigid brick V.

The Euler perpendicular equation and rigidity give

    dim V=(c,a).                                       (4)

In detail, the equation is a v_z-c v_x=0. The coordinates a,c
are coprime by (2), and their quadratic value is one, so the
positive multiple allowed by the equation must have multiplier one.

We also have Hom_H(N,V)=0. To see this without a classification of
Kronecker components, consider

    V_0=R^c direct-sum S_x^(a-c).

It has dimensions (c,a) and Hom_H(N,V_0)=0 by (1). The dense
rigid orbit of V meets this open Hom-vanishing locus. It follows that

    Hom_C(J,V)=Hom_H(N,V)=0.                            (5)

Now put E_C=D^perp_(0,1) inside mod C. Its finite model has two
simples, and J belongs to it. For any X in E_C, the evaluation map

    X -> J^(dim X_y)

is an isomorphism at y. Its kernel and cokernel remain in E_C,
because E_C is wide. They are supported on H, so both are sums
of V. Equation (5) forces the cokernel to vanish. Thus every X has
an exact sequence

    0 -> V^s -> X -> J^t -> 0.                         (6)

The objects V,J are Hom-orthogonal bricks, with zero self-extensions,
and Ext^1(V,J)=0 by injectivity of J. They are the two simples of
E_C, and its only possible arrows go from J to V. Their number is

    m=dim Ext_C^1(J,V)=120a-21c=21b-6a.                (7)

For (7), Hom(J,V)=0 by (5), and Ext_C^2(J,V)=0 because V_y=0
and the second projective term is supported at y. The Euler form gives
chi_C(J,V)=21c-120a. Since a quiver with arrows only from J to V
has no paths of length two, its finite model has no relations.
Therefore E_C is exactly the m-arrow Kronecker module category.

## Reattaching the prefix leaves all m arrows free

Choose linear representatives of a basis of Ext_C^1(J,V). The
extension model (6) realizes an E_C-object from spaces K,Y by

    X_z=(K tensor V_z) direct-sum (Y tensor J_z),
    X_x=(K tensor V_x) direct-sum (Y tensor J_x),
    X_y=Y,

with m arbitrary arrow maps Y->K. The choice of cocycle representatives
is linear, so compatibility of extension classes gives compatibility
of their representatives. The remaining off-diagonal part of a
morphism lies in Hom(J,V)=0. Thus morphisms in this chosen model
act by the corresponding block-diagonal maps.
The x->y arrows vanish on the V-part and are the six coordinate
projections on the J-part. Every length-two z->y path consequently
depends only on the J-part, independently of the m extension maps.

The Hom--Ext perpendicular of D in mod A_b therefore has the
following finite bound-quiver model Gamma. Retain the five vertices
o,u1,u2,v1,v2 and their a,b arrows, and add vertices Y,K. Each old
c_j:v_j->z becomes c arrows to K and 21 arrows to Y. The old
prefix commutation relations hold componentwise on these arrows.
There are m arrows Y->K.

The bypass d has a components o->K and six components o->Y.
Its sole relation

    d e_2=p s_1 s_2

determines one of the latter six components from the Y-components
of p. Eliminate it; the other five are free. There are no further
relations involving the m arrows Y->K. This follows also directly
from the preceding description of all length-two old paths. The
construction and its inverse respect morphisms and exact sequences,
so this is an exact finite model, not just a description of its objects.

## The transported B has too many parameters

The two bricks B,D are Hom-orthogonal: a map B->D vanishes first
on the prefix and then at x, while a map D->B vanishes first at x
by e_2 and then at z by e_1. Since pd D<=1, the Euler form gives

    e=dim Ext^1(D,B)=5b-10a.

Claim 136 transports B to a brick B^+ with dimensions

    (1,1,1,1,1, 1+ea,1+eb,1)

in the old vertex order. In Gamma its Y-dimension is one, and (6)
and (2) give its K-dimension

    s=(eb-5)/a=20b-5a.

Thus its Gamma dimension vector is (1,1,1,1,1,1,s). Its orbit
dimension is s^2+5. Varying only the m free arrows Y->K supplies
an affine space through B^+ of dimension ms, with

    ms-(s^2+5)=s(b-a)-5>0.                            (8)

The smallest case a=1,b=6 has m=120,s=115, and the excess is
570. For all cases in (3), b>5a and s=20b-5a, so (8) holds.
An open orbit cannot meet this larger affine space in an open
neighborhood. But a bicompact completion containing B,D would make
B^+ a canonical lower label, whose orbit is open by Claim 99.
This contradiction proves the result.

## Canonical implications

This is an application of Claims 99 and 136, not a new general
catalog mechanism. The crossing-support frontier is sharpened:
no lower companion can lie on {z,x} with x-dimension at least its
z-dimension. The reverse dimension regime and larger crossing
supports remain unclassified. No full campaign target is resolved.
No durable computation or data output is needed for this proof.
