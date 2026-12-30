# Jointly adjoining the complement and the surviving simple

Date: 2026-10-24T16:40:46+09:00
Agent: /root/geometric_orientation
Status: proved/agent, every field, not independently audited or
owner-checked. No computation or adjunction scan is used.

/root proposed jointly adjoining the two modules in the established
recurrence after the complement-only operation gave determinant seven.
The proposed Schur reduction is due to /root. This note constructs
the missing ordinary quotient-target Hom maps, establishes basicness,
and proves that the actual joint source has determinant −1.

The result is a basic finite-dimensional ordinary endomorphism algebra
with seventeen simples and dimension 15601. Its global dimension is
not decided here.

## 1. Modules and the simple-map criterion

Use the right Lambda-modules of 2026-10-24-164046-adjoining-the-nonsimple-complement-gives-determinant-seven.md. Put

~~~
W=H_old(Yc),       Yc=a'P_2+z_10(1)P_0,
S=H_old(S_2).
~~~

The module S is the one-dimensional Lambda-simple at the old P_2
label. In particular, it has no components at the new E_l or Z
labels. If f is the sum of the three old projective idempotents,
restriction of a map S→T gives an injection

~~~
Hom_Lambda(S,T) → Hom_R(S_2,Tf).                  (1)
~~~

Indeed a map from this simple is determined by its value in the
P_2 component. Formula (1) is an upper bound, not a claim that
every R-socle vector is automatically Lambda-linear. We prove
equality for the specific quotient targets by constructing enough
Lambda-maps.

For the old projectives and E_l projectives, the actual maps are
the previously constructed source socle maps. Their dimensions are

~~~
dim Hom(S,Pi_0⊕Pi_1⊕Pi_2)=(5,5,3),
dim Hom(S,Pi_(E_l))=(13,25,36,42,48,54).           (2)
~~~

The old counts use ac,ad and J_02 in P_0, c,d and J_12 in P_1,
and J_22 in P_2. The E_l counts are the terminal S_2 vectors in
their actual action annihilators. These maps are genuine B-maps
before applying H_old.

## 2. Maps into D_1 and D_2

Restriction of D_1 to the old corner is

~~~
(U_1⊕rad P_1)/j_1Z
 ≅ (Y/Z)⊕(P_1/dR)⊕P_2⊕rad P_1.
~~~

The quotient Y/Z=S_0 removes its single S_2 socle vector and
creates none at vertex 2. Thus its R-S_2 socle dimension is
13−1=12. The twelve maps obtained by composing the old socle
maps S→Pi_(E_1) with Pi_(E_1)→D_1 are independent: the
kernel is precisely Hom(S,Pi_Z), of dimension one. They attain
the upper bound (1). Hence

~~~
dim Hom_Lambda(S,D_1)=12.                         (3)
~~~

For D_2 the old restriction is P_2/i_2Z, with the epsilon-squared
coefficient vectors removed at vertices 1 and 2. Its S_2 socle
consists of the remaining two J_22 vectors. The e_2 identity
class is not a socle vector, since multiplication by the other
old radical coefficients is nonzero. The old maps from S to P_2
therefore supply exactly the two required maps, giving

~~~
dim Hom_Lambda(S,D_2)=2.                          (4)
~~~

## 3. Maps into the three graphs and Q

As proved through the actual old-corner restrictions in
2026-10-24-164046-adjoining-the-nonsimple-complement-gives-determinant-seven.md, each graph quotient has an R-module
restriction obtained from the annihilator of E_3 by removing its
q_0 P_2 direct summand after an R-linear graph shear. Its S_2
socle dimension is therefore

~~~
36−3=33.
~~~

The kernel of the map Hom(S,Pi_(E_3))→Hom(S,Delta_i) is
exactly Hom(S,Pi_(P_2)), of dimension three, since g_i is monic.
Thus 33 actual Lambda-maps are already supplied by composition.
They attain (1), proving

~~~
dim Hom_Lambda(S,Delta_i)=33,       i=u,c,d.         (5)
~~~

For Q=Pi_(E_3)/b_0 Xhat, the old q_0 summand becomes
P_2/rad P_2=S_2. Its old R-socle dimension is 36−3+1=34.
The old socle maps give 33 independent Lambda-maps, as above.
The remaining vector is supplied by the actual induced map

~~~
sigma_0:S=Pi_(P_2)/Xhat→Q,
sigma_0(pi2(p))=pi(b_0p).                         (6)
~~~

It is well defined because the defining kernel of Q is b_0 Xhat.
It is nonzero on the q_0 top coordinate, whereas the previously
lifted maps have only its old coefficient-socle coordinates.
It is therefore independent of them. This reaches the upper
bound (1), and proves

~~~
dim Hom_Lambda(S,Q)=34.                           (7)
~~~

The argument explicitly checks Lambda-naturality by actual lifts
and (6); it does not infer it from an R-socle count alone.

## 4. The two newly adjoined objects

The complement-only note proves

~~~
End_Lambda(W)=k⊕k^3,       (k^3)^2=0,
~~~

and proves that W is split indecomposable with minimal projective
cover Pi_2⊕Pi_0. Thus W differs from every summand of M15.
The simple S differs from all of them as well: the only existing
objects with projective cover Pi_2 are Pi_2 and D_2, and their
old restrictions have dimensions greater than one. It also differs
from W, whose top has both the P_2 and P_0 labels.

The actual cross maps are

~~~
Hom_Lambda(S,W)=k^3,
Hom_Lambda(W,S)=k,
End_Lambda(S)=k.                                  (8)
~~~

The first space consists of the three coefficient socle maps
into J_12⊂Yc. The second sends the generator a' to the generator
of S_2 and sends u=z_10(1) to zero. The induced-presentation
comparison in 2026-10-24-164046-adjoining-the-nonsimple-complement-gives-determinant-seven.md proves that this is a
Lambda-map, not only an R-map.

Writing eta:W→S for the latter map and psi_j:S→W for a
coefficient-socle basis, one has eta psi_j=0. The three maps
psi_j eta span rad End(W). Thus the compositions in the newly
adjoined two-object block are also explicit.

## 5. Exact Hom matrix

Order M15 as

~~~
Pi_0,Pi_1,Pi_2,Pi_(E_1),...,Pi_(E_6),D_1,D_2,
Delta_u,Delta_c,Delta_d,Q.
~~~

Its Hom-Cartan matrix H15 has determinant −1. The incoming
simple column is

~~~
n_S=e_(P2)+e_(D2).                                (9)
~~~

All existing source maps to S were fixed in the exact source
presentations: only Pi_2 and D_2 contribute. The actual outgoing
row is, by (2)–(7),

~~~
d_S=(5,5,3,13,25,36,42,48,54,12,2,33,33,33,34).   (10)
~~~

The complement-only calculation supplies

~~~
n_W=col_(P2)(H15)+e_(P0),
v_W=(7,6,3,15,30,44,51,58,65,15,3,41,41,41,42).
~~~

The complete bordered matrix for the actual ordinary algebra

~~~
Gamma17=End_Lambda(M15⊕W⊕S)
~~~

has these incoming columns and outgoing rows, with final block

~~~
[[4,1],
 [3,1]]
~~~

in the order W,S. Its objects have all been proved distinct
split indecomposables. Composition is composition of the displayed
Lambda-module maps and their defining quotient maps.

## 6. The determinant is restored to minus one

The integer identities for H15 are

~~~
H15^(-1)n_S=(-1,2,-1,0,...,0)^tr,
H15^(-1)e_(P0)
 =(-7,12,-10,0,0,0,0,0,0,-1,-1,2,3,4,-8)^tr.
~~~

The latter certificate is proved in 2026-10-24-164046-adjoining-the-nonsimple-complement-gives-determinant-seven.md.
Equations (10) and the complement row give

~~~
v_W H15^(-1)n_S=2,
d_S H15^(-1)n_S=2,
d_S H15^(-1)e_(P0)=6,
d_S H15^(-1)n_W=3+6=9.
~~~

The complement diagonal residual is −7 from the preceding note.
Consequently the exact joint Schur matrix is

~~~
[[4−v_W H15^(-1)n_W, 1−v_W H15^(-1)n_S],
 [3−d_S H15^(-1)n_W, 1−d_S H15^(-1)n_S]]
 =
[[-7,-1],
 [-6,-1]].
~~~

Its determinant is 7−6=1. Hence

~~~
det C(Gamma17)=det H15·1=−1.                      (11)
~~~

The complement-only algebra has dimension 15216. Adjoining S
adds 2+1 incoming dimensions, 378+3 outgoing dimensions, and
one diagonal dimension. Thus

~~~
dim_k Gamma17=15216+3+381+1=15601.
~~~

This completes the actual seventeen-object, determinant-negative
construction over every field. The proof supplies no finite-global-
dimension inference. The new approximation kernels after jointly
adjoining W and S remain separate constructing tasks.
