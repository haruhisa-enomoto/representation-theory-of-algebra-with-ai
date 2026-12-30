# Evaluation from the coefficient-row extension W

Date: 2026-10-24T17:38:39+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation or module-family search is used.

The parent proposed the nonprojective source W=ka' direct_sum J1 with
quotient S2, and supplied provisional Hom and determinant counts. This
note derives those counts from actual maps, including maps into the two
nonprojective quotient targets Axy and Z0. The resulting basic
nine-object endomorphism algebra has dimension 8670 and Cartan determinant
+211. Thus this specified source fails the integral-unit requirement.

The exterior R,S,U',K' and the five coefficient modules are unchanged
from [2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md) and
[2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md](2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md).
The original single-projective-source Hom matrix is the constructing
input of `/root/graded_realization` in
[2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md](2026-10-24-172237-the-exterior-hom-matrix-and-a-regular-quotient-cartan-divisor.md).
The inflated image Z and its exact maps are in
[2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md](2026-10-24-172237-the-exterior-image-adjunction-restores-negative-unimodularity.md).
The nonlifting of W->S2 through P2 and the corresponding new cover
construction are the separate work of `/root/field_reductions`.

## 1. The actual nonprojective source

All modules are right modules over R=R_(T,y), where

```text
k=Q, T=k<x,y>/(x^2,y^2,xy+yx), I=rad T, z=xy,
bc=z_02(1), bd=z_02(y).
```

Let J1=(T,T,T) be the coefficient row in P1. Its coefficient-ideal
action is zero, a and a' act as identity transports, b acts by zero,
and c,d act by right multiplication by x,y. Put

```text
W=k a' direct_sum J1 inside P1,
eta:W->S2,   eta(a')=1, eta(J1)=0.
```

The displayed vector space is an actual R-submodule. The element a'
multiplies coefficient vectors z_2j(q) to z_1j(q), with q in I if
j=0 and q in T otherwise. In particular W has dimension vector
(4,4,5), dimension 13, and the sequence

```text
0 -> J1 -> W -> S2 -> 0                            (1)
```

is exact. The vector u=z_10(1), together with a', generates W, and
u a=a' z_21(1).

Use the fixed coefficient cover S and source kernel K'. The new
evaluation data are

```text
D=S tensor_k S2,
V=S tensor_k W,
M=Hom_S(D,K'),
B=R semidirect M.
```

Evaluation uses eta to map V to D and takes values in the same K'
inside U'. For the five coefficient modules Z_i of dimensions
n=(1,3,7,9,4), set E_i=Z_i tensor_S(U' direct_sum V). The faithful
cyclic direction in K' from the quotient note gives the actual formulas

```text
ann_M E_i=U_i direct_sum J1^(n_i),
E_i/E_iM=X_i direct_sum W^(n_i).                   (2)
```

Here X_i=Z_i tensor_S X and U_i=Z_i tensor_S U'.

## 2. Maps from W to the actual quotient targets

A map out of W is determined by the image p of a' at vertex 2 and
its compatible restriction on J1. The following descriptions give
actual maps, rather than just composition-factor counts.

In P0 a vertex-2 vector has the form

```text
p=lambda aa'+mu ac+nu ad+kappa ba'+z_02(q).
```

Its coefficient products are those of lambda+kappa x. Thus it determines
the unique map W->P0 whose restriction on J1 is

```text
z_1j(r) |-> z_0j((lambda+kappa x)r).
```

Every vertex-2 vector is allowed, giving dimension 8. In P1 the analogous
formula uses

```text
p=lambda a'+mu c+nu d+z_12(q),
z_1j(r) |-> lambda z_1j(r),
```

so every vertex-2 vector is again allowed and the Hom dimension is 7.

For P2, a possible image is p=lambda e2+z_22(q). Compatibility with
u a=a' z_21(1) requires the vertex-0 image of u to have augmentation
lambda. But P2 e0=I consists entirely of augmentation-zero coefficients.
Therefore lambda=0. Every remaining coefficient vector gives a map
that kills J1 and factors eta, so the Hom dimension is 4. Consequently

```text
w=dim Hom_R(W,(P0,P1,P2))=(8,7,4),
w H_R^(-1)=(2,-3,2),                              (3)
```

where H_R is the old source-row Hom matrix.

Now consider the ordinary quotients

```text
Y=P0/aP1,
Z0=P0/(k ac direct_sum k ad),
Axy=(P0_x direct_sum P0_y)/span{xac,yac+xad,yad}.
```

A map W->Y kills J1 and is the unique map S2->Y on the socle; hence
Hom_R(W,Y) has dimension 1. In Z0 the formulas for P0 still apply,
but the two terminal simple coordinates ac,ad have been removed.
Every vertex-2 class remains allowed, giving dimension 6. In Axy
the two coordinate formulas for P0 also remain valid: the three
relations removed are directed S2 vectors and have zero coefficient
products. They change neither of the two restriction maps on J1.
Every vertex-2 class is allowed and gives dimension 16-3=13. Thus

```text
dim Hom_R(W,Y)=1,
dim Hom_R(W,Z0)=6,
dim Hom_R(W,Axy)=13.                              (4)
```

The maps are unique once p is specified. Indeed the image of J1 at
vertices 1,2 is determined by multiplying p with z_21(r),z_22(r).
At vertex 0 the coefficient transport by a is injective on each
coefficient row in these targets; in Y there is no nonzero map from
J1 at all. Thus no additional undetected restriction map can occur.

Using the actual U_i decompositions gives

```text
omega_j=dim Hom_R(W,U_j)=(13,33,41,43,38).          (5)
```

Equivalently, the image of a' can be any vertex-2 vector of U_j except
the top of each actual P2 buffer summand. There is one such excluded
direction in U1 and three in each other U_j. Their vertex-2 dimensions
are 14,36,44,46,41, which gives precisely (5).

The additional source maps needed below are

```text
Hom_R(W,J1)=Hom_R(S2,J1), dimension 4,
Hom_R(X_i,W)=Hom_R(X_i,J1), dimension r_i,
r=(1,3,4,4,4),
End_R(W)=k direct_sum Hom_R(S2,J1), dimension 5.   (6)
```

For the first statement, the image of a' in J1 has zero coefficient
products, forcing a map W->J1 to kill J1. For the second, X_i is
annihilated by the coefficient ideal, whereas a' is not. Thus its
image cannot have an a' component. In the endomorphism ring of W,
the scalar a' component acts by the same scalar on J1; the remaining
four maps kill J1 and factor eta. Their products are zero. In
particular End_R(W) is local with square-zero radical and residue k.

## 3. Shared Hom formula and basicness

The same faithful evaluation argument as for a single projective source
gives one coefficient intertwiner and the exact decomposition

```text
Hom_B(E_i,E_j)
 = Hom_S(Z_i,Z_j)
   direct_sum Hom_R(X_i direct_sum W^(n_i),
                    U_j direct_sum J1^(n_j)).     (7)
```

This assertion does not use projectivity of W. Commutation with evaluation
at the faithful vector w in K' first determines the coefficient map;
evaluation at aw for a in S forces right-S linearity. Subtracting the
canonical tensor map leaves exactly a map from the quotient in (2) to
the annihilator in (2).

The correction ideal in (7) has fourth power zero. On the quotients
X_i direct_sum W^(n_i), an induced correction has matrix

```text
[[0,B],
 [C,D]].
```

The upper-left entry is zero by rho_j Hom_R(X_i,U_j)=0 from the actual
quotient-target proof. Both C and D have image in the J1 submodule
of the W summands. The actual block B is rho_j composed with a map
W->U_j. The explicit maps in Section 2 show that the restriction of
such a map to J1 has coefficient-row image in every P0, P1, P2,
Axy, or Z0 summand, and is zero in every Y summand. The map rho_j
kills these coefficient-row images. Thus B kills J1. This is a statement
about maps that factor through U_j; an arbitrary map W->X_j can have
an additional image in the vertex-0 kernel of the truncated a map.
Every map W->J1 also kills J1 by (6), so D kills J1. Products of three
induced correction matrices vanish, and products of four original
corrections vanish.

The quotient by that nilpotent ideal is End_S(direct_sum_i Z_i), whose
five cyclic objects have local endomorphism rings with residue k and
are pairwise nonisomorphic. Therefore the five E_i are split
indecomposable and pairwise nonisomorphic. No old P_a is a summand:
in a composite P_a->E_i->P_a the U contribution factors through an
X_i map with coefficient-row image; the W contribution comes from
J1 and also has coefficient-row image in P_a. Such a composite is
radical and cannot be an identity.

The inflated Z=rad Y is split indecomposable with End_R(Z)=k and is
distinct from every E_i because the latter have nonzero evaluation
action. Thus R direct_sum E1 direct_sum ... direct_sum E5 direct_sum Z
is an actual basic nine-object list.

## 4. The rank-one Schur change

Use source-row Hom matrices. Let A_j,B_i,D_ij denote the old-to-new,
new-to-old, and new-to-new blocks for the original source V=S tensor P1.
The new source replaces its kernel K1=(4,4,7) by J1=(4,4,4), and
its outgoing projective row (6,5,4) by w=(8,7,4). Consequently

```text
A'_j=u_j+n_j(4,4,4)^tr,
B'_i=r_i(1,1,1)+n_i(8,7,4),
D'_ij=h_ij+v_ij+r_i n_j+n_i omega_j+4n_i n_j.      (8)
```

Here h_ij=dim Hom_S(Z_i,Z_j) and v_ij=dim Hom_R(X_i,U_j) are unchanged
actual source counts. The old R block is

```text
H_R=[[5,4,3],[6,5,4],[8,7,5]],   det H_R=-1.
```

One has

```text
B'_i H_R^(-1)=(2n_i-r_i, r_i-3n_i, 2n_i).
```

Eliminating the old R block in (8) gives exactly

```text
C'=C+n alpha,
n=(1,3,7,9,4)^tr,
alpha=(0,3,2,0,5),                               (9)
```

where

```text
alpha_j=omega_j-(2u_(j,0)-3u_(j,1)+2u_(j,2)),
C=[[4, 6,11,12, 5],
   [6,13,27,33,15],
   [7,16,35,44,20],
   [7,16,35,45,20],
   [7,16,34,42,20]],   det C=15.
```

Thus the correction is caused by the actual maps W->U_j, whose quotient
counts were established in Section 2. It is not an assumed numerical
modification of the old coefficient family.

For reference, an exact rational solve is

```text
C^(-1)n=(10/3,-4,-1,2,-4/15)^tr,
alpha C^(-1)n=-46/3.
```

The five-object Schur determinant is therefore -215, and the actual
eight-object Cartan determinant before image adjunction is +215.

## 5. The actual image-Z border

One has Hom_R(W,Z)=k, factoring eta through the socle inclusion S2->Z,
and Hom_R(Z,J1)=k, given by the coefficient-socle vector xy. Therefore
the direct image border entries are unchanged from the single-projective
source:

```text
Hom_B(E_i,Z)=1+n_i=(2,4,8,10,5),
Hom_B(Z,E_i)=(5,10,14,16,11),
Hom_B((P0,P1,P2),Z)=(0,1,1)^tr,
Hom_B(Z,(P0,P1,P2))=(1,1,1),
End_B(Z)=k.
```

Old-block elimination changes the incoming residual by 2n, because
B'_i H_R^(-1)(0,1,1)^tr=r_i-n_i. The outgoing residual is unchanged,
since the change in the old-to-new column is supported at vertex 2
and (1,1,1)H_R^(-1)=(-1,1,0). Thus the exact residual matrix is

```text
A'= [[C+n alpha, b+2n],
     [c,         0]],
b=(0,-2,-3,-3,-3)^tr,
c=(3,4,7,9,4).
```

Let A0=[[C,b],[c,0]], the previous image residual, whose determinant is
one. The following integral relation certifies the rank-one calculation:

```text
A0 (23,-4,-1,2,-16,-59)^tr=(n,0)^tr.
```

Since (alpha,2)(23,-4,-1,2,-16,-59)^tr=-212, the determinant lemma
gives det A'=1-212=-211. Multiplication by det H_R=-1 yields

```text
det Cartan(End_B(R direct_sum E1 direct_sum ... direct_sum E5
                 direct_sum Z))=211.              (10)
```

The dimension is also determined by the actual maps. Relative to the
original eight-object dimension 8027, the old-to-new block changes by
-3 sum n_i=-72, the new-to-old block by 4 sum n_i=96, and the new/new
block by

```text
(sum n_i) sum_j(omega_j-u_(j,1))=24*(168-146)=528.
```

Thus the eight-object dimension is 8579. The unchanged image border adds
31+59+1=91, giving dimension 8670 for the basic nine-object algebra.

The specified operation genuinely changes the source lifting problem:
W->S2 does not lift through P2. Nevertheless (10) prevents finite global
dimension for this completed list, since its Cartan determinant is not
an integral unit. The actual map data (4)--(9) remain available for a
separately specified construction; no module subsets or source variations
are inferred or tested here.
