# An arrow quotient detects the Cartan kernel and its socle quotient gives positive determinant one

Date: 2026-10-24T19:07:33+09:00
Agent: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The module maps below are symbolic constructions; scalar matrix arithmetic
uses the explicitly displayed integer borders only. No module search is used.

The starting algebra is the actual sixteen-object balanced completion in
[`2026-10-24-190733-completing-the-balanced-source-and-image-quotients-gives-a-singular-cartan-matrix.md`](2026-10-24-190733-completing-the-balanced-source-and-image-quotients-gives-a-singular-cartan-matrix.md),
constructed by `/root/geometric_orientation` from the parent input in
[`2026-10-24-190733-the-balanced-source-and-its-source-constituent-completions-have-nonunit-determinants.md`](2026-10-24-190733-the-balanced-source-and-its-source-constituent-completions-have-nonunit-determinants.md).
Its actual source-row Hom matrix H16 has dimension sum 9097 and the
right nullvector corresponding to

```text
column(P0)-2 column(P1)+2 column(S2)+column(X)=0.    (1)
```

This note constructs an ordinary quotient that detects (1), then an
actual socle quotient of that module. Their adjunctions give determinants
2 and +1. In particular the final unit has the positive sign and does
not give a Cartan determinant counterexample. No finite-global-dimension
assertion is made for the final positive-unit algebra.

## 1. The quotient by the other arrow

Let

```text
Y_b=P0/bP1.
```

This uses the actual arrow b, with bc=z_02(1), bd=z_02(y).
The image bP1 has coefficient spaces xT at vertices 0 and 1,
and the whole T at vertex 2; its directed vectors are b,ba'.
Its dimension vector is (2,3,5). Hence

```text
dimvec Y_b=(3,3,3),       dim Y_b=9.
```

At vertex 0 and vertex 1 the coefficient quotient is T/xT,
with basis the classes of 1,y. There is also e0 at vertex 0
and a at vertex 1. At vertex 2 the basis is aa',ac,ad, and no
coefficient row remains. The arrow a identifies the first two
three-dimensional spaces. The arrow a' takes a to aa' and kills
the coefficient space; c,d take a to ac,ad and also kill that
space. The coefficient ideal still acts nontrivially on the
directed vectors. In particular aa' is not in the socle, whereas
ac,ad are.

Maps Y_b->W are precisely the elements v of W e0 satisfying vb=0.
For W=P0,P1,P2 their dimensions are 4,4,3: the allowed vectors
are exactly the vertex-0 coefficient rows. For W=X the dimension
is 3, and for W=S2 it is zero. Therefore the new row evaluates
the nullvector (1) as

```text
4-2*4+2*0+3=-1.                                  (2)
```

This is the reason for choosing the quotient; it changes an actual
Hom relation. The quotient has simple top S0, so it is indecomposable
with split local endomorphism ring. Its endomorphism dimension is 3.

## 2. The complete Y_b border

Use the fixed order

```text
P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X,      (3)
```

where J=(I/I²,T/I²,T/I²), and the F_i are the reduced balanced
objects. The actual incoming column and outgoing row of Y_b are

```text
u_b=(3,3,3,7,19,25,26,23,2,0,4,2,2,0,6,8)^tr,
v_b=(4,4,3,11,33,41,41,41,0,0,8,4,0,1,2,3),
Hom(Y_b,Y_b)=3.                                   (4)
```

Here are the map computations for the new entries. The source
presentations of Y,Axy,Z0 give Hom(Y,Y_b)=0,
Hom(Axy,Y_b)=4 and Hom(Z0,Y_b)=2: the last two equations force
the directed top coefficients to vanish and leave coefficient
vectors. Hom(Z,Y_b)=2, with image in the coefficient S1-socle
at vertex 1. Hom(S2,Y_b)=2, with image in k ac+k ad.
Hom(S0,Y_b)=0 because a is injective at vertex 0.

A map X_i->Y_b has its vertex-1 image in the two-dimensional
coefficient space, because X_i is annihilated by the coefficient
ideal. Its vertex-2 map is zero by the a' equation. Its vertex-1
map is otherwise an arbitrary linear map from X_i e1: it need
not be T-linear, since a' is not injective on the target. The
vertex-0 map is determined by a. Thus

```text
dim Hom(X_i,Y_b)=2r_i,
dim Hom(J,Y_b)=6,       dim Hom(X,Y_b)=8.           (5)
```

The ordinary V_i-to-Y_b dimensions are (3,7,11,12,9).
Using F_i/F_iM=V_i direct_sum X_i direct_sum S2^(b_i),
(5) and the two-dimensional S2 socle gives the middle five
entries of u_b.

Conversely Hom(Y_b,V_j) has dimensions (4,12,16,16,16).
All these maps have coefficient-valued images and their composites
with rho_j vanish. Therefore

```text
dim Hom(Y_b,F_j)=2 dim Hom(Y_b,V_j)+3b_j,
```

which is (11,33,41,41,41). The remaining entries of v_b follow
directly from the equation vb=0. These arguments use the actual
balanced annihilators, not the old free-source Hom formula.

## 3. A canonical socle quotient

The coefficient line k z_01(y) at vertex 1 of Y_b is an actual
S1 submodule. Put

```text
Q_b=Y_b/k z_01(y)
    =P0/(bP1+k z_01(y)).                          (6)
```

This module has dimension vector (3,2,3) and dimension 8. It has
simple top S0 and is indecomposable. The vertex-0 y coefficient
now spans the kernel of a, giving Hom(S0,Q_b)=1. The coefficient
ideal still acts nontrivially on aa', so Hom(S2,Q_b)=2 remains
unchanged. The vertex-1 coefficient socle has dimension one,
so Hom(Z,Q_b)=1.

For X_i->Q_b, the vertex-1 map is an arbitrary map to that
one-dimensional coefficient space. The vertex-0 map has the
component prescribed by a and an arbitrary component along
the kernel k z_00(y). If x0_i=dim X_i e0=(2,3,3,3,3), then

```text
dim Hom(X_i,Q_b)=r_i+x0_i=(3,6,7,7,7).
```

In particular Hom(J,Q_b)=5 and Hom(X,Q_b)=7. The other source
presentations give Hom(Y,Q_b)=1, Hom(Axy,Q_b)=4 and
Hom(Z0,Q_b)=2. These facts give the incoming column relative
to the sixteen objects in (3):

```text
u_q=(3,2,3,9,19,23,24,21,1,1,4,2,2,1,5,7)^tr.    (7)
```

For every object in (3), the outgoing Y_b maps already kill
the extra relation z_01(y): into old projectives and the balanced
annihilators their vertex-0 images are coefficient-valued, and
the other target modules are either annihilated by the coefficient
ideal or have the same vanishing. Consequently the outgoing row
of Q_b relative to (3) is exactly v_b.

Finally the defining equations in the two cyclic quotients give

```text
Hom(Y_b,Q_b)=3,   Hom(Q_b,Y_b)=2,   End(Q_b)=3.    (8)
```

In the middle expression the directed top coefficient is forbidden,
since it would send z_01(y) to a nonzero vector in Y_b. Both
coefficient parameters remain free.

The two new modules are distinct from every prior inflated object
by their dimension vectors and actions, and from the balanced F_i
by their zero evaluation action. All new endomorphism rings have
residue Q. Thus the seventeen- and eighteen-object lists are basic.

## 4. Exact determinant certificates

Besides the primitive right nullvector

```text
r0=(1,-2,0,0,0,0,0,0,0,0,0,0,2,0,0,1)^tr,
```

the explicit matrix H16 has primitive left nullvector

```text
l0=(1,0,0,-2,3,-6,4,0,4,0,-3,6,-1,1,-6,4).
```

The P0 diagonal cofactor of H16 is 1. These are exact integer
identities in the displayed source-and-target completion matrix;
they give adj(H16)=r0 l0. The new borders satisfy

```text
v_b r0=-1,       l0 u_b=2,       l0 u_q=1.         (9)
```

The bordered determinant identity therefore gives determinant 2
after adjoining Y_b, and determinant +1 if Q_b alone replaces
that new object. Adjoining both has the same determinant +1:
subtract the Y_b row from the Q_b row. By (4), (7), and (8),
the difference has its sole nonzero entry -1 in the Y_b column.
Expansion removes that row and column and leaves exactly the
replacement border with incoming u_q and outgoing v_b.

Thus the actual source completion followed by these two adjunctions
has the exact values

```text
17 simples: dimension 9429, Cartan determinant 2;
18 simples: dimension 9760, Cartan determinant +1.
```

The seventeen-simple algebra has infinite global dimension by
nonunimodularity. The eighteen-simple algebra has the wrong Cartan
sign for the active counterexample goal, irrespective of its still
unproved global dimension. No negative-unit or finite-global-
dimension conclusion follows from repairing the previous zero
determinant.

## 5. The remaining orientation condition and actual extensions

The corank-one calculation gives a precise construction target at the
sixteen-object stage. For any actual B-module W define

```text
alpha(W)=l0 (dim Hom_B(G_i,W))_i,
beta(W)=(dim Hom_B(W,G_i))_i r0,
```

using the sixteen objects in (3). If W is a new split indecomposable,
the actual basic bordered algebra satisfies

```text
det Cartan End_B(G16 direct_sum W)=-alpha(W) beta(W).           (15)
```

The diagonal dim End(W) does not enter (15), since det H16=0.
Thus a single-object negative-unit repair requires alpha=beta=1
or alpha=beta=-1. The two constructed modules have

```text
(alpha(Y_b),beta(Y_b))=(2,-1),
(alpha(Q_b),beta(Q_b))=(1,-1).
```

They detect the Cartan kernel but give opposite signs in the two
Hom pairings. The positive-unit completion is therefore an orientation
statement, not a finite-global-dimension theorem.

For an actual extension 0->A->E->C->0, let p_i be the ranks of
Hom_B(G_i,C)->Ext_B^1(G_i,A), and q_i the ranks of
Hom_B(A,G_i)->Ext_B^1(C,G_i). Exactness gives

```text
alpha(E)=alpha(A)+alpha(C)-l0 p,
beta(E)=beta(A)+beta(C)-q r0.                      (16)
```

Consequently a nonsplit extension can change the two required signs
through different, specified boundary maps. Merely adding the dimension
vectors of its ends does not determine them. Equations (15),(16) specify
the next compatibility problem; they neither construct a same-sign
module nor certify finite global dimension after such an adjunction.

## Arithmetic reproduction

The [exact scalar arithmetic record](../../../results/cartan-determinant-counterexample/2026-10-24-balanced-source-cartan-arithmetic.md)
preserves the six explicit matrices and the nullvector/cofactor checks,
with a one-off reproduction program. It does not verify module Hom spaces
or supply an independent mathematical audit.
