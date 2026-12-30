# The exterior coefficient family and the regular-quotient divisor

Date: 2026-10-24T17:22:37+09:00
Agent: /root/graded_realization
The parent supplied the five-by-five Schur calculation and proposed
the regular-quotient divisor. Status: proved/agent, over Q for the
specified exterior example; the abstract divisor statement has the
field scope stated in Section 7. Not independently audited or
owner-checked. No module census or resolution computation is used.

The prescribed five coefficient modules give an actual basic
eight-simple endomorphism algebra of dimension 8027 and Cartan
determinant -15. A precise structural column formula explains the
factor five. This formula concerns the relative-evaluation family;
it makes no claim that an additional image-module adjunction
preserves that divisor.

The action source is the constructing result of /root/field_reductions
in [2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md](2026-10-24-172237-an-exterior-coefficient-source-with-a-nonmonomial-inward-action.md).
The quotients and their faithful action images are the constructing
result of /root/geometric_orientation in
[2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md](2026-10-24-172237-exterior-coefficient-quotients-and-faithful-evaluation-images.md).
Those actual maps are used with provenance, without independent audit.

## 1. The actual family

Work over k=Q. Put

~~~
T=k<x,y>/(x^2,y^2,xy+yx),       dim T=4.
~~~

The coefficient cover S has basis

~~~
1,s,t,s^2,st,ts,t^2,u=s^2t,v=st^2
~~~

and relations

~~~
s^3=t^3=sts=t^2s=0,
ts^2=-u,       tst=-v,
all words of length four are zero.
~~~

The quotient S -> T sends s,t to x,y and has kernel

~~~
N=span{s^2,t^2,st+ts,u,v},       N^2=0.
~~~

Use R_T with independent outputs bc=1, bd=y. Its strict
minimal source U -> X=rad P2 is enlarged to U'=U direct_sum P2^3.
The root buffer maps under s,t to q_s,q_t; the leaf maps are

~~~
s q_s = x ac,
t q_s = 0,
s q_t = y ac+x ad,
t q_t = y ad.
~~~

The cubic images are xy ac and xy ad. These maps specify the
actual S action, with NU'=L the five-dimensional terminal relation
space. Write K'=ker(U'->X). The old section of X remains
left-S-linear, so 0 -> K' -> U' -> X -> 0 is left-S-split.

Take exactly the five right coefficient modules

~~~
Z_1=S/J, Z_2=S/J^2, Z_3=S/J^3, Z_4=S, Z_5=T,
n=(1,3,7,9,4),       J=rad S.
~~~

Set

~~~
B=R semidirect Hom_S(S tensor S1,K'),
E_i=Z_i tensor_S(U' direct_sum (S tensor P1)),
U_i=Z_i tensor_S U',       X_i=Z_i tensor_S X.
~~~

Hom_S denotes left-S-linear maps; the coefficient tensors use
right-S modules. The left-S splitting proves that the actual
action images are injective images of Z_i tensor_S K'.

Faithfulness is also an actual image statement. Let w be the
root top plus the coefficient vector z_(1,2)(1) in the old
P1 summand. Its nine basis images under S are independent:
the three buffer directions, the three quadratic leaf directions,
one additional coefficient-row direction, and the two cubic
leaf directions. In particular st and ts are distinguished by
that coefficient-row term; the root buffer alone would not
distinguish them.

Modulo J^3U', only the two cubic directions disappear. Modulo
J^2U' the three buffer directions remain; modulo JU' the root
remains. Modulo NU'=L, the four T directions are the root,
two buffers and the nonzero xy coefficient-row direction. Thus
the image is faithful at all five coefficient modules. It follows
that

~~~
ann_M E_i=U_i direct_sum K1^(n_i),
E_i/E_iM=X_i direct_sum P1^(n_i),       K1=rad P1.   (1)
~~~

## 2. Coefficient Hom spaces

Put h_ij=dim Hom_S(Z_i,Z_j). Right-S maps from a cyclic quotient
are determined by the image of 1, with the corresponding right
annihilator condition. The resulting exact matrix is

~~~
h=[[1,2,4,3,1],
   [1,3,6,6,3],
   [1,3,7,8,4],
   [1,3,7,9,4],
   [1,3,6,6,4]].                                  (2)
~~~

For clarity, the nonmonomial counts in (2) follow directly from
the displayed products. In S, the right annihilator of J is
span{t^2,u,v}, of dimension three. A quadratic expression
a s^2+b st+c ts+d t^2 kills s,t only when a=b=c=0.
The right annihilators of J^2 and J^3 are respectively J^2
and J, with dimensions six and eight. In S/J^3 all four
quadratic classes annihilate J; the other truncation counts
follow in the same way.

For the T-source row, the right annihilator of N in S is J^2:
testing s^2,t^2,st+ts removes every linear coefficient. This
has dimension six. In S/J^3 the annihilator is its radical,
also of dimension six; N is zero in the first two truncations.
Finally End_S(T)=T has dimension four.

The T-target column is

~~~
r=(1,3,4,4,4)^tr.                                 (3)
~~~

Indeed the right annihilators of rad T and (rad T)^2 in the
exterior algebra are respectively kxy and rad T; higher powers
are zero. The same source representation gives

~~~
dim Hom_R(X_i,P_a)=dim Hom_R(X_i,K1)=r_i            (4)
~~~

for every old vertex a. Maps into the coefficient rows are
controlled by the same right-S maps Z_i -> T. The identity
a' on X_i excludes maps to directed S2 summands.

## 3. The actual R-target quotients

Write

~~~
Y=P0/aP1,
Z0=P0/(k ac direct_sum k ad),
Axy=(P0_x direct_sum P0_y)/
       span{x ac, y ac+x ad, y ad}.
~~~

Here x,y in the last line label the two P0 coordinates; the
three displayed vectors are the actual terminal relations.
The supplied R-module decompositions are

~~~
U1=P1 direct_sum Y^2 direct_sum P2,
U2=P1 direct_sum Axy direct_sum Y direct_sum P2^3,
U3=P1 direct_sum P0^2 direct_sum Z0 direct_sum P2^3,
U4=P1 direct_sum P0^3 direct_sum P2^3,
U5=P1 direct_sum Axy direct_sum Z0 direct_sum P2^3. (5)
~~~

Their dimension vectors are

~~~
u1=(9,11,14),    u2=(24,30,36),
u3=(28,35,44),   u4=(28,35,46),   u5=(28,35,41).
~~~

One has dim Hom_R(X_i,Y)=1, with image in rad Y. Also

~~~
dim Hom_R(X_i,Z0)=r_i,
dim Hom_R(X_i,Axy)=2r_i.                            (6)
~~~

To justify (6), products with the coefficient ideal in the
projective targets are coefficient-valued, whereas the killed
relation spaces are directed S2 spaces disjoint from those rows.
Their quotient therefore changes only the directed simple part
of the coefficient-annihilator. Hom_R(X_i,S2)=0 excludes that
part, leaving precisely the old coefficient-row maps.

If v_ij=dim Hom_R(X_i,U_j), equations (4)--(6) give its columns

~~~
2r+2·1,       6r+1,       7r,       7r,       7r.   (7)
~~~

They also give the map-level vanishing

~~~
rho_j Hom_R(X_i,U_j)=0       for every i,j.         (8)
~~~

The coefficient-row images are killed by rho_j, and the Y
images lie in rad Y, also killed by rho_j.

## 4. Hom decomposition and basicness

Faithfulness in Section 1 forces the induced top intertwiners
of a B-map E_i -> E_j to be right-S-linear. Subtracting the
canonical tensor map leaves a map from the quotient in (1)
to the annihilator. Consequently

~~~
Hom_B(E_i,E_j)
 =Hom_S(Z_i,Z_j)
  direct_sum Hom_R(X_i direct_sum P1^(n_i),
                   U_j direct_sum K1^(n_j)).      (9)
~~~

The zero-intertwiner ideal in End_B(direct_sum E_i) has fourth
power zero. Its induced correction matrices on X_i direct_sum
P1^(n_i) have form [[0,B],[C,D]] by (8). Both C and D land
in coefficient rows; B and D kill such rows. Products of three
induced matrices vanish, hence four original corrections compose
to zero.

The quotient algebra is End_S(direct_sum Z_i). Each Z_i is
indecomposable with local endomorphism ring and residue k.
Their dimensions 1,3,7,9,4 are distinct. It follows that all
five E_i are split indecomposable and pairwise nonisomorphic.
A composite P_a -> E_i -> P_a has radical image, by the
annihilator and quotient in (1), so no E_i contains an old
projective summand. Thus

~~~
G=R_inflated direct_sum E_1 direct_sum ... direct_sum E_5
~~~

is a basic list with eight objects.

## 5. Exact Cartan data

Use H_ab=dim Hom_B(G_a,G_b), source indexing rows, with order
P0,P1,P2,E1,E2,E3,E4,E5. The old block is

~~~
H_R=[[5,4,3],[6,5,4],[8,7,5]],       det H_R=-1.
~~~

The old-to-new columns are

~~~
(13,15,21), (36,42,57), (56,63,93), (64,71,109), (44,51,69),
~~~

and the new-to-old rows are

~~~
(7,6,5), (21,18,15), (46,39,32), (58,49,40), (28,24,20).
~~~

These are u_j+n_j(4,4,7)^tr and
n_i(6,5,4)+r_i(1,1,1), respectively. Formula (9) gives the
new block

~~~
D=[[21, 54, 81, 90, 63],
   [57,157,237,267,189],
   [120,334,504,569,405],
   [150,418,630,712,507],
   [75,208,314,354,252]].                           (10)
~~~

In particular the full endomorphism algebra has dimension 8027.

The old inverse identity
B_i H_R^(-1)=(-r_i,n_i+r_i,0) reduces the new Schur matrix to

~~~
C_ij=h_ij+v_ij+r_i(n_j+u_j0-u_j1).
~~~

Its exact value is

~~~
C=[[4, 6,11,12, 5],
   [6,13,27,33,15],
   [7,16,35,44,20],
   [7,16,35,45,20],
   [7,16,34,42,20]].                               (11)
~~~

Subtract row three from row four and expand along the resulting
unit entry in column four. In the remaining four-by-four matrix,
subtract its last row from its third and expand along column
three. The remaining determinant is

~~~
det[[4,6,5],[6,13,15],[7,16,20]]
 =4(260-240)-6(120-105)+5(96-91)=15.
~~~

Thus det C=15 and

~~~
det Cartan(End_B(G))=-15.                           (12)
~~~

Basicness was established before this determinant was interpreted.
Finite global dimension would require an integral Cartan unit,
so this particular eight-object algebra is singular.

## 6. The column responsible for the factor five

The last coefficient object is the actual quotient T of S,
not an arbitrary extra module. Its coefficient Hom column is r.
The quotient U_T=U'/NU' only removes the five terminal S2
relations. Therefore

~~~
dim Hom_R(X_i,U_T)=7r_i,
dim(U_T e0)-dim(U_T e1)=-7,
dim T=4.
~~~

The old-block Schur formula gives

~~~
C_(i,T)=r_i+7r_i+r_i(4-7)=5r_i.                   (13)
~~~

This proves the factor-five divisibility from actual maps. The
next proposition states exactly which parts of this calculation
are reusable.

## 7. Regular-quotient divisor criterion

Let k be any field. Consider a relative-evaluation construction
over a finite coefficient cover S -> T of dimension d=dim_k T.
Use the source R_T and its strict minimal R-projective cover
U=(I tensor P0) direct_sum P1 -> X, with dim I=d-1.
Let U'=U direct_sum P2^b carry the chosen strict S action.
Assume the actual coefficient family contains the right-S
module T, and the following source conditions hold.

1. The action images are faithful and the actual Hom decomposition
   (9) holds for the family. Writing X_i=Z_i tensor_S X, its
   old Hom counts satisfy
   dim Hom_R(X_i,P_a)=dim Hom_R(X_i,rad P1)
   =dim Hom_S(Z_i,T)=r_i.
2. The quotient at T is
   U_T=(U/L) direct_sum P2^b, where L is a directed S2
   subspace of U, disjoint from its coefficient rows.
3. Maps X_i -> U/L remain coefficient-valued, so their Hom
   spaces are unchanged from maps to U. Equivalently for the
   dimension calculation needed here,
   dim Hom_R(X_i,U_T)=(d+b)r_i.

A sufficient source check for condition 3 is that the coefficient
ideal acts on U with coefficient-row images, while its annihilator
modulo those rows consists of directed S2 modules. Killing the
specified L then adds no coefficient-annihilator maps from X_i,
because Hom_R(X_i,S2)=0. The preceding example verifies this
check explicitly.

Since L is supported at vertex 2, it does not alter the
vertex-0 minus vertex-1 difference. Each P0 and P1 summand
of U contributes -1 to that difference, as does each P2
buffer. Thus

~~~
u_(T,0)-u_(T,1)=-(d+b).
~~~

The old Cartan block has determinant -1 and satisfies
B_i H_R^(-1)=(-r_i,n_i+r_i,0). At the coefficient T target,
n_T=d. The Schur column is therefore

~~~
C_(i,T)
 =r_i+(d+b)r_i+r_i(d-(d+b))
 =(d+1)r_i.                                       (14)
~~~

All entries after old-block elimination are integers, since its
inverse is integral. Hence the generator-Hom determinant is
divisible by d+1. If the displayed generator list is basic,
this is an actual Cartan divisibility statement. As d+1>=2,
such a basic algebra cannot have finite global dimension.

The criterion concerns a family consisting of the old projectives
and these relative-evaluation objects. Its hypotheses do not
describe an arbitrary further inflated R-module adjunction.
In particular it does not assert that adjoining the image
rad Y preserves the divisor: that operation adds a different
row and column, which require their own actual map calculation.
