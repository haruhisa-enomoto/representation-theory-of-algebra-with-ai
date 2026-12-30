# A rigid repair still leaves infinitely many upper labels

Date: 2026-09-08T11:38:22+09:00
Agent: codex
Status: proved/agent

## Result and scope

Use the 14-dimensional algebra A and open brick B of
[the preceding construction](2026-09-08-112049-open-brick-with-infinite-extension-category.md).
Replacing the middle simple by the rigid brick J of dimension (0,3,1)
still does not produce a bicompact torsion class. The compact class
T(B,J) has an affine twenty-parameter semibrick of upper-cover labels,
all of dimension (10,8,3). The proof works over every algebraically
closed field, without a characteristic restriction.

A lifting criterion explains both this family and the preceding
four-parameter family. This is a closed counterexample candidate,
not a refutation of Asai's conjecture or a resolution of the campaign.

## Conventions and the repaired lower boundary

Use left representations, with products interpreted as composition of
maps. The arrows are e_1,x_1,y_1:1 -> 2 and e_2,x_2,y_2:2 -> 3,
and the relations are

    x_2 e_1=e_2 x_1,       y_2 e_1=e_2 y_1,
    x_2 x_1=0,             y_2 y_1=0.

The brick B has all vertex spaces k, e_1=e_2=1, and other maps zero.
Let R be the three-arrow Kronecker algebra on vertices 2,3. Regard
R-modules as A-modules with zero vertex-1 space; write e,x,y for their
three maps. The projectives P_2,P_3 are the same for A and R, so
projective resolutions of R-modules supported here compute their Ext
against arbitrary A-modules by restriction to vertices 2,3.

Take J_2=k^3, J_3=k, with e,x,y the coordinate projections. These
maps force End(J)=k. The chart where the combined map J_2 -> J_3^3
is invertible is a single orbit. Also

    0 -> P_3^8 -> P_2^3 -> J -> 0

is a projective resolution. Since Hom(J,J)=k, applying Hom(-,J)
and counting dimensions 9 and 8 gives Ext^1_A(J,J)=0.

The maps e_1,e_2 force Hom(B,J)=0. For a map J -> B, the x equation
forces its vertex-3 component to vanish, and the e equation then
forces its vertex-2 component to vanish. Thus {B,J} is a semibrick
of open bricks. Write

    T=T(B,J),       F=T^perp=B^perp intersect J^perp.

For any A-module X, Hom(B,X)=0 is equivalent to injectivity of
(x_1,y_1):X_1 -> X_2^2, as checked in the preceding note.

## A general lifting criterion

Let Q be an R-module. Suppose an R-brick K=(U,V;e,x,y) satisfies:

1. Hom_R(Q,K)=Ext^1_R(Q,K)=0.
2. Every nonzero map K -> Y, for Y in Q^perp, is monic.
3. (x,y):U -> V^2 is surjective.

Put H=ker(x) direct-sum ker(y) and Z=ker(x,y). Choose a linear map
L:H -> U such that, for (u,v) in H,

    x L(u,v)=e u,       y L(u,v)=e v.

Such a map exists by condition 3. For each z in Hom_k(H,Z), define
an A-module N_z by

    (N_z)_1=H,       (N_z)_2=U,       (N_z)_3=V,
    x_1(u,v)=u,      y_1(u,v)=v,      e_1=L+z,

with last three maps e,x,y. The displayed conditions verify all four
relations of A. The following assertions hold:

    Hom_A(B direct-sum Q,N_z)=Ext^1_A(B direct-sum Q,N_z)=0;
    N_z is an upper label of T(B,Q);
    End_A(N_z)=k, and Hom_A(N_z,N_w)=0 when z!=w.

For the first assertion concerning B, apply Hom(-,N_z) to its
resolution

    0 -> P_3^2 -> P_2^2 -> P_1 -> B -> 0.

The resulting differentials are H -> U^2, (u,v) |-> (u,v), and
U^2 -> V^2, (u,v) |-> (x u,y v). The first map identifies H with
the kernel of the second. This gives both Hom and Ext^1 vanishing.
For Q the assertion follows from restriction and condition 1.

Set F_Q=(B direct-sum Q)^perp. A nonzero map f:N_z -> X with X
in F_Q has nonzero restriction to vertices 2,3: otherwise the arrow
equations and injectivity of (x_1,y_1) for X would force f_1=0.
Condition 2 makes this restriction monic. Injectivity of (x_1,y_1)
for N_z then makes f_1 monic too. Thus every such nonzero f is monic.
For every embedding N_z -> X in F_Q, the long exact Hom sequence
and Ext^1_A(B direct-sum Q,N_z)=0 show that its cokernel lies in F_Q.

Every proper quotient of N_z lies in T(B,Q): otherwise composing its
projection with its nonzero torsion-free quotient would give a nonmonic
nonzero map N_z -> F_Q. These properties are precisely the
torsion-free-almost-torsion conditions for upper labels (Claims 2,4).

Finally a map N_z -> N_w restricts to a scalar c on the brick K.
Its x_1,y_1 equations force its vertex-1 component to be c times the
identity. The e_1 equation then reads c(z-w)=0. This proves the last
assertion. In particular, if H and Z are nonzero, an infinite field
gives infinitely many upper labels and T(B,Q) is not cocompact.

The hypotheses of this criterion are explicit: the criterion does not
assert that arbitrary Kronecker bricks or arbitrary rigid Q satisfy them.

## An explicit eight-by-three Kronecker brick

For the present Q=J, take V=k^3 and

    U={(a,b,c) in V^3 : a_1+b_2+c_3=0},
    e(a,b,c)=a,       x(a,b,c)=b,       y(a,b,c)=c.

Thus dim U=8. Denote the functional a_1+b_2+c_3 by t. Any
endomorphism h on V belonging to an endomorphism of K must satisfy
t composed with (h,h,h)=d t for a scalar d, because it preserves
ker(t). Comparing the coefficients of a,b,c gives h=d identity.
The map U -> V^3 is injective, so its source component is also scalar.
This proves End_R(K)=k.

A map J -> K is determined by w in V, the image of 1 at vertex 3.
The arrow equations require (w,0,0), (0,w,0), (0,0,w) all to lie in
U. These three requirements are w_1=w_2=w_3=0. Thus Hom_R(J,K)=0.
The displayed resolution of J gives a Hom complex with two spaces of
dimension 24. Its first map has zero kernel, hence is an isomorphism;
therefore Ext^1_R(J,K)=0.

We next verify the monomorphism condition, without using a classification
of Kronecker modules. If Y belongs to J^perp, its combined arrow map

    E_Y=(e_Y,x_Y,y_Y):Y_2 -> Y_3^3

is injective: a nonzero vector in its kernel would give a nonzero
map J -> Y with zero vertex-3 component. Moreover its image cannot
contain W^3 for a nonzero subspace W of Y_3. Otherwise a nonzero
w in W and the unique inverse images of (w,0,0), (0,w,0), (0,0,w)
would define a nonzero map J -> Y.

Let f:K -> Y have vertex-3 component h:V -> Y_3, and put D=ker h.
If h=0, injectivity of E_Y forces f=0. If 0<dim D<3, then t is
nonzero on D^3, so U+D^3=V^3. Consequently

    (h,h,h)(U)=(image h)^3.

The arrow equations put this space inside image(E_Y), contradicting
the preceding observation. Thus a nonzero f has h injective. The
same equations and injectivity of U -> V^3 then force f_2 injective.
This proves condition 2 of the criterion.

The map (x,y):U -> V^2 is surjective: for prescribed b,c choose
a_1=-b_2-c_3. Its kernel is

    Z={(a,0,0):a_1=0},       dim Z=2.

Both x and y are surjective, so dim H=5+5=10. For complete explicitness,
if u=(a,0,c) belongs to ker x and v=(a',b',0) belongs to ker y, use

    L(u,v)=((-a_2-a'_3,0,0),a,a').

This lies in U and has x L=e u and y L=e v.

## Consequences for the candidate

The lifting criterion now gives N_z of dimension (10,8,3), indexed
injectively by the twenty-dimensional affine space Hom_k(H,Z). They
form a semibrick of upper labels of T(B,J). Since k is algebraically
closed it is infinite, so T(B,J) is not cocompact.

The preceding four-parameter family also fits the criterion: take
Q=S_2 and K=J. Then H has dimension four and Z has dimension one.
The injective combined arrow map of J verifies the required
monomorphism condition directly for S_2^perp, and the resolution
0 -> P_3^3 -> P_2 -> S_2 -> 0 gives Ext^1(S_2,J)=0.

Thus replacing S_2 by J changes which upper labels occur but does not
make their number finite. No assertion about all subsequent Kronecker
replacements is needed or established here. All arguments are direct
proofs; no computation, data output, or computational certificate was used.

## Canonical implications

Claim 101 now closes both explicit lower semibricks {B,S_2} and {B,J}.
The lifting criterion supplies a reusable way to detect infinite upper
boundaries for other controllers supported on vertices 2,3. It does
not imply that every bicompact class has finite homogeneous wide
categories; that possible strengthening of Claim 100 remains unresolved.
