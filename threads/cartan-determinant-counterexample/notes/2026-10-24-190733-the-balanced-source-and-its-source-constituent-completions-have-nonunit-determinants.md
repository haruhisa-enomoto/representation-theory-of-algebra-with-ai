# The balanced source and its source-constituent completions have nonunit determinants

Date: 2026-10-24T19:07:33+09:00
Agent: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
All module Hom spaces and image ranks below are obtained from explicit
presentations. Only the final integer matrix arithmetic uses SymPy; no
algebra or module operation is implemented in the arithmetic script.

The action, image and annihilator are the constructing input of
`/root/field_reductions` in
[`2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md`](2026-10-24-183327-balanced-extension-evaluation-has-a-proper-image-and-explicit-projective-summands.md).
The operator intertwiners, their actual lifts, and basicness after the
visible projective splittings are the constructing input of
`/root/geometric_orientation` in
[`2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md`](2026-10-24-190733-reduced-balanced-evaluation-the-actual-operator-category-and-basicness.md).
Those results are used with provenance, without an independent audit.

## 1. The actual reduced objects

Use right modules and source-row Hom matrices. Write F_i for the five
reduced balanced evaluation objects, retaining the order of coefficients
S/J, S/J², S/J³, S, T. Put

```text
b=(1,3,3,3,3),       r=(1,3,4,4,4),
U_i=V_i direct_sum P2^(b_i),
K_i^red=ker(rho_i:V_i->X_i),
F_i=U_i(first) direct_sum V_i(second).
```

Here the ordinary second-copy sources are

```text
V1=P1 direct_sum Y²,
V2=P1 direct_sum Axy direct_sum Y,
V3=P1 direct_sum P0² direct_sum Z0,
V4=P1 direct_sum P0³,
V5=P1 direct_sum Axy direct_sum Z0.
```

The actual presentations are

```text
Y=P0/aP1,
Z0=P0/(k ac+k ad),
Axy=(P0_x direct_sum P0_y)/span{ac_x,ac_y+ad_x,ad_y}.
```

Their maps to X_i send the old I-labelled projective generators to
x,y,xy at vertex 0, with the indicated quotient relations; P1 maps
its generator to 1 at vertex 1. In V1 the two Y tops map to x,y;
in V2 the Axy tops map to x,y and the Y top to xy; in V3 and V5
the Z0 top maps to xy. V4 is the old minimal cover of X.

The balanced image theorem gives

```text
F_i/F_iM = D_i := V_i direct_sum X_i direct_sum S2^(b_i),
ann_M F_j = U_j direct_sum K_j^red.
```

The operator/basicness theorem gives the exact Hom dimension formula

```text
dim Hom_B(F_i,F_j)
 =L_ij+dim Hom_R(D_i,U_j direct_sum K_j^red),

L=[[1,2,1,1,1],
   [1,3,3,1,3],
   [1,3,4,3,4],
   [1,3,4,4,4],
   [1,3,3,1,4]].                                  (1)
```

All five F_i are pairwise nonisomorphic split indecomposables. Their
nonzero ideal action distinguishes them from every inflated object.
Thus R direct_sum F1 direct_sum ... direct_sum F5 direct_sum Z is
an actual basic nine-object generator list, with Z=rad Y.

## 2. Ordinary Hom spaces from the source presentations

A map from Y to W is an element v of W e0 satisfying va=0. A map
from Z0 is an element v satisfying vac=vad=0. A map from Axy is a
pair (v,w) in (W e0)² satisfying

```text
v ac=0,       w ac+v ad=0,       w ad=0.           (2)
```

These equations suffice because the displayed relations generate their
presentation kernels. In a coefficient T-row, the Z0 condition says
v is a multiple of z=xy. For (2), write

```text
v=beta x+delta z,       w=beta y+eta z.
```

These are exactly all solutions, so each complete T-row contributes
three dimensions. Both entries lie in I, so the same three-dimensional solution space
applies when the target vertex-0 row is I.

Y has no maps to P0,P1,P2,Z0,Axy: the arrow a is injective on
their vertex-0 spaces. Its endomorphism ring is Q. In Z0 the
relations ac=ad=0 allow an additional top generator, so
dim End(Z0)=2. In Axy, (2) on the two top generators forces the
top matrix to be a scalar identity. Hence dim End(Axy)=7,
dim Hom(Axy,Z0)=5 and dim Hom(Z0,Axy)=2. Maps Axy->Y
have two arbitrary top coordinates; maps Z0->Y have one.

At vertex 2, the socles of P0,P1,P2 have dimensions 6,6,4.
The two additional socle vectors in P0 and P1 are respectively
ac,ad and c,d. The a-prime-containing directed vectors are not
annihilated by the coefficient ideal. Consequently Y,Z0,Axy
have vertex-2 socle dimensions 1,4,9.

Applying these facts to the five actual V_j gives the following rows:

| Source W | dim Hom_R(W,V_j), j=1,...,5 |
|---|---|
| P0 | (6,15,19,19,19) |
| P1 | (7,18,23,23,23) |
| Y | (2,1,0,0,0) |
| Z0 | (3,4,5,4,5) |
| Axy | (7,12,14,12,15) |
| S2 | (8,16,22,24,19) |

Summing by the actual source decompositions of V_i gives

```text
Hom(V_i,V_j)=
[[11,20,23,23,23],
 [16,31,37,35,38],
 [22,52,66,65,66],
 [25,63,80,80,80],
 [17,34,42,39,43]].                               (3)
```

The previously constructed X_i-to-U_j maps, after removing the
b_j copies of P2, give

```text
dim Hom_R(X_i,V_j)=(r_i+2,3r_i+1,4r_i,4r_i,4r_i),
rho_j Hom_R(X_i,V_j)=0.                           (4)
```

## 3. Exact ranks of the maps to X_j

The coefficient-row solutions in Section 2 map to zero under rho_j.
The surviving top parameters give the following ranks of
rho_j Hom_R(W,V_j):

| Source W | Rank, j=1,...,5 |
|---|---|
| P0 | (2,3,3,3,3) |
| P1 | (1,3,4,4,4) |
| Y | (2,1,0,0,0) |
| Z0 | (2,1,1,0,1) |
| Axy | (4,3,2,0,3) |
| S2 | (0,0,1,1,1) |

For Y the two or one surviving top parameters map to x,y or xy
in the actual vertex-0 space of X_j. For Z0 the Y parameters
remain, and a Z0 target contributes its xy top. For Axy, each
Y or Z0 target gives two independent top images; the Axy target
gives its scalar top matrix, whose x,y images are independent
of the xy images. This proves the three nonprojective-source rows.

For S2, all coefficient socle vectors map to zero. The remaining
directed terminal vectors can only map to kxy in the target
vertex-2 space. This line vanishes for j=1,2 and survives for
j=3,4,5. Thus the last row is the displayed actual image rank.

Combining the source decompositions, (4), and the b_i simple copies
in D_i gives

```text
rank[rho_j Hom_R(D_i,V_j)] =
[[5, 5, 5, 5, 5],
 [7, 7, 9, 7,10],
 [7,10,14,13,14],
 [7,12,16,16,16],
 [7, 7,10, 7,11]].                               (5)
```

No Ext vanishing is assumed. The exact Hom dimension into K_j^red
is dim Hom(D_i,V_j) minus the rank in (5).

For the image border, dim Hom(Z,V_j)=(3,4,4,4,4), and all
ranks after rho_j are zero. In particular Hom(Z,Z0)=1, not 2:
the directed a-vector in Z0 is still acted on nontrivially by the
coefficient ideal, whereas that ideal annihilates Z. Killing ac,ad
does not kill this coefficient action. The only Z-to-Z0 map is the
coefficient xy-chain, and its composite with rho_j is zero. Thus

```text
dim Hom_B(F_i,Z)=(3,5,5,5,5),
dim Hom_B(Z,F_j)=(7,11,11,11,11).                 (6)
```

## 4. The basic nine-object algebra has determinant 142

The old R block is H_R=[[5,4,3],[6,5,4],[8,7,5]], with determinant
-1. For the new/new block, (1) and the exact kernel sequence give

```text
dim Hom(F_i,F_j)
 =L_ij+2 dim Hom_R(D_i,V_j)
       +b_j dim Hom_R(D_i,P2)
       -rank[rho_j Hom_R(D_i,V_j)].                (7)
```

Together with the annihilator dimensions and (6), this gives the
complete source-row Hom matrix, ordered P0,P1,P2,F1,...,F5,Z:

```text
H9=
[[ 5, 4, 3, 13, 36, 44, 44, 44,0],
 [ 6, 5, 4, 17, 45, 54, 54, 54,1],
 [ 8, 7, 5, 22, 54, 69, 73, 63,1],
 [13,12, 9, 49,104,121,125,115,3],
 [30,29,22,106,240,290,298,273,5],
 [39,36,27,125,300,367,377,349,5],
 [43,39,29,133,326,399,411,381,5],
 [32,31,24,112,258,313,320,297,5],
 [ 1, 1, 1,  7, 11, 11, 11, 11,1]].             (8)
```

Its entries sum to 7417. After eliminating H_R, the residual is

```text
[[10,14, 7, 3,13, -1],
 [11,33,26,10,45, -8],
 [ 8,30,25,11,43, -7],
 [ 7,29,23,11,41, -6],
 [ 9,33,29,12,49,-10],
 [ 3, 2, 1, 1, 1,  0]].                          (9)
```

An integer determinant certificate is short. Subtract three times
column 4 from column 1, twice column 4 from column 2, and column 4
from columns 3 and 5. Expand at the last row, then eliminate the
resulting first-column pivot 1. The remaining four-by-four matrix is

```text
[[165, 92,225,-27],
 [208,114,282,-32],
 [215,116,290,-32],
 [225,125,307,-37]].
```

Row subtraction changes its last two rows to (7,2,8,0) and
(-26,-11,-32,0), and its second row to (43,22,57,-5), without
changing determinant. Expansion in the last column gives
27*(-41)-5*(-193)=-142. Multiplication by det H_R=-1 proves

```text
det Cartan End_B(R direct_sum F1 direct_sum ... direct_sum F5
                 direct_sum Z)=142.              (10)
```

This actual basic algebra therefore has infinite global dimension.
The conclusion does not use a guessed recurrence in the new kernel.

## 5. Adjoin every nonprojective constituent of the evaluation sources

The next operation adjoins the actual inflated Y,Axy,Z0 together.
These supply every nonprojective constituent of the V_i. They are
pairwise distinct split indecomposables: Y,Z0 have simple tops, and
the top matrix of every Axy endomorphism is scalar by (2), so its
endomorphism ring is local with residue Q. They are distinct from
the F_i by their zero ideal action, and from the old projectives
and Z by their ordinary presentations.

The incoming and outgoing borders relative to (8), and their
mutual block, are

```text
to_(Y,Axy,Z0)=
[[1,10,5],[1,12,6],[1,13,6],
 [5,23,11],[8,52,26],[8,69,34],[8,77,37],[8,56,29],[1,2,1]],

from_(Y,Axy,Z0)=
[[0,0,0, 2, 1, 0, 0, 0,0],
 [3,3,3,13,30,35,33,36,0],
 [1,1,1, 5,10,12,11,12,0]],

mutual=[[1,0,0],[2,7,5],[1,2,2]].                 (11)
```

These are obtained from the same presentations: Hom(F_i,W)=Hom(D_i,W),
and Hom(W,F_j)=2Hom(W,V_j)+b_j Hom(W,P2)-rank(rho_j Hom(W,V_j)).
The X_i-to-Y,Axy,Z0 dimensions are respectively 1,2r_i,r_i.
Thus no new formal cancellation is substituted for a Hom calculation.

The inflated six-object host R plus Y,Axy,Z0 has determinant -1.
Eliminating it leaves the following residual on F1,...,F5,Z:

```text
[[ 7, 7,0,-2, 3, 4],
 [15,16,0,-8, 9,10],
 [14,16,2,-5,11, 9],
 [14,16,2,-4,11, 9],
 [14,16,1,-7,11, 9],
 [ 1, 1,1, 1, 1, 0]].                            (12)
```

Subtract row 3 from row 4 and expand at its unit entry in column 4.
In the remaining matrix subtract row 3 from row 4 again and expand
at its -1 entry. The resulting four-by-four determinant is

```text
[[ 7, 7, 3, 4],
 [15,16, 9,10],
 [14,16,11, 9],
 [ 1, 1, 1, 0]].
```

Using its last-row first-column pivot reduces it to minus the determinant
of [[0,-4,4],[1,-6,10],[2,-3,9]], hence to 8. The full actual basic
twelve-simple algebra therefore has dimension 8159 and Cartan determinant
-8. It is singular.

## 6. Adjoin the terminal simple in the image quotients

The balanced image quotients also contain S2. Adjoin this actual
inflated simple to the twelve-object list. It is a new split
indecomposable. Its incoming and outgoing borders are

```text
to_S2=(0,0,1,1,3,3,3,3,0,0,0,0)^tr,
from_S2=(6,6,4,20,44,55,59,49,1,1,9,4),
End(S2)=Q.                                        (13)
```

For example Hom(S2,F_j)=2 Hom(S2,V_j)+4b_j-lambda_j,
where lambda=(0,0,1,1,1) is the last rank row of Section 3.
The thirteen-object algebra is basic and has dimension 8432.

The complete matrix has the explicit right nullvector

```text
(-3,0,-6,-1,0,0,0,1,3,2,0,0,8)^tr,               (14)
```

in the order P0,P1,P2,F1,...,F5,Z,Y,Axy,Z0,S2. Multiplication
using (8), (11), and (13) gives zero in every row. Thus its Cartan
determinant is zero and its global dimension is infinite.

These statements concern the three specified construction stages.
They do not classify further adjunctions. In particular the remaining
image quotients X_i have not been added in this note. The actual
balanced first approximation and its coupled kernel are preserved in
[`2026-10-24-190733-the-old-vertex-two-cover-fails-and-the-balanced-first-approximation.md`](2026-10-24-190733-the-old-vertex-two-cover-fails-and-the-balanced-first-approximation.md);
the ordinary coordinate X there is not silently treated as an inflated
direct summand.

## Arithmetic reproduction

The [exact scalar arithmetic record](../../../results/cartan-determinant-counterexample/2026-10-24-balanced-source-cartan-arithmetic.md)
preserves the six explicit matrices and the nullvector/cofactor checks,
with a one-off reproduction program. It does not verify module Hom spaces
or supply an independent mathematical audit.
