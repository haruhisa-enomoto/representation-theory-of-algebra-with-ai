# Three relation graphs retain the negative determinant jointly

Date: 2026-10-24T15:40:41+09:00
Agent: `/root/geometric_orientation`
Status: `proved/agent`, every field, no independent audit or owner check.
No computational search or resolution bound is used.

Provenance: `/root` selected the three actual graphs to interact with
the old U relation and the constant-layer c,d relations, and proposed
the residual-Hom interpretation of their Schur complement. The
source modules are the previously constructed inward buffer. This
note proves the new graph restriction ranks, basicness, cross Hom
spaces, and the determinant identity. Other agents own the actual
approximation kernels; no finite-global-dimension conclusion is made.

The joint endomorphism algebra is basic with fourteen simples,
dimension 12148, and Cartan determinant −1.

## 1. Three specified monomorphisms

Use Lambda, M, D_1,D_2 and Tbar=M⊕D_1⊕D_2 from
2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md. The retained nine projectives are P_X=H(X)
for X=P_0,P_1,P_2,E_1,...,E_6. Put P=P_(P_2), Q=P_(E_3).

The actual E_3 has U-part (U/T_0)⊕P_2^3 and V-part
P_1^3, with constant V layer labelled zero. Let q_0 be the first
buffer P_2 generator, and s=xac=zd in U/T_0 as in
2026-10-24-154041-a-relation-graph-cokernel-preserves-the-negative-determinant.md. Define

```
g_u(e_2)=q_0+s,
g_c(e_2)=q_0+c^(V,0),
g_d(e_2)=q_0+d^(V,0).                             (1)
```

All three maps P_2→E_3 are B-linear: their displayed values lie
in ann_M E_3. All are monic because their q_0 coordinate is the
identity on P_2. Define actual right Lambda-modules

```
Delta_i=coker(P --H(g_i)→ Q),       i=u,c,d.        (2)
```

The parent selected this finite family to address three known
relation directions. Nothing here asserts that it includes every
later approximation defect.

## 2. Restriction ranks for the c and d graphs

The u-graph ranks are established in 2026-10-24-154041-a-relation-graph-cokernel-preserves-the-negative-determinant.md. For the
other two graphs the U component q_0 maps to zero in X. Thus the
correction blocks with source X make no contribution on (1).
Only the blocks with source V_3 contribute, besides the canonical
S-intertwiners.

For e=c or d, their correction images at a target E_m are precisely

```
U_m e_1·e  ⊕  (K_1 e_1·e)^m,
K_1=rad_R P_1.                                    (3)
```

The constant source V layer is enough to obtain every vector in
(3). The two pieces occur in the target U and V coordinates,
respectively. Their dimensions are

```
dim K_1 e_1 c=2,       dim K_1 e_1 d=1,

dim U_m e_1 c = (5,11,17,17,17,17),
dim U_m e_1 d = (2, 6,10,10,10,11).               (4)
```

Here is the actual multiplication accounting for these numbers.
Before quotienting the old projectives,

```
dim P_0 e_1 c=4,       dim P_0 e_1 d=3,
dim P_1 e_1 c=3,       dim P_1 e_1 d=2,
dim P_2 e_1 c=2,       dim P_2 e_1 d=1.
```

For P_0 the c images span ac together with all three coefficient
vectors in J_02, because bc=z_02(1) and right multiplication by c
on J is epsilon. The d images span ad,z_02(1),z_02(epsilon^2).
For P_1 the directed vector is c or d, together with the epsilon
or epsilon^2 coefficient image. P_2 has only the coefficient image.
The Y summands have zero c and d images.

In U_1, quotienting P_1 by dR removes its d vector but not its
c vector, giving 5 and 2 after the buffer P_2 is included. In
U_2, the relation subspace span{(ad,0),(-ac,d)} meets the c-image
trivially and meets the d-image in the single vector (ad,0).
Together with Y and two buffer copies this gives 11 and 6. In
U_3 the span of tau_0,tau_1,tau_2 meets the c-image trivially and
the d-image in k tau_2. The same d intersection occurs for the
U_4 and U_5 quotients, and disappears in U_6. This proves (4)
from the actual source maps over every field.

Every canonical intertwiner S_3→S_m contributes its own nonzero
translate of c or d in the target V part. These min(3,m) vectors
are independent of (3), since (3)'s V entries lie in J. They are
also mutually independent, by their V degrees. Thus the exact
restriction-rank rows, in retained order P_0,P_1,P_2,E_1,...,E_6,
are

```
r_u=(1,1,1,3,7,11,11,12,13),
r_c=(4,3,2,8,17,26,28,30,32),
r_d=(3,2,1,4,10,16,17,18,20).                     (5)
```

For the first three entries use the same products P_i e_1 c,d:
maps E_3→P_i have arbitrary V-source blocks, whereas their
X-source blocks kill q_0.

Consequently the three outgoing rows to retained projectives are

```
v_u=(17,14,11,41,80,115,127,138,149),
v_c=(14,12,10,36,70,100,110,120,130),
v_d=(15,13,11,40,77,110,121,132,142).              (6)
```

Their common incoming column is

```
u=(24,29,43,38,76,114,143,172,201)^tr,             (7)
```

because every sequence (2) is exact and the retained objects are
Lambda-projective.

## 3. The actual kernel-endomorphism comparison

Put z_j=z_22(epsilon^j), j=0,1,2. Then

```
End(P)=k·1⊕span{z_0,z_1,z_2},
span{z_0,z_1,z_2}^2=0.
```

For every i and every a in this radical, g_i a=q_0a. The added
terminal vector s,c,d is killed by a. Let

```
B_i={h g_i : h∈Hom_B(E_3,P_2)}⊂End(P).
```

The actual evaluation calculations give

```
B_u=k z_2,
B_c=k z_1⊕k z_2,
B_d=k z_2.                                        (8)
```

For each pair i,j, let

```
A_ij={a∈End(P) : g_j a=b g_i for some b∈End_B(E_3)}.
```

Its radical part is exactly B_i, independently of j. To see this,
one must hit the vector q_0a by a restriction along g_i. For the
u graph, the X-source correction evaluates at epsilon^2. For the
c or d graph, the V-source correction gives q_0 epsilon R or
q_0 epsilon^2 R. Canonical intertwiners cannot contribute an
additional radical q_0 coefficient: their nonzero directed-path or
V components cannot be cancelled by these corrections.

A nonzero scalar part occurs precisely when i=j. For c and d,
the constant V component of a canonical intertwiner preserves the
c or d direction. All correction contributions there lie in J;
they cannot change one direction to the other or remove it in
order to reach g_u. Starting from g_u, no restriction has a
terminal c or d component in V. To reach q_0 with nonzero scalar
coefficient also requires a canonical intertwiner with nonzero
constant term, so a correction-only map cannot evade this argument.
We have proved

```
A_ii=k·1⊕B_i,
A_ij=B_i                    (i≠j).                (9)
```

This is the map-level separation between the three graphs.

For completeness, the general chain-map dimension identity used
here is

```
dim Hom(Delta_i,Delta_j)
 =dim ker[End(Q)→Hom(P,Q), b↦b g_i]
   +dim A_ij−dim Hom(Q,P).                         (10)
```

The first two terms count pairs (a,b) with bg_i=g_j a. The last
term is the homotopy space h↦(h g_i,g_j h), which is injective
because g_j is monic. In the present example dim End(Q)=126 and
dim Hom(Q,P)=12. Equations (5),(8)–(10) give the full graph Hom
block, with source rows and target columns ordered u,c,d:

```
H_graph=[[105,104,104],
         [ 90, 91, 90],
         [ 99, 99,100]].                          (11)
```

Moreover stable End(Delta_i)=A_ii/B_i=k. A chain map with zero
kernel component factors through Q; conversely, any map through a
projective has such a representative. This proves the stated stable
endomorphism identification, not merely its dimension.

Each Delta_i has indecomposable projective cover Q and no projective
summand. The stable endomorphism calculation makes it split
indecomposable. An isomorphism between two such cokernels would
lift to an isomorphism of their minimal projective resolutions, hence
would give a unit a∈A_ij. Equation (9) rules this out for i≠j.
Their covers also differ from those of D_1,D_2. Thus all fourteen
objects in Tbar⊕Delta_u⊕Delta_c⊕Delta_d are distinct split
indecomposables.

## 4. Cross maps with the paired quotients

For every graph, g_i i_2 is the same coefficient-row map
q_0 z_2. Therefore the calculation of incoming maps from D_1,D_2
in 2026-10-24-154041-a-relation-graph-cokernel-preserves-the-negative-determinant.md applies to each one:

```
dim Hom(D_1,Delta_i)=38,
dim Hom(D_2,Delta_i)=35.                           (12)
```

For reverse maps to D_1, the possible nonzero kernel component
would require the socle vector of the Y summand to lie in
Hom(E_3,E_1)g_i. It does not. For c,d the Y products by those
arrows are zero, and their canonical restrictions have no Y
component. Thus the kernel component is zero, giving

```
dim Hom(Delta_c,D_1)=44−8−4=32,
dim Hom(Delta_d,D_1)=44−4−4=36.                    (13)
```

Here four is dim Hom(E_3,Z), the homotopy space. For maps to D_2,
the possible kernel component gives the epsilon^2 endomorphism of
P_2. It belongs to each restriction image (8). Hence

```
dim Hom(Delta_c,D_2)=12−2+1−4=7,
dim Hom(Delta_d,D_2)=12−1+1−4=8.                   (14)
```

Together with the previously proved u row, the two extra columns
of the outgoing graph rows are

```
u:(37,8),       c:(32,7),       d:(36,8).           (15)
```

Equations (6)–(7),(11)–(12),(15), bordered onto the exact matrix
Hbar from 2026-10-24-152234-paired-projective-quotients-preserve-cartan-determinants.md, specify the entire fourteen-by-fourteen
Hom-Cartan matrix.

## 5. Why the joint residual is the identity

The full incoming column of each Delta_i on Tbar is the E_3
column minus the P_2 column, including the D_1,D_2 rows by (12).
Subtract this retained-column combination from each of the last
three columns. Their entries in the first eleven rows become zero.
In the remaining three rows the residual entry is

```
K_ij=Hom(Delta_i,Delta_j)
     −Hom(Delta_i,Q)+Hom(Delta_i,P).
```

Equivalently, the chain-map formula proves

```
K_ij=dim A_ij−dim B_i.                             (16)
```

Indeed Hom(Delta_i,Q) is the restriction kernel in (10), and
Hom(Delta_i,P) has dimension dim Hom(Q,P)−dim B_i. This proves
the parent's proposed interpretation directly from the actual maps.
Equation (9) now gives

```
K=I_3.
```

Thus for the actual ordinary algebra

```
A_rel=End_Lambda(Tbar⊕Delta_u⊕Delta_c⊕Delta_d)
```

one has

```
det C(A_rel)=det Hbar·det I_3=−1.                  (17)
```

No inverse Cartan matrix or rational arithmetic is required for
this determinant reduction. Its multiplication is explicitly the
degree-zero chain-map composition modulo homotopy on the retained
projectives, the two paired quotient resolutions, and the three
graph resolutions (2). These complexes resolve actual modules;
the construction does not assume that their higher Ext groups vanish.

The three incoming columns each sum to 913. Their outgoing rows
sum to 737,641,705, respectively, and the block (11) sums to 882.
Consequently

```
dim_k A_rel=6444+3·913+(737+641+705)+882=12148.
```

All signs and ranks above remain valid in every characteristic.
This completes the finite-dimensional source and determinant
construction. Whether the simultaneous graph operation removes the
actual homological recurrence is a separate question, not settled
by (17).
