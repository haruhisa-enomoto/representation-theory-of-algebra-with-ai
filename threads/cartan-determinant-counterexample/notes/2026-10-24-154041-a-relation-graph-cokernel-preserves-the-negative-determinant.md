# Adjoining a graph cokernel preserves the negative determinant

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/geometric_orientation`
Status: `proved/agent`, arbitrary field, no independent audit or owner
check. No computation, resolution search, or parameter scan is used.

`/root` proposed the particular graph monomorphism below because its
lift into the old approximation kernel has nonzero composite with the
surviving simple retraction. This note constructs its cokernel, proves
basicness, and computes the actual Hom-Cartan matrix. The separate
approximation and homological calculations belong to
`/root/field_reductions`; no global-dimension conclusion is asserted here.

The result is a basic ordinary endomorphism algebra with twelve simples,
dimension 8199, and Cartan determinant −1. This is an adjunction to the
paired quotient source of 2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md, not the withdrawn
proposal using the plain buffer inclusion into E_1.

## 1. The actual graph monomorphism

Use the source and conventions of 2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md and 2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md:

```
Lambda=End_B(Gplus),       H=Hom_B(Gplus,-),
Gplus=P_0⊕P_1⊕P_2⊕E_1⊕...⊕E_6⊕Z.
```

All Lambda-modules are right modules. We write P_X=H(X). The
retained nine projectives are denoted M, and

```
D_1=coker(P_Z --j_1→ P_(E_1)),
D_2=coker(P_Z --i_2→ P_(P_2)),
Tbar=M⊕D_1⊕D_2.
```

The source module E_3 has the actual R-module restriction

```
E_3|R=(U/T_0)⊕P_2^3⊕P_1^3,
U=P_0,x⊕P_0,y⊕P_1,z,
T_0=span{tau_0,tau_1,tau_2},
tau_0=(-ac,0,d),
tau_1=(ad,-ac,0),
tau_2=(0,ad,0).
```

The first three summands in the buffer are labelled q_0,q_1,q_2.
The class s=xac=zd in U/T_0 is a nonzero S_2 vector. Define the
actual R-map

```
g:P_2→E_3,       g(e_2)=q_0+s.                    (1)
```

Its image is in the annihilator of the square-zero evaluation ideal,
so (1) is B-linear from the inflated P_2. Projection onto the q_0
buffer coordinate is an R-linear left inverse. Hence g is monic as a
B-map, although that projection is not asserted to be B-linear.
Consequently H(g) is a monomorphism of Lambda-projectives. Put

```
Delta=coker(P_(P_2) --H(g)→ P_(E_3)).              (2)
```

The source quotient rho:E_3→X=rad_R P_2 sends g(e_2) to
z_22(epsilon^2). Thus the graph is not contained in the evaluation
action image. Its proposed lift into K_X is

```
P_2→K_X⊂E_3⊕Z,       e_2↦(q_0+xac,-ba').        (3)
```

The signs in (3) use the old approximation (rho,j):E_3⊕Z→X.
The old retraction sends (3) to the top quotient P_2→S_2. This is
the source-level reason for selecting this graph. No assertion that
the modified approximation terminates follows from it.

## 2. Exact restriction ranks along the graph

We use the already constructed quotient-aware Hom decomposition.
A map E_3→E_m is the sum of a canonical S=k[t]/t^6 intertwiner and
correction blocks. On the U_3 part, the only correction blocks that
can contribute are

```
Hom_R(X,U_m)  and  Hom_R(X,K_1^m),
K_1=rad_R P_1.                                    (4)
```

The blocks with source V_3=P_1^3 vanish on g. Since rho(g(e_2))
is epsilon^2 at vertex 2, evaluation of (4) on g is particularly
simple. Each unchanged coefficient row J_i contributes exactly its
epsilon^2 vector at vertex 2. The Y-valued maps extract a constant
coefficient and therefore contribute zero. The number of coefficient
rows in U_m is

```
n_m=2,4,6,6,6,6.                                 (5)
```

The K_1^m part contributes m independent coefficient-row vectors.
Hence the correction contribution to the restriction rank is n_m+m.
Its images lie in coefficient rows, so they are independent of the
directed-path and buffer vectors considered next.

Here is the complete canonical-intertwiner contribution. In the middle
column, each expression is taken in the indicated target quotient U_m.

| Target | Nonzero images of canonical intertwiners on g(e_2) | Rank |
|---|---|---:|
| E_1 | none | 0 |
| E_2 | s | 1 |
| E_3 | q_0+s, xad | 2 |
| E_4 | tau_0+yac | 1 |
| E_5 | tau_1 | 1 |
| E_6 | tau_2 | 1 |

For example, in E_3 one has t q_0=tau_0=0, t s=yac=xad,
and t^2s=0. For E_4 the minimal intertwiner is multiplication by
t, while tau_1 and tau_2 vanish in that quotient. For E_5 the
minimal intertwiner is t^2 and only tau_2 vanishes; for E_6 it is
t^3. The E_1 quotient kills both q_0 and s. The E_2 quotient
kills q_0 but retains s and kills ts. These statements use the
explicit quotient descriptions in inward-projective-buffer/ACTION.md.

For an old projective P_i, every map E_3→P_i restricts through
X, and evaluation at epsilon^2 has rank one. Combining this with
(4)–(5) gives the exact restriction-rank row in the retained order
P_0,P_1,P_2,E_1,...,E_6:

```
r_g=(1,1,1,3,7,11,11,12,13).                      (6)
```

Applying Hom from retained projectives to (2) gives the incoming
column

```
u_Delta=(24,29,43,38,76,114,143,172,201)^tr.       (7)
```

Applying Hom into a retained projective and using (6) gives the
outgoing row

```
v_Delta=(17,14,11,41,80,115,127,138,149).           (8)
```

Both formulas concern the actual Lambda-module Delta, rather than
only its class [P_(E_3)]−[P_(P_2)].

## 3. Endomorphisms and basicness

An endomorphism of Delta is represented by a chain map (a,b) with

```
a∈End_R(P_2),       b∈End_B(E_3),       bg=ga,
```

modulo the homotopies (hg,gh), h:E_3→P_2. We have

```
End_R(P_2)=k·1⊕J_22,       dim J_22=3,       J_22^2=0.
```

For a radical a∈J_22, the vector ga is just q_0a, since s is a
simple terminal vector. By Section 2, the intersection of g End(P_2)
with the restriction image End(E_3)g is exactly

```
k·g ⊕ k·(q_0 z_22(epsilon^2)).                    (9)
```

The scalar restriction tg=xad cannot belong to g End(P_2), and
the correction blocks supply only epsilon^2 in the q_0 coefficient
row. Thus the allowable a form k·1⊕k·z_22(epsilon^2), of dimension
two. The kernel of restriction End(E_3)→Hom(P_2,E_3) has dimension
126−11=115. Since Hom(E_3,P_2) has dimension 12 and g is monic,
the homotopy space has dimension 12. It follows that

```
dim End_Lambda(Delta)=115+2−12=105.                (10)
```

The actual composites hg span exactly k·z_22(epsilon^2). Therefore
the stable endomorphism ring is k. Indeed a chain map with a=0
factors through the degree-zero projective, and any map factoring
through any projective admits a chain representative with a=0.
Quotienting the allowable a in (9) by the composites hg proves

```
underlineEnd_Lambda(Delta)=k.                      (11)
```

The presentation (2) is minimal: its two projectives are distinct
indecomposables, so H(g) is radical. Delta has no projective summand,
because such a summand would split from its indecomposable projective
cover P_(E_3). Equation (11) then implies that Delta is split
indecomposable. It differs from D_1,D_2 because their minimal
projective covers are P_(E_1),P_(P_2), respectively. It also differs
from every retained projective. Thus Tbar⊕Delta is basic with
twelve summands.

## 4. Cross maps with the paired quotients

All four cross spaces can be computed by actual chain maps between
the displayed length-one projective resolutions. We spell out the
restriction conditions to retain the map information.

A chain map D_1→Delta has a:P_Z→P_(P_2) and b:P_(E_1)→P_(E_3)
with bj_1=ga. The left side is zero, whereas g is monic. Thus a=0.
The 42-dimensional space of b is quotiented by the four-dimensional
homotopy space Hom(E_1,P_2), giving

```
dim Hom(D_1,Delta)=38.                            (12)
```

For D_2→Delta, restriction Hom(P_2,E_3)i_2 has rank nine.
The one-dimensional space g Hom(Z,P_2) lies in this image because
it is generated by gi_2. The chain-map space therefore has dimension
47−9+1=39; the homotopy space End(P_2) has dimension four. Hence

```
dim Hom(D_2,Delta)=35.                            (13)
```

In the reverse direction Delta→D_1, the image j_1 Hom(P_2,Z)
is the nonzero socle vector in the Y summand of U_1. It is disjoint
from Hom(E_3,E_1)g, whose rank-three image consists entirely of
coefficient-row vectors. Thus the chain map on the kernels must be
zero. Subtracting the four-dimensional homotopy space Hom(E_3,Z)
from the 44−3 dimensional restriction kernel gives

```
dim Hom(Delta,D_1)=37.                            (14)
```

Finally Hom(E_3,P_2)g and i_2 Hom(P_2,Z) are the same
one-dimensional space, spanned by z_22(epsilon^2). The chain-map
space for Delta→D_2 has dimension 12, and its homotopy space has
dimension four. Therefore

```
dim Hom(Delta,D_2)=8.                             (15)
```

These proofs also exhibit representatives by lifting to the two
projective terms. They do not assume exactness of a Hom functor on
an unverified approximation sequence.

## 5. Actual ordinary algebra and its determinant

Let Abar=End_Lambda(Tbar), whose exact Hom-Cartan matrix Hbar is in
2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md. It is basic of dimension 6444 and determinant
−1. The new algebra is

```
Agraph=End_Lambda(Tbar⊕Delta).                     (16)
```

A concrete finite multiplication model for (16) is the degree-zero
chain maps modulo homotopy on the nine retained projectives and the
three complexes

```
[P_Z→P_(E_1)],    [P_Z→P_(P_2)],    [P_(P_2)→P_(E_3)],
```

with the first terms in degree −1 and the indicated actual maps
j_1,i_2,g. Composition is ordinary composition of those chain maps.
These are projective resolutions of the three actual modules, so
their degree-zero homotopy-category Hom spaces are their ordinary
module Hom spaces. Higher Ext groups are not discarded or assumed
zero in making this ordinary endomorphism algebra.

Equations (7)–(8),(10),(12)–(15) give its complete exact Hom-Cartan
matrix by bordering Hbar with

```
column=(24,29,43,38,76,114,143,172,201,38,35)^tr,
row   =(17,14,11,41,80,115,127,138,149,37,8),
diagonal=105.                                     (17)
```

There is an integral determinant reduction with no matrix inversion.
The incoming column in (17) is exactly the E_3 column of Hbar minus
its P_2 column, including the D_1,D_2 rows by (12)–(13). Subtract
that combination from the last column of the complete matrix. Its
first eleven entries become zero and its last entry becomes

```
105−Hom(Delta,P_(E_3))+Hom(Delta,P_(P_2))
 =105−115+11=1.
```

Consequently

```
det C(Agraph)=det Hbar=−1.                         (18)
```

The entries in (17) sum to 913+737+105, so

```
dim_k Agraph=6444+913+737+105=8199.                (19)
```

Basicness was proved in Section 3. All calculations use actual
coefficient maps and dimensions valid over every field; the proofs
introduce no exceptional characteristic. The source graph changes
the prior retraction interaction, but neither (18) nor that change
establishes finite global dimension. The remaining kernel problem
is deliberately separate from this completed Hom/Cartan construction.
