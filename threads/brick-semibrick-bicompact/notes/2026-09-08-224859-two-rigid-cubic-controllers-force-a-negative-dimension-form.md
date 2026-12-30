# Two rigid cubic controllers force a negative dimension form

Date: 2026-09-08T22:48:59+09:00
Agent: codex
Status: proved/agent

## Statement

Use the 38-dimensional algebra A and its augmentation brick B from
[the cubic construction](2026-09-08-222411-a-cubic-augmentation-example-and-its-first-completion.md).
Thus A has vertices 1,2,3,4, arrows e,x,y at consecutive stages,
central-e commutations, and the four cubic relations

    x^3=y^3=x^2 y+x y x+y x^2=x y^2+y x y+y^2 x=0.

Let D have dimension vector (0,2,1,2), all e-arrows zero, x_2,y_2
the two coordinate projections k^2 -> k, and x_3,y_3 the coordinate
inclusions k -> k^2. Let J have dimension vector (0,0,3,1), with
e_3,x_3,y_3 the three coordinate projections. Then {B,D,J} is a
semibrick, and D and J are rigid open bricks.

For every A-module U satisfying

    Hom_A(B direct-sum D direct-sum J,U)=0,
    Ext^1_A(B direct-sum D direct-sum J,U)=0,             (1)

there is an integer s>=0 such that

    dim U=s(38,31,16,6).                                (2)

The dimension form obtained from the displayed arrows and relations
has value -113s^2 on this vector. Over an algebraically closed field,
no nonzero U satisfying (1) has an open orbit. Consequently there is
no bicompact torsion class having all of B,D,J as canonical lower
labels, regardless of any additional labels.

In particular T_A(B,D,J) is a compact class which is not cocompact.
This excludes a second explicit completion of the cubic example;
it does not exclude every completion of B, or resolve a full campaign
conjecture. The argument works in every characteristic.

## The two rigid controllers

All relations hold for D and J. The cubic relations start at vertex 1,
where both modules vanish, and the e-commutations for D have both
sides zero. For J there is only one nonzero stage.

The pair of middle x,y maps of D is a basis of (k^2)^*, and its
last pair is a basis of k^2. The equations for an endomorphism then
force scalar maps at all three nonzero vertices, so End(D)=k.
Moreover the same two basis conditions define an open chart in
the x,y-representation space. Normalize those pairs to the displayed
projections and inclusions. The e-commutations become

    E_3 [1,0]=[1,0]^t E_2,
    E_3 [0,1]=[0,1]^t E_2,

which force E_2=E_3=0. Thus D has an open orbit. The calculation
of (8) with U=D gives ranks three and two for its two differentials,
so Ext^1(D,D)=0 as well. The analogous three-projection chart gives
End(J)=k and openness for J. Its resolution below then gives
Ext^1(J,J)=1-9+8=0.

The identity e-chain of B forces Hom(B,D)=Hom(B,J)=0. A map
from any module to B is determined by its last component, which
must annihilate the last x,y images. Those images span for both
D and J, giving Hom(D,B)=Hom(J,B)=0. A map D -> J vanishes
first at vertex 2, then at vertices 3 and 4 by generation through
x,y. In a map J -> D, the surjective e-arrow of J forces the
vertex-4 component to vanish, and the x,y inclusions of D then
force its vertex-3 component to vanish. This proves the semibrick
assertion.

## What perpendicularity to J forces

Write u_i=dim U_i, and write E_i,X_i,Y_i for its arrow maps.
The resolution of J is

    0 -> P_4^8 -> P_3^3 -> J -> 0.

Thus its Hom--Ext vanishing in (1) implies

    3u_3=8u_4.                                        (3)

We also need the resulting last-arrow structure. Here is a direct
linear-algebra derivation, without a perpendicular-category or
reflection classification. Let V=U_3, W=U_4, and

    F=(E_3,X_3,Y_3):V -> W^3.

Hom(J,U)=0 makes F injective: a vector in its kernel would give
a nonzero map J -> U with zero last component. Put C=coker F,
let q:W^3 -> C be the quotient map, and let q_0,q_1,q_2:W -> C
be its three components. The map

    (q_0,q_1,q_2):W -> C^3                              (4)

is injective too. Indeed an element w of its kernel has all three
coordinate copies in image F. Their unique inverse images define
a map J -> U with last component w, so w=0.

Equation (3) gives dim W=3 dim C. Hence (4) is an isomorphism.
Write r=dim C. Identifying W=C^3, the last-arrow representation is

    V={(a,b,c) in (C^3)^3 : a_0+b_1+c_2=0},
    E_3(a,b,c)=a, X_3(a,b,c)=b, Y_3(a,b,c)=c.           (5)

In particular

    u_3=8r, u_4=3r,
    E_3 is surjective,
    (X_3,Y_3):U_3 -> U_4^2 is surjective.              (6)

For the last assertion, prescribe b and c and choose a_0 to satisfy
the equation in (5). This is the eight-by-three Kronecker module
already used in the earlier quadratic repair, now derived for every
module in the relevant Hom--Ext perpendicular.

## Perpendicularity to D and the kernels of e

The resolution of D is

    0 -> P_4^3 -> P_3^5 -> P_2^2 -> D -> 0.             (7)

The five middle kernel generators of P_2^2 -> D are e on each
top generator, x on the second, y on the first, and x on the
first minus y on the second. Their three syzygies come from the
e-commutations. After imposing the five middle relations, the last
space is spanned by x_3 x_2 and y_3 x_2 on the first top generator;
their images are the two independent basis vectors of D_4. All
e-composites vanish by commutation. Thus no further last-vertex
generator of the kernel is needed. The kernel has dimension vector
(0,0,5,12), and P_3^5 maps onto it with kernel (0,0,0,3).
The three displayed syzygies in (8) are independent, each having
its own e_3 entry in one of the last three coordinates. This verifies (7).

Applying Hom(-,U) gives the complex U_2^2 -> U_3^5 -> U_4^3
with maps

    Phi(a,b)=(E_2 a,E_2 b,X_2 b,Y_2 a,X_2 a-Y_2 b),

    Delta(z_1,...,z_5)=(E_3 z_5-X_3 z_1+Y_3 z_2,
                       E_3 z_4-Y_3 z_1,
                       E_3 z_3-X_3 z_2).              (8)

Since E_3 is surjective, Delta is surjective. Conditions (1)
therefore say Phi:U_2^2 -> ker Delta is an isomorphism, and give

    2u_2=5u_3-3u_4=31r.                               (9)

They also make E_2 surjective. For any z_1 in U_3, set z_2=z_3=0
and choose z_4,z_5 with E_3 z_4=Y_3 z_1 and
E_3 z_5=X_3 z_1. The resulting tuple lies in ker Delta, and
its inverse under Phi provides a with E_2 a=z_1.

Put V_0=ker E_2 and W_0=ker E_3. Restricting the isomorphism
Phi to the locus z_1=z_2=0 gives an isomorphism

    V_0^2 -> W_0^3,
    (a,b) |-> (X_2 b,Y_2 a,X_2 a-Y_2 b).               (10)

The e-commutations ensure X_2,Y_2 map V_0 into W_0. No openness
or rigidity of U has been assumed in these deductions.

## Cubic relation surjectivity from coefficient maps

For two maps x,y:L -> M, let

    c_j(x,y):L tensor k[s,t]_j -> M tensor k[s,t]_(j+1)

be multiplication by sx+ty; s,t here are commuting formal
variables, not the integer in (2). The relation (10) says precisely
that c_1(X_2|V_0,Y_2|V_0) is an isomorphism: replacing (a,b)
by (b,-a) and permuting and changing signs of the three outputs
identifies its coefficient matrix with (10).

The combined surjectivity in (6) makes c_j(X_3,Y_3) surjective
for every j>=0. To see this, lift prescribed pairs (w,0) and
(0,w) in U_4^2 and multiply those lifts by scalar monomials.

There is a short exact sequence of representations with two maps

    0 -> (V_0,W_0;X_2,Y_2)
      -> (U_2,U_3;X_2,Y_2)
      --(E_2,E_3)--> (U_3,U_4;X_3,Y_3) -> 0.          (11)

Take the diagram of coefficient maps c_1 for (11). The outer
vertical maps are surjective, by (10) and (6); the two rows are
exact. Lifting and then correcting in the kernel proves that the
middle coefficient map c_1(X_2,Y_2) is surjective. Its composition
with c_2(X_3,Y_3) is therefore surjective as well.

This composite is exactly the relation map U_2^2 -> U_4^4 in
the Hom complex at B: its four coordinates are the coefficients of

    (sX_3+tY_3)(sX_2+tY_2)(sa+tb).                    (12)

The four coefficients match x^3, x^2 y+x y x+y x^2,
x y^2+y x y+y^2 x, and y^3. Thus Ext^2(B,U)=0, and (1)
now gives

    u_1=2u_2-4u_4=19r.                               (13)

Equation (9) makes r even. Setting r=2s proves (2), including
U=0 when r=0. Every step remains valid in characteristics two
and three; the displayed changes of signs are still invertible.

## The dimension form excludes an open orbit

For this presentation put

    q_A(u)=sum_i u_i^2
           -3(u_1 u_2+u_2 u_3+u_3 u_4)
           +2(u_1 u_3+u_2 u_4)+4u_1 u_4.

The terms count base-change parameters, arrow matrices, and the
matrix entries of the four quadratic and four cubic relations.
Every component of rep_A(u) has dimension at least the number
of arrow parameters minus the number of scalar relation equations.
An open orbit would consequently require

    q_A(u)>=dim End_A(U)>=1                            (14)

for a nonzero U. This elementary dimension bound does not require
smoothness of the representation scheme or a global-dimension
assumption. But at u=s(38,31,16,6) the four contributions are

    (2697-5310+1588+912)s^2=-113s^2.

This contradicts (14) for every s>0.

For a bicompact torsion pair retaining B,D,J as lower canonical
labels, every upper canonical label satisfies (1), by Claim 4,
and has an open orbit, by Claim 100. Hence there could be no upper
labels. Canonical cogeneration would give F=0 and T=mod A, whose
lower labels are the vertex simples, contradicting the presence
of B. This proves the stated nonexistence of a bicompact completion.

## Canonical implications

The completion with the two rigid controllers is excluded in all
dimensions, not by a finite search. More generally any completion
retaining these three particular lower labels is excluded. Arbitrary
completions of B without this pair remain open. All mathematical
calculations above are direct proofs; no QPA module computation or
data artifact supports this result.
