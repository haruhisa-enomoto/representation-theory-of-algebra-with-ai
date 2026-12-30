# The radical of P0 supplies the other positive-unit orientation

Date: 2026-10-24T19:41:42+09:00
Agent: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation is used.

Use the actual exterior R, balanced B, and sixteen-object generator G16
from the 190733 completion and repair notes. Their proved Hom formulas and
primitive nullvectors are constructing inputs, with their original provenance.
All modules in this note are ordinary right R-modules inflated to B.
Write h(A,W)=dim_Q Hom_R(A,W), and R0=rad P0.

## 1. The incoming pairing on every inflated module

For any inflated W, the balanced formula is

    Hom_B(F_i,W)=Hom_R(D_i,W),
    D_i=V_i plus X_i plus S2^(b_i).

The coefficients of the F_i in the primitive left kernel are
(-2,3,-6,4,0). The actual constituent lists give the virtual sums

    -2V1+3V2-6V3+4V4=-P1-Y+3Axy-6Z0,
    -2X1+3X2-6X3+4X4=-S0-2Z+3J-2X,
    -2b1+3b2-6b3+4b4=1.

Adding the remaining primitive-left-kernel terms proves, for every W,

    alpha(W)=h(P0,W)-h(P1,W)-h(Y,W)
             +2h(Z,W)-3h(J,W)+2h(X,W).                 (1)

The actual short exact sequence 0->P1 --a--> P0->Y->0 also gives

    alpha(W)=-dim Ext_R^1(Y,W)+2h(Z,W)-3h(J,W)+2h(X,W). (2)

Here both P0 and P1 are projective, so the Hom cokernel is exactly Ext^1,
not merely a subspace of it. These formulas simplify the same G16 pairing;
they do not replace its construction or assert any sign inequality.

## 2. Maps out of R0

The actual cover (a,b):P1^2->R0 has kernel J1 plus S2^2. If p,q in W e1
are the images of a,b, its kernel equations are

    q j=p(xj) for every coefficient j in J1,
    q c=p z_12(1),
    q d=p z_12(y).                                  (3)

These follow from the coefficient graph (-xj,j), and the two simple
kernel generators (-z_12(1),c), (-z_12(y),d). The source cocycle is
bc=z_02(1), bd=z_02(y); right c,d on coefficient rows multiply by x,y.

For W=P0 write p=lambda a+mu b+t, q=lambda' a+mu' b+t', with t,t' in T.
The coefficient equations give lambda'=0 and mu'=lambda. The last two
equations give t'x=mu x and t'y=mu xy. In the exterior algebra these
force mu=0 and t'=zeta xy. Therefore all maps are precisely

    p=lambda a+t,       q=lambda b+zeta xy,

and h(R0,P0)=6. For W=P1 the coefficient equations force both directed
coefficients to vanish, and then p=t, q=zeta xy, giving h(R0,P1)=5.
For W=X the same p=t, q=zeta xy give h(R0,X)=5. Since the top of R0
is S1^2, h(R0,S2)=0. Consequently

    beta(R0)=6-2*5+2*0+5=1.                         (4)

Every map R0->P0 just displayed has image in R0. Hence End_R(R0) has
dimension six. On the top S1^2 its action is the scalar lambda times the
identity. The kernel of this top action is a nilpotent ideal: products
of n such maps take R0 into R0(rad R)^n. The identity has lambda=1.
Thus End_R(R0) is local with residue Q, and R0 is split indecomposable.

## 3. The incoming pairing and the determinant

The dimension vector of R0 is (4,6,8). The a map at vertex 0 is
injective, so h(Y,R0)=0. A Z-map is determined by a coefficient-row
vector at vertex 1 annihilated by x and y, hence h(Z,R0)=1. The known
J and X maps to P0 have coefficient-row image and therefore all land
in R0; they have dimensions three and four. Formula (1) gives

    alpha(R0)=4-6+2-3*3+2*4=-1.                     (5)

The dimension vector (4,6,8) distinguishes R0 from the inflated G16
summands; its zero evaluation action distinguishes it from every F_i.
It is a new split indecomposable. The exact border formula now proves

    det Cartan End_B(G16 plus R0)=-(-1)*1=+1.        (6)

Thus the natural radical extension supplies the opposite pairing to
Q_b, but still supplies positive determinant one. No global-dimension
statement is claimed for this adjunction. The same-sign unit construction
remains open, and (1)--(2) make it a question about specified Hom and Ext
defects for any further inflated extension.

## 4. The outgoing pairing is a difference of two lifting defects

There are actual exact sequences

    0->R0->P0 plus X --q--> J1->0,
    0->J1 plus S2^2->P1^2 --p--> R0->0,             (7)

where q=(u,inclusion), u(e0)=z_10(1), and p=(a,b). For the first
sequence, J1/X=S0 and u induces the projective cover P0->S0. The
kernel is the graph v |-> (v,-u(v)), v in R0, because u(R0) lies
in X. This proves the exactness needed here without any approximation
claim. The second sequence is the cover used in (3).

For any B-module W, put

    d_J(W)=dim coker[Hom_B(W,P0 plus X)->Hom_B(W,J1)],
    d_R(W)=dim coker[Hom_B(W,P1^2)->Hom_B(W,R0)].

Applying Hom_B(W,-) to (7) and subtracting the two dimension equations
gives the exact identity

    beta(W)=d_R(W)-d_J(W).                          (8)

This holds for arbitrary W, not only inflated or indecomposable modules.
It expresses the outgoing nullvector pairing as the difference between
two specified lifting failures. In particular beta=1 requires one more
independent failure at p than at q; beta=-1 requires the reverse.

All targets defining beta are inflated. Thus every such map factors
uniquely through W/WM, and

    beta(W)=beta(W/WM).                             (9)

This gives a controlled operation beyond inflated extensions: keep the
quotient W/WM fixed while changing the actual M-action and therefore
the incoming pairing. Neither (8) nor (9) asserts that the desired
change can be achieved, or that it removes the homological return.
