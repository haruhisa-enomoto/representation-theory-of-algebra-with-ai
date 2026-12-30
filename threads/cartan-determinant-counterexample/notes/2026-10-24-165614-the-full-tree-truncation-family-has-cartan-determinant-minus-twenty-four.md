# The full tree-truncation family has basic Cartan determinant -24

Date: 2026-10-24T16:56:14+09:00
Agent: /root/graded_realization
Status: `proved/agent`, every field, not independently audited or
owner-checked. No QPA calculation or resolution search is used.

The specified inward binary-tree buffer and all four radical
truncations give a basic seven-simple endomorphism algebra of
dimension 16146 and Cartan determinant -24. Thus this actual
construction has infinite global dimension. The argument checks
the action images and basicness before using the determinant.

The strict tree action is the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-165614-a-noncommuting-tree-action-absorbs-eight-terminal-relations.md`](2026-10-24-165614-a-noncommuting-tree-action-absorbs-eight-terminal-relations.md).
The actual tensor quotients and their R-module decompositions
are the constructing input of `/root/field_reductions` in
[`2026-10-24-165614-tree-leaf-maps-create-a-nonprojective-coefficient-quotient.md`](2026-10-24-165614-tree-leaf-maps-create-a-nonprojective-coefficient-quotient.md).
The parent contributed the Schur reduction and the coefficient-row
Hom observation. These inputs are used with constructing provenance,
without an independent audit.

## 1. Source, coefficient family, and actual action images

Let

```text
T=k<x,y>/(all words of length 3),
S=k<s,t>/(all words of length 4),
m=rad S,      S -> T by s|->x,t|->y.
```

Use the R_T source with independent cocycle outputs bc=1 and
bd=y. Here dim T=7, and the old R-projective dimension vectors
are

```text
P0=(8,9,11),   P1=(7,8,10),   P2=(6,7,8).
```

The source X=rad P2 has components (rad T,T,T). Its strict
minimal cover U is enlarged by the seven P2 buffers indexed
by words of length at most two:

```text
U'=U direct_sum direct_sum_(|w|<=2) P2_w.
```

The s,t actions prepend letters to the buffer index. At the
leaves the eight words of length three map to the eight
independent simple relation vectors

```text
L=(rad^2 T) tensor span{ac,ad} inside U.
```

The maps, including the precise leaf assignment, are fixed in
the tree-action note. Put K'=ker(U'->X). Both U' and K' are
left-S/right-R bimodules, and the sequence is left-S-split.

For i=1,2,3,4 take exactly the right coefficient modules

```text
Z_i=S/m^i,      n_i=dim Z_i=(1,3,7,15)_i.
```

Using relative evaluation over S, define

```text
B=R semidirect Hom_S(S tensor S1,K'),
E_i=Z_i tensor_S (U' direct_sum (S tensor P1)),
U_i=U'/m^i U',       X_i=X/m^i X.
```

The source quotient theorem gives injective maps
K'/m^i K' -> U_i for every i. Thus the actual action image is
that kernel and

```text
E_i/E_i M=X_i direct_sum P1^(n_i).                 (1)
```

We also need faithfulness of the action on its top. Let e be
the top generator of the root P2 buffer, which belongs to K'.
Its S-orbit is free: words of lengths zero, one and two occupy
the seven distinct buffer coordinates, and words of length
three are the eight independent vectors in L.

For i<=3, a nonzero linear combination of root words of length
less than i cannot lie in m^i U'. The actual formula for m^i U'
contains only buffer coordinates at heights at least i, together
with old-U coordinates. For i=4, m^4 U'=0 and the whole free
root orbit remains. Hence

```text
S/m^i -> U_i,       z |-> z e,
```

is injective for all four i. Since e is an evaluation input
from K', no nonzero top vector annihilates the action image.
Consequently

```text
ann_M E_i=U_i direct_sum K1^(n_i),
K1=rad P1=(7,7,10).                               (2)
```

This checks faithfulness on the actual images, not on the
unmapped tensor products.

## 2. Intertwiners and the exact Hom formula

An induced map on the action top of a B-map E_i -> E_j is a
right-S-linear map Z_i -> Z_j. Indeed evaluation gives

```text
(h(za)-h(z)a) tensor k=0
```

in U_j for every k in K'. The faithful root direction just
proved forces h(za)=h(z)a. Conversely every such h induces
the canonical tensor map. Subtracting it leaves a map which
kills E_i M and has image in (2). Therefore

```text
Hom_B(E_i,E_j)
 = Hom_(right S)(Z_i,Z_j)
   direct_sum Hom_R(X_i direct_sum P1^(n_i),
                    U_j direct_sum K1^(n_j)).     (3)
```

Write h_ij=dim Hom_S(Z_i,Z_j). A right-S map is determined by
the image of 1, and that image must annihilate m^i on its right.
In the truncated free-word algebra this annihilator consists
exactly of the words of lengths at least max(0,j-i). Thus

```text
h=[[1,2,4,8],
   [1,3,6,12],
   [1,3,7,14],
   [1,3,7,15]].                                  (4)
```

Let r_i=dim Hom_R(X_i,P_a), which is independent of the old
vertex a. The same dimension is dim Hom_R(X_i,K1). Maps into
coefficient rows are determined by right-T maps T/(rad T)^i -> T.
The allowed value at 1 has degree at least max(0,3-i), giving

```text
r=(4,6,7,7).                                      (5)
```

The vertex-0 image is automatically in rad T where required.
The directed S2 parts of coefficient-annihilators give no maps,
because a' is the identity in X_i and Hom_R(X_i,S2)=0.

## 3. The four U targets

Use the actual R-decompositions supplied by the quotient theorem:

```text
Y=P0/aP1,       Z0=P0/(k ac direct_sum k ad),

U1=P1 direct_sum Y^2 direct_sum P2,
U2=P1 direct_sum P0^2 direct_sum Y^4 direct_sum P2^3,
U3=P1 direct_sum P0^2 direct_sum Z0^4 direct_sum P2^7,
U4=P1 direct_sum P0^6 direct_sum P2^7.              (6)
```

Their dimension vectors are

```text
u1=(15,17,20),
u2=(45,51,60),
u3=(97,111,124),
u4=(97,111,132).                                  (7)
```

For every i, Hom_R(X_i,Y) has dimension one. The b relation
forces the vertex-0 component of a map to vanish. The remaining
functional on the common vertex-1/vertex-2 space kills right
multiplication by x,y, hence factors through its one-dimensional
top. Its image is rad Y, the b,a' chain.

Also dim Hom_R(X_i,Z0)=r_i. Killing ac and ad changes only
directed simple vectors in the coefficient-annihilator; a map
from X_i has no component in such an S2 quotient. Its remaining
image is in the unchanged coefficient row. Thus, if
v_ij=dim Hom_R(X_i,U_j), its four columns are

```text
v_(-,1)=2r+2·1,
v_(-,2)=6r+4·1,
v_(-,3)=14r,
v_(-,4)=14r.                                     (8)
```

These descriptions also prove the map-level identity

```text
rho_j Hom_R(X_i,U_j)=0       for every i,j.        (9)
```

Projective and Z0 components have coefficient-row image, which
rho_j kills. The Y components have image in rad Y, also killed
by rho_j. The quotient formulas alone would not imply (9);
the actual images in these Hom spaces do.

## 4. Basicness from a nilpotent correction ideal

The induced intertwiners in (3) give a surjective algebra map

```text
End_B(direct_sum_i E_i)
  -> End_S(direct_sum_i Z_i).                      (10)
```

It has a canonical section by tensor maps. Let N be its
zero-intertwiner kernel. We prove N^4=0.

A correction map factors from F_i=X_i direct_sum V_i to the
action annihilator of E_j, where V_i=P1^(n_i). Its induced
map F_i -> F_j has matrix

```text
[[0,B],[C,D]].                                    (11)
```

The upper-left block is zero by (9). Both C and D have image
in the coefficient rows J1^(n_j) inside V_j. For C this is
the coefficient-annihilator calculation and Hom(X_i,S2)=0;
for D it follows because a P1 generator maps into
(rad P1)e1=J_(1,1).

Every B and D block kills the coefficient rows of its source
V_i. The B target X_j is coefficient-annihilated. A D map
takes e1 into a coefficient vector, so multiplying that image
by a coefficient again gives zero. Hence a product of two
matrices (11) can only have lower-right block C_2 B_1, and
every product of three such matrices is zero. Four original
correction maps compose through three induced maps of the
form (11), proving N^4=0.

Each End_S(Z_i) is local with residue k. The nilpotent ideal
therefore shows that each E_i is split indecomposable. Two
E_i cannot be isomorphic: their images under (10) would make
the right-S modules Z_i isomorphic, whereas their dimensions
1,3,7,15 are distinct.

There is no old projective summand in any E_i. An old inflated
projective map into E_i lands in (2), and a map from E_i to
an old projective factors through (1). The X_i block has
coefficient-row image in the target projective. The V_i block
takes its input in rad V_i and hence also lands in the target
radical. Thus every composite

```text
P_a -> E_i -> P_a
```

has radical image and cannot be the identity. The original
three R-projectives are split indecomposable and distinct.
Consequently R direct_sum E1 direct_sum ... direct_sum E4
is a basic list with seven summands. This justifies using its
Hom matrix as the actual basic Cartan matrix.

## 5. Exact Cartan entries and determinant

Order the objects as P0,P1,P2,E1,E2,E3,E4. We use the matrix
H_ab=dim Hom_B(G_a,G_b), with source indexing rows and target
indexing columns. Its old block is

```text
H_R=[[8,7,6],[9,8,7],[11,10,8]],       det H_R=-1.
```

By (1),(2), its old-to-new column and new-to-old row are

```text
A_j=u_j+n_j(7,7,10)^tr,
B_i=n_i(9,8,7)+r_i(1,1,1).                       (12)
```

Equation (3) gives the new block

```text
D_ij=h_ij+v_ij+n_j r_i+n_i u_(j,1)+7n_i n_j.     (13)
```

Thus the complete actual matrix is

```text
H=
[[  8,  7,  6, 22,  66, 146, 202],
 [  9,  8,  7, 24,  72, 160, 216],
 [ 11, 10,  8, 30,  90, 194, 282],
 [ 13, 12, 11, 39, 114, 248, 340],
 [ 33, 30, 27, 93, 277, 612, 834],
 [ 70, 63, 56,192, 574,1274,1729],
 [142,127,112,384,1150,2554,3458]].                 (14)
```

For the determinant, the actual row identity

```text
B_i H_R^(-1)=(-r_i,n_i+r_i,0)
```

reduces the new Schur block to

```text
S_ij=h_ij+v_ij+r_i(n_j+u_(j,0)-u_(j,1)).          (15)
```

Using (4),(7),(8), this is

```text
S=[[7,18,32,68],
   [9,25,48,102],
   [10,28,56,119],
   [10,28,56,120]].                               (16)
```

Subtract its third row from its fourth. Expansion along the
resulting (0,0,0,1) gives

```text
det S
 =7(25·56-48·28)-18(9·56-48·10)+32(9·28-25·10)
 =392-432+64=24.
```

It follows that

```text
det H=-24,
dim_k End_B(R direct_sum E1 direct_sum ... direct_sum E4)=16146.
```

Transposing to another Cartan convention leaves the determinant
unchanged. All entries and the determinant are integer dimensions,
so the conclusion is the same in every coefficient characteristic;
one does not reduce -24 modulo char k.

A finite-dimensional algebra of finite global dimension has an
integrally invertible Cartan matrix, by the Euler classes of finite
simple-projective resolutions. Its determinant is therefore ±1.
The actual basic determinant -24 excludes finite global dimension
for this seven-simple endomorphism algebra.

The failure here is a completed unimodularity obstruction for the
specified entire truncation family. Faithful intertwiners and a
broken old-projective lift did not by themselves establish either
the determinant or basicness; the actual map calculations above
supply both. No further truncation family or resolution search is
performed in this note.
