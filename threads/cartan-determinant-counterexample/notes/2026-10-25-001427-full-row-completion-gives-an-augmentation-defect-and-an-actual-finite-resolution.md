# Full coefficient-row completion and its augmentation defect

Date: 2026-10-25T00:14:27+09:00
Agent: /root/geometric_orientation
Recorded by: /root
Constructing attribution: `/root/geometric_orientation`.
Status: `proved/agent`, not independently audited or owner-checked.
All module and resolution calculations below are symbolic. A small exact
integer determinant calculation was used during construction; the determinant
also has the explicit row proof below. No module census or QPA calculation
is used.

This continues `2026-10-24-235531-balanced-evaluators-and-their-source-image-completions-always-return.md`, whose source, tensor,
and operator inputs retain the provenance recorded there. The parent
requested the actual frontier after both X and J1 are retained. The
triangular specialization uses `/root/graded_realization`'s source in
`2026-10-24-234621-a-hereditary-coefficient-algebra-and-its-balanced-simple-return.md`
and our constructed Hom maps in `2026-10-24-234621-direct-row-adjunction-retains-a-negative-unit-and-a-simple-return.md` beside it.
The frozen general return theorem is not changed.

## 1. A basic Cartan relation before the last row

Use the zero-left-c,d ordinary source over any field from the preceding
note, with augmented coefficient algebra T, I=ker epsilon, and

```text
X=(I,T,T), J1=(T,T,T), R0=rad P0,
G'=R_inflated + E_C + X,       H'=Hom_B(G',-).
```

Here E_C is any finite direct sum of unbuffered coefficient modules.
Direct sums need not be basic; choose actual indecomposable summands
when forming a basic Cartan matrix.

The preceding full-cover proof gives the H'-exact sequences

```text
0 -> H'(R0) -> H'(P0)+H'(X) -> H'(J1) -> 0,
0 -> H'(J1)+H'(S2)^2 -> H'(P1)^2 -> H'(R0) -> 0,
0 -> H'(X) -> H'(P2) -> H'(S2) -> 0.                         (1)
```

Their dimension vectors give the exact column relation

```text
-col(P0)+2col(P1)-2col(P2)+col(X)=0.                         (2)
```

Expand col(X) into its actual indecomposable summands, including their
multiplicities. This gives a relation in the BASIC Cartan matrix, not
an inference from a matrix with duplicate objects. The relation is
nonzero: X is annihilated by the coefficient ideal, while each P_i has
nonzero coefficient-ideal action. Thus X has no summand isomorphic to
any P_i, and the coefficient of P0 remains -1. Consequently

```text
det C(End_B(G')_basic)=0.                                    (3)
```

This strengthens the infinite-global-dimension conclusion for the
full-X completion; it applies to every finite coefficient family.

## 2. Exactly one new row and an actual augmentation-simple defect

Now retain J1 as well and write

```text
G''=G'+J1,       H=Hom_B(G'',-),       Lambda=End_B(G'').
```

There is exactly one new indecomposable isomorphism type contributed by
J1. To see this without a splitness assumption on the other coefficient
simples, choose a primitive decomposition of 1 in T. Exactly one
primitive idempotent f has epsilon(f)=1. If epsilon(e)=0, then
eI=eT, so the corresponding actual summands of X and J1 coincide:

```text
eX=(eI,eT,eT)=(eT,eT,eT)=eJ1.
```

The remaining summand fJ1 has local endomorphism ring fTf with residue
k under epsilon, and is split indecomposable. It cannot already lie
in add G'. Indeed, the full approximation P0+X->J1 from the preceding
note is split onto every nonaugmentation summand, but has no section
onto fJ1: maps through P0 have zero composite, while composites through
X have coefficient in I and hence zero augmentation. If fJ1 were in
add G', fullness would supply such a section. This also excludes any
hidden occurrence among the E_C summands.

Let

```text
D=coker[H(P0)+H(X) -> H(J1)].                               (4)
```

This is an actual simple Lambda-module. On every old G' summand its
value is zero by fullness. On J1 its value is

```text
End_R(J1) / [maps through P0+X] = T/I = k.
```

The coefficient of the identity at fJ1 is its sole nonzero basic
component. Thus it is the simple at the newly added augmentation row.

The ordinary sequences used in (1) remain H-exact except at the last
term of the first sequence, where the cokernel is D. Maps J1->R0 are
coefficient-valued and lift through a:P1->R0; also Hom(J1,S2)=0.
Splicing the three actual covers therefore gives a projective
resolution

```text
0 -> H(X)^2
  -> H(P2)^2+H(J1)
  -> H(P1)^2
  -> H(P0)+H(X)
  -> H(J1)
  -> D -> 0.                                               (5)
```

The maps into P1² use the coefficient graph t |-> (-xt,t) and the
two terminal sections (-z12(1),c),(-z12(y),d). The P2² components
cover these terminal simples, and the J1 component covers the
coefficient graph. The last kernel is X². This specifies (5) by actual
source maps, not only by its Euler class.

In the Grothendieck group of projective Lambda-modules, (5) gives

```text
[D]=-[H(P0)]+2[H(P1)]-2[H(P2)]+[H(X)].                     (6)
```

If C is the BASIC source-Hom Cartan matrix after completion and r is
the expanded coefficient vector on the right of (6), then

```text
C r=e_f,       r_f=0.                                      (7)
```

Before completion the corresponding relation was zero. Equation (7)
is the exact border mechanism; it alone does not determine the sign
of det C.

There is also a precise homological feature of the new simple. Apply
Hom_Lambda(-,D) to (5). It is k in projective degrees zero and three,
and zero in the other degrees, because D vanishes on P0,P1,P2,X
and has value k on J1. Hence

```text
Ext^i_Lambda(D,D)=k for i=0,3, and zero for all other i>=0.   (8)
```

In particular D has finite projective dimension at most four, with a
nonzero third self-extension. This is not an infinite-pd obstruction:
its square already lies in zero Ext degree six. It also explains why
the coefficient of the new projective in (6) is zero.

## 3. The actual triangular full completion

Take T to be upper triangular 2-by-2 matrices, with e=e11, f=e22,
n=e12, x=e, y=n, epsilon(f)=1. Put

```text
J_e=(eT,eT,eT),      Q=(kf,kf,kf),      Z=(0,kf,kf).
```

Then X=J_e+Z and J1=J_e+Q. With no E_C terms, the full basic
generator is

```text
G=P0+P1+P2+J_e+Z+Q.                                        (9)
```

All six are actual pairwise nonisomorphic split indecomposables.
The projectives have total dimensions 16,13,9; the last three have
dimensions 6,2,3 and scalar endomorphism rings. Their nonzero arrow
actions are those of the supplied triangular source.

The exact source-Hom matrix is

```text
       P0 P1 P2 Je Z Q
H6 = [[4, 3, 2, 2,0,1],
      [5, 4, 3, 2,1,1],
      [7, 6, 4, 2,1,1],
      [1, 1, 1, 1,0,0],
      [2, 2, 2, 1,1,1],
      [2, 2, 1, 1,0,1]].                                  (10)
```

The first five-object entries were constructed in
`2026-10-24-234621-direct-row-adjunction-retains-a-negative-unit-and-a-simple-return.md`. For the new column, evaluation gives
Hom(P_i,Q)=k, Hom(J_e,Q)=0, Hom(Z,Q)=k by the radical inclusion,
and End(Q)=k. For the new row, maps Q->P_i have coefficient images
t with te=tn=0. These form span(n,f) for P0,P1, but only kn for
P2 because its vertex-zero coefficient position is I=eT. This last
restriction is essential. The same argument gives Hom(Q,J_e)=k,
while Hom(Q,Z)=0 because a is onto in Q and the target vertex zero
is zero. These are the actual maps underlying (10).

The entries of (10) sum to 69. Replace row5 by row5-row6, obtaining
the unit vector at column3+column5, and then, equivalently, expand
the determinant multilinearly in that row. The column5 contribution
is -1 (the 5-by-5 minor with row5,column5 removed); the column3
contribution is 2. Thus det H6=1. Alternatively, successive exact
integer elimination gives det H6=1 directly. No nonbasic compressed
matrix is used.

The following sections prove that this actual 69-dimensional algebra
has global dimension exactly four. Thus the specified full completion
really removes the earlier tails, and restores the positive unit.

## 4. The five simpler vertex-simple covers

Write H=Hom_R(G,-) and let s_V be the simple top of H(V), for each
indecomposable V in (9). A displayed map into V is a radical right
add(G) approximation if it covers every nonisomorphism from the six
source objects. Its cokernel after H is then s_V.

For the old vertex 2, the actual inclusion X=J_e+Z->P2 is such an
approximation, with no kernel. Hence pd s_P2=1. The inflated module
H(S2) is this same simple: the three retained coefficient modules
have a' onto and therefore have no maps to S2.

For P0, the map (a,b):P1²->P0 has image R0 and kernel J1+S2².
It is full on the radical because all maps from J_e,Z,Q into R0
are coefficient-valued and lift through a. Since H(J1) is projective
and H(S2) has pd one, this gives pd s_P0<=3 and pd H(R0)<=2.

For P1, use

```text
P2_a' + P2_c + P2_d + Q -> P1,                              (11)
```

with images a',c,d and the f coefficient row. Its image is rad P1.
The first and fourth terms cover a'P2+Q, and their intersection is
the f-chain Z at vertices 1,2. The other two terms cover the
independent c,d simple directions with kernels X. Thus the kernel
of (11) is Z+X². Maps from J_e land in the e coefficient row and
factor the a' term. Maps from Z land in its n,f coefficient directions
and do likewise. A map from Q has n or f coefficient image: the n
part factors the a' term and the f part factors the Q term. Ordinary
projective sources lift. Hence (11) is full, and pd s_P1<=2.

For Z, the radical approximation is P1->Z, e1 |-> 1_Z. Its kernel
is J1+S2². Both Hom(J_e,Z) and Hom(Q,Z) vanish, and all ordinary
projective maps lift. Therefore pd s_Z<=3.

For Q, the radical approximation is

```text
P0+Z -> Q,                                                  (12)
```

given by the standard chain quotient and the radical inclusion.
Its kernel is R0, by the graph r |-> (r,-nu(r)), where
nu:R0->Z sends a,aa' to the chain basis and all other displayed
radical basis vectors to zero. Since Hom(J_e,Q)=0, (12) is full.
It follows that pd s_Q<=4.

## 5. The remaining J_e-simple and its exact kernel

Let q_j denote the basis of Q at vertex j. Define

```text
P0+Q -> J_e,
e0 |-> e,       q_j |-> n at vertex j.                      (13)
```

This is a radical approximation. The e image covers the e direction
of maps from ordinary projectives, and the Q term covers the n
direction at vertices zero and one. The n direction at vertex two
also occurs via ad in P0. Maps Z->J_e factor through Z->Q, and
End(J_e)=k. Thus every nonisomorphism from a retained source factors
through (13).

Its kernel decomposes literally as

```text
K_core direct_sum S2_delta,
K_core=J0+kb+kba'+kC inside P0,       C=ac-aa',
delta=(ad,-q_2).                                            (14)
```

The vector delta is annihilated by rad R and is outside the radical
of the displayed kernel, so its coordinate projection is an R-linear
retraction. The actions on K_core needed below are

```text
b a'=ba',       bc=z02(1),       bd=z02(n),
b z1j(t)=z0j(et),       ba' z2j(t)=z0j(et),
C z2j(t)=-z0j(t).                                          (15)
```

Consider the actual surjection

```text
P2_C + P1_b + Q_f -> K_core,
e2 |-> C,      e1 |-> b,      q_j |-> z0j(f).                (16)
```

It is full. The J_c-annihilator of K_core is exactly J0: a b
coefficient cannot annihilate J_c, and at vertex two a combination
lambda C+mu ba' has coefficient action (-lambda 1+mu e)t,
which vanishes only for lambda=mu=0. Thus maps J_e,Z,Q into K_core
have coefficient image. The e/n images from J_e and the n/f images
from Z lift through P2_C. For Q, its n image lifts through P2_C
and its f image lifts through the Q_f term. Projective sources lift
by surjectivity.

The kernel of (16) is the actual module J1+Z+S2². Its embeddings
are as follows; coefficient notation in each source projective is
understood at the current vertex:

```text
J1: t |-> (et,t,0),
Z:  1 at vertices1,2 |-> (f,0,q_j),
S2_c: (z22(1),c,0),
S2_d: (z22(n),d,0).                                        (17)
```

The vectors in (17) have zero image by (15). They form an R-direct
sum: the J1 action is the ordinary coefficient-row action, the Z
chain has only a' nonzero, and the two terminal vectors are simple.
They exhaust the kernel: at vertex zero its dimension is three and
its vectors are the J1 graph; at vertex one it is four-dimensional,
with the extra Z vector; at vertex two it is six-dimensional, with
the two additional terminal vectors. Hence (17) specifies the
entire exact kernel.

After H, the kernel in (17) has projective dimension at most one.
Thus pd H(K_core)<=2. Equations (13),(14) then give pd s_Je<=4.
All six simples now have projective dimension at most four.

## 6. Exact global dimension and the completion boundary

The bound is attained by s_Q. Splice (12), the full cover of R0,
and the projective covers of the two S2 terms. This gives

```text
0 -> H(X)^2
  -> H(P2)^2+H(J1)
  -> H(P1)^2
  -> H(P0)+H(Z)
  -> H(Q)
  -> s_Q -> 0.                                             (18)
```

Every differential in (18) is radical. Distinct displayed indecomposable
source types are nonisomorphic. The only repeated type in adjacent
degrees is J_e, occurring in X² and J1; the component of that
differential into J1 is zero, since X² is the kernel inside P2².
All remaining components are between nonisomorphic indecomposables.
Thus (18) is minimal and its last term is nonzero. It follows that

```text
gldim End_R(P0+P1+P2+J_e+Z+Q)=4,
dim=69,       number of simples=6,       det C=+1.           (19)
```

The full-row completion is therefore a genuine finite-resolution
operation in this exact triangular example. It does not furnish a
counterexample, and it does not prove that arbitrary coefficient
algebras or arbitrary E_C completions have positive determinant or
finite global dimension. General identities (2),(7),(8) remain the
structural information for that broader question.

## Canonical implications

This result changes the balanced-construction boundary only at the stated
scope. The complete source maps, conditional splitting hypotheses, and
ordinary finite-resolution example are distinct pieces of evidence; none
provides a CDC counterexample. The constructing-agent arguments remain
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `af93a9ef391a6c263a3e3eb8db2f4d6bae08803c187fb66f0e9f1ebbded591ac` before date, link, and
record normalization.
