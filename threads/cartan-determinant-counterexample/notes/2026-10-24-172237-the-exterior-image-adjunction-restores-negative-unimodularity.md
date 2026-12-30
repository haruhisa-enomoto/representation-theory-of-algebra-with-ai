# The exterior image adjunction has Cartan determinant minus one

Date: 2026-10-24T17:22:37+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module-family search is used. The resulting algebra is
basic with nine simples, dimension 8118, and Cartan determinant -1.
Its global dimension is not determined by this note.

The parent selected the actual image Z=rad(P0/aP1) and supplied the
bordered Schur calculation. The five-object relative family and its
basicness, Hom matrix, dimension, and determinant are the constructing
input of `/root/graded_realization` in
[`2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md`](2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md).
The coefficient action is the input of `/root/field_reductions` in
[`2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md`](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md).
The quotient modules and faithful evaluation images are proved in
[`2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md`](2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md).
This note constructs the new Hom spaces and the actual image factorizations,
and records the exact enlarged endomorphism algebra.

## 1. Source, conventions, and the image module

Use right modules over the ordinary source R=R_(T,y), where

```text
k=Q,  T=k<x,y>/(x^2,y^2,xy+yx),  I=rad T,  z=xy.
```

The source arrows are a,b:0->1 and a',c,d:1->2, with returns
bc=z_02(1) and bd=z_02(y). The notation z_ij(r) means the coefficient
vector r in the (i,j) block; its subscript distinguishes it from z=xy.

Let S be the nine-dimensional coefficient algebra in the action note,
and use exactly the right coefficient modules

```text
Z_1=S/J, Z_2=S/J^2, Z_3=S/J^3, Z_4=S, Z_5=T,
n=(1,3,7,9,4),  r=(1,3,4,4,4).
```

Here J=rad S. Let B be the relative square-zero evaluation algebra,
and E_i the five actual B-modules. Its evaluation ideal is denoted M.
The supplied actual image and annihilator formulas are

```text
E_i/E_iM=X_i direct_sum P1^(n_i),
ann_M E_i=U_i direct_sum K1^(n_i),  K1=rad P1.
```

Put Y=P0/aP1. It has basis e0, bar b, bar ba' and its radical is

```text
Z=k bar b direct_sum k bar ba'.
```

Thus Z has dimension vector (0,1,1), a' acts as the identity, and every
other radical action is zero. Regard Z as an inflated B-module.

Every map X_i->Y has image in Z. Indeed the b arrow in Y sends its
vertex-0 basis to bar b, while b is zero in X_i. Commutation with b
forces the map at vertex 0 to vanish. The remaining map is the
augmentation functional at vertices 1 and 2, followed by the inclusion
of Z in Y. It is nonzero for every i and is unique up to scalar.

## 2. Actual Hom bases involving ordinary targets

Old projectivity gives

```text
dim Hom_B((P0,P1,P2),Z)=(0,1,1).
```

The nonzero maps are the projective maps determined by e1->bar b and
e2->bar ba', respectively.

A map from Z to an ordinary target is determined by the image of bar b
at vertex 1. This vector must be killed by the coefficient ideal of R
and by c,d. Its image under a' is then the prescribed image of bar ba'.

In P0 a possible directed part of this vector is alpha a+beta b.
Multiplying by coefficient vectors z_10(q), q in T, gives in the
coefficient row

```text
z_00(alpha q+beta xq).
```

It can vanish for every q only when alpha=beta=0, since 1,x are
independent. Coefficient vectors in the candidate image do not contribute
to this test because the coefficient ideal squares to zero. In P1 the
directed e1 component is similarly excluded. At vertex 1 of P2 there
are only coefficient vectors. In all three cases the remaining vector
is z_j1(q), and the c,d conditions say qx=qy=0. In the exterior algebra
their common annihilator is exactly kz. Consequently

```text
dim Hom_B(Z,(P0,P1,P2))=(1,1,1).
```

A basis map into P_j is

```text
bar b |-> z_j1(z),   bar ba' |-> z_j2(z).
```

The P1 map has image in K1, giving dim Hom_R(Z,K1)=1. The P2 map
has image in X=rad P2; denote this actual inclusion by i:Z->X.

The ordinary quotient targets used in U_i are

```text
Z0=P0/(k ac direct_sum k ad),
Axy=(P0_x direct_sum P0_y)/span{xac,yac+xad,yad}.
```

The subspaces removed here are directed S2 subspaces at vertex 2. They
are disjoint from all coefficient rows. The preceding multiplication
test therefore still excludes the a,b components in every P0 coordinate.
In particular killing ac and ad does not make a into a possible image:
its multiplication by the coefficient ideal remains nonzero. Only the
coefficient-socle vectors survive, giving actual bases and dimensions

```text
Hom_R(Z,Z0):  bar b |-> z_01(z),             dimension 1;
Hom_R(Z,Axy): the same map in each copy,     dimension 2;
Hom_R(Z,Y):   the inclusion rad Y -> Y,      dimension 1.
```

No additional linear combination across the two copies of Axy is
possible: the coefficient-row test is separate in its two coordinates,
and the quotient relations do not identify coefficient vectors.

## 3. Maps between Z and the five evaluation modules

The actual U_i decompositions are

```text
U1=P1 direct_sum Y^2 direct_sum P2,
U2=P1 direct_sum Axy direct_sum Y direct_sum P2^3,
U3=P1 direct_sum P0^2 direct_sum Z0 direct_sum P2^3,
U4=P1 direct_sum P0^3 direct_sum P2^3,
U5=P1 direct_sum Axy direct_sum Z0 direct_sum P2^3.
```

Section 2 gives

```text
dim Hom_R(Z,U_i)=(4,7,7,7,7).
```

Since Z is inflated, a B-map Z->E_i lands precisely in ann_M E_i.
Thus the complete outgoing Hom row to these modules is

```text
dim Hom_B(Z,E_i)=(4,7,7,7,7)+n=(5,10,14,16,11).
```

The actual basis consists of the maps into the displayed summands of
U_i from Section 2, together with the coefficient-socle map into each
of the n_i copies of K1 in the V part.

In the other direction, every B-map E_i->Z kills E_iM and therefore
factors through X_i direct_sum P1^(n_i). A map X_i->Z is zero at
vertex 0. Since a' is the identity, its vertex-1 and vertex-2 maps
are the same functional. The equations for c,d say that functional
kills the right ideal (x,y), so it is a scalar multiple of augmentation.
The equation for a is then automatically satisfied. Hence

```text
dim Hom_R(X_i,Z)=1,
dim Hom_B(E_i,Z)=1+n_i=(2,4,8,10,5).
```

Write delta_i:E_i->X_i->Z for the map that is augmentation at the
two indicated vertices and zero on the P1 copies. The other n_i maps
are the projective covers P1->Z on those copies. For each Y summand
of U_j, the inclusion j_Y:Z->Y->U_j->E_j is B-linear. The composite
j_Y delta_i is exactly the unique map X_i->Y in that copy. Therefore
the new object factors the specified zero-intertwiner image maps through
their actual image, rather than merely altering a numerical Hom count.

## 4. The enlarged list is basic

One has End_B(Z)=k, since a' identifies its two one-dimensional spaces.
Thus Z is split indecomposable. It is not an old P_j, all of which have
dimension at least 12. It is not an E_i, because the evaluation ideal
acts trivially on Z and nontrivially on every E_i, as certified by the
faithful evaluation direction in the quotient note.

The original eight objects were already proved distinct split
indecomposables in the full-family note. Adding Z does not change
their endomorphism rings or their isomorphism classes. Therefore

```text
Gplus=P0 direct_sum P1 direct_sum P2
      direct_sum E1 direct_sum E2 direct_sum E3
      direct_sum E4 direct_sum E5 direct_sum Z
```

is a basic nine-object list. End_B(Gplus), with multiplication given by
composition of the actual maps just specified and the original Hom
maps, is the ordinary finite-dimensional algebra considered below.

## 5. Exact Cartan matrix, determinant, and dimension

Use the source-row Hom convention H_ab=dim Hom_B(G_a,G_b). Its transpose
is the other usual Cartan convention; the determinant is unchanged.
Let H be the exact eight-object matrix in the full-family note, with
order P0,P1,P2,E1,E2,E3,E4,E5. The actual enlarged matrix is

```text
Hplus=[[H, n_Z],
       [d_Z, 1]],
n_Z=(0,1,1,2,4,8,10,5)^tr,
d_Z=(1,1,1,5,10,14,16,11).
```

This block description, together with the displayed exact H in the
cited note, specifies every entry without a new presentation choice.
The old R block and the old-to-new columns are

```text
H_R=[[5,4,3],[6,5,4],[8,7,5]],   det H_R=-1,
A_1=(13,15,21),  A_2=(36,42,57),  A_3=(56,63,93),
A_4=(64,71,109), A_5=(44,51,69).
```

The supplied five-by-five Schur matrix after eliminating H_R is

```text
C=[[4, 6,11,12, 5],
   [6,13,27,33,15],
   [7,16,35,44,20],
   [7,16,35,45,20],
   [7,16,34,42,20]],   det C=15.
```

The old inverse identities are

```text
(1,1,1) H_R^(-1)=(-1,1,0),
B_i H_R^(-1)=(-r_i,n_i+r_i,0).
```

Consequently eliminating the old R block from Hplus yields

```text
[[C,b],
 [c,0]],
b=(0,-2,-3,-3,-3)^tr=1-r,
c=(3,4,7,9,4).
```

The last diagonal is 1-(-1,1,0)(0,1,1)^tr=0. The outgoing row c is
d_(Z,E_i)+(A_i0-A_i1), giving exactly the displayed entries.
An integer certificate for the remaining elimination is

```text
C(5,0,0,0,-4)^tr=15b.
```

Therefore c C^(-1)b=(15-16)/15=-1/15. The final Schur scalar is
1/15, and the actual integral Cartan determinant is

```text
det Hplus=(-1) * 15 * (1/15)=-1.
```

The eight-object algebra has dimension 8027. The incoming column sums
to 31 and the outgoing row to 59. Thus

```text
dim_k End_B(Gplus)=8027+31+59+1=8118.
```

The original coefficient-family divisor does not apply after this
adjunction: its new object is the inflated image Z, and its row and
column are the separately constructed maps above. A negative unit
Cartan determinant is only the determinant requirement for the active
counterexample goal. No assertion of finite global dimension, looplessness,
or completion of that goal is made here.
