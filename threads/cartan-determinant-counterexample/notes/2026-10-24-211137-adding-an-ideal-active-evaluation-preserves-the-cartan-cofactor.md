# Adding an ideal-active Z evaluation preserves the host cofactor

Date: 2026-10-24T21:11:37+09:00
Agent: /root/field_reductions

The enlargement and its refinement to the Z summand were proposed by /root.
Status: `proved/agent`, over Q; not independently audited or owner-checked.
The Hom formulas are symbolic module arguments. The displayed integer
column identity was checked on the canonical sixteen-by-sixteen Hom
matrix using exact SymPy arithmetic; no algebra or module operation
was implemented computationally, and no source search was performed.

This note constructs the new R-bimodule, its small actual tensor
products, and the modified coefficient objects F_i^+. These objects
are specified quotients of induced modules, not the full induced
generator. Their actual Hom matrix is a rank-one update with the
same nullvectors and cofactor as the old balanced host. A final
explicit map shows how the new ideal-active coefficient target can
lift the previously obstructed p operator. No sign or global-dimension
claim for a further adjunction is inferred without its own Hom maps.

## 1. The ideal-active target and the new bimodule

Use the fixed exterior source R and balanced B=R semidirect M.
Let Irow=(I,I,I)<=P1, where T=Q<x,y>/(x^2,y^2,xy+yx) and I=rad T.
Put

```text
D=P1/(Irow plus kc plus kd).                     (1)
```

The ordinary dimension vector is (1,2,2). It contains the coefficient
identity chain Q with basis d0,d1,d2, and two extra vectors g at
vertex1 and g' at vertex2. Its relevant actions are

```text
d0 a=d1, d1 a'=d2, g a'=g',
g z_1j(t)=epsilon(t)d_j,
g' z_2j(t)=epsilon(t)d_j when that coefficient position exists,
c,d act zero, and the coefficient row kills J_R. (2)
```

At position (2,0) the allowed parameter lies in I, so that particular
g' action is zero. In particular D is not annihilated by J_R. Its
J_R-annihilator is exactly Q. The scalar left-T action through the
augmentation commutes with these right-R maps.

The parent's initial larger bimodule was Hom_T(X,D). Since the target
left T action is scalar, it is

```text
Hom_k(X/IX,D)=D_k(X/IX) tensor_k D,
X/IX=S0^2 plus Z.                               (3)
```

Here D_k is vector-space duality, not the module D. The selected
refinement keeps only the Z summand:

```text
L=D_k Z tensor_k D=Hom_k(Z,D).                   (4)
```

The left R action is precomposition with the right R action on Z;
the right R action is postmultiplication on D. The two commute, so
(4) is an actual R-bimodule. It has dimension 2*5=10. Define the
ordinary square-zero extension

```text
B^+=R semidirect (M plus L).                     (5)
```

Both mixed products M L and L M, as well as M^2 and L^2, are zero.
The old B is a split subalgebra and quotient of B^+.

## 2. Actual tensor products of the relevant sources

For every finite right-R module V, ordinary duality gives

```text
V tensor_R L = D_k Hom_R(V,Z) tensor_k D.         (6)
```

This is a natural tensor-Hom identification; it makes no derived
exactness claim. The actual maps R0=rad P0->Z send a,b independently
to the generator of Z. They satisfy the projective-cover relations
because Z kills the coefficient ideal and c,d. Thus

```text
R0 tensor_R L=D_a plus D_b.                      (7)
```

In the explicit E presentation, every E->Z map kills h1,h2 and
sends p,q independently to the Z generator. The coefficient relations
kill h1, and qc=p z_12(1)+h2_2 then kills h2. Therefore

```text
E tensor_R L=D_p plus D_q, Q tensor_R L=0.       (8)
```

In particular the refined new bimodule has no h2 tensor channel by
itself. For comparison, the full bimodule in (3) would give
E tensor Hom_T(X,D)=D^4: the two additional components are the two
maps from E onto the S0 summands of X/IX. Those components are
deliberately absent in (4); the two constructions are not conflated.

Claim92's single-external-tensor theorem does not apply to a sign
conclusion here: its base is required to have finite global dimension,
whereas R is the fixed singular source, and the total added ideal in
(5) is M plus L. No absence of that theorem is taken as evidence of
finite global dimension.

## 3. The actual modified coefficient objects

For the five reduced balanced modules write

```text
F_i=U_i(first) plus O_i(second),
rho_i:O_i -> X_i,
pi_i:X_i -> Z
```

with pi_i the coefficient augmentation at vertices1,2 and zero at
vertex0. These are actual R-epimorphisms for all five X_i. Put

```text
F_i^+=F_i plus D_first.                          (9)
```

Keep the old M action on F_i and make it zero on D_first. Define the
new L action by

```text
(u,o,d) theta=(0,0,theta(pi_i rho_i(o))), theta in Hom_k(Z,D). (10)
```

It kills the first U_i and the appended D. The old action image lies
in the first U_i, so the two action ideals annihilate each other's
images. This proves associativity for (5). The image of L is all D,
because pi_i rho_i is onto and every linear Z->D map is available.

Consequently

```text
ann_(M+L) F_i^+=ann_M F_i plus D,
F_i^+/(M+L)F_i^+=F_i/MF_i=:D_i,
D_i=O_i plus X_i plus S2^(b_i), b=(1,3,3,3,3).   (11)
```

The first identity holds because the old annihilator already has
rho_i(o)=0, so it is also killed by L. These are specified evaluation
quotients of the canonical induction F_i tensor_B B^+, not equalities
with that full induced object. Formula (6) describes the larger
induction image; (10) retains the one quotient selected by pi_i rho_i.

Retain every old inflated G16 summand with both ideals acting zero,
and replace the five F_i by (9). Call the resulting list G16^+.

## 4. The complete new Hom comparison

An old B-map f:F_i->F_j has effective operator h:Q_i->Q_j from the
constructed old operator category, where
Q_i=T/I,T/I^2,T,T,T. Its map on X_i is h tensor X. If h is represented
by t in the target quotient, then

```text
pi_j (h tensor X)=epsilon(t) pi_i.               (12)
```

Zero-operator old corrections are killed by pi_j rho_j. Thus every
old f has the unique scalar lambda(f)=epsilon(t) in (12), and these
scalars compose multiplicatively.

Write a possible F_i^+->F_j^+ map in blocks with respect to F_i plus D.
Old M-compatibility makes its old block a B-map f; the block D->F_j
has image in ann_M F_j; the block F_i->D factors D_i. New L-compatibility
forces the block D->F_j to be zero, because the source L-image is all
D and target L-images have no old F_j component. It forces the D->D
block to be lambda(f) identity: evaluation at all maps Z->D and the
surjectivity of pi_i imply this equality on every vector of D. Conversely
these blocks always satisfy (10). The remaining F_i->D block is an
arbitrary R-map D_i->D. Hence

```text
Hom_(B^+)(F_i^+,F_j^+)
 = Hom_B(F_i,F_j) plus Hom_R(D_i,D).             (13)
```

The section f|->diag(f,lambda(f) identity_D) respects composition.
For an inflated V the same block equations give

```text
Hom_(B^+)(V,F_j^+)=Hom_B(V,F_j) plus Hom_R(V,D),
Hom_(B^+)(F_i^+,V)=Hom_B(F_i,V).                 (14)
```

In the second formula the D->V block must vanish because D is the
source L-image. In the first, every old V->F_j map already lands in
the old annihilator and so is killed by the new L action.

These formulas are actual Hom identifications. They do not assume
that induction preserves fullness, simples, or projectives.

## 5. The added column and basicness

Use the fixed order

```text
P0,P1,P2,F1,F2,F3,F4,F5,Z,Y,Axy,Z0,S2,S0,J,X.
```

The additional column u is h_B(G_i,D). The ordinary source counts are

```text
h(P0,D)=1, h(P1,D)=2, h(P2,D)=2,
h(Z,D)=1, h(Y,D)=0, h(Axy,D)=2, h(Z0,D)=1,
h(S2,D)=1, h(S0,D)=0, h(J,D)=1, h(X,D)=1.        (15)
```

For the coefficient-annihilated sources, maps land in ann_(J_R)D=Q.
The Y count is zero because a is injective at D0. The Axy,Z0 counts
come directly from their projective presentations: the target c,d
actions vanish, so their two and one vertex-zero generator images
are unrestricted. The projective counts are the dimension vector.

For the five old ordinary source lists,

```text
h(O_i,D)=(2,4,5,5,5), h(X_i,D)=1, h(S2,D)=1.
```

Indeed O_i are P1+Y^2, P1+Axy+Y, P1+P0^2+Z0,
P1+P0^3, P1+Axy+Z0. Formula (11) now gives

```text
u=(1,2,2,4,8,9,9,9,1,0,2,1,1,0,1,1)^tr,
sum(u)=51.                                      (16)
```

For an endomorphism ring of F_i^+, the kernel of the projection in
(13) to End_B(F_i) is square-zero. Its elements map F_i into D and
kill D. The old endomorphism ring is split local, so the new one is
split local too. The five dimensions are 61,149,183,187,177; they are
pairwise distinct, and the nonzero new action separates them from
the inflated summands. Thus G16^+ is a split basic sixteen-object list.

## 6. Exact cofactor and matrix comparison

Let e_F be the indicator column of the five F positions and H the
proved old source-row Hom matrix. Equations (13),(14) give exactly

```text
H^+=H+u e_F^tr.                                 (17)
```

The actual old matrix has the integer column identity

```text
u=-col(P1)+col(Z)+col(Z0)+2col(S2).
```

Equivalently, set v=-e_P1+e_Z+e_Z0+2e_S2. Then Hv=u and e_F^tr v=0,
so

```text
H^+=H(I+v e_F^tr),
(I+v e_F^tr)^(-1)=I-v e_F^tr,
det(I+v e_F^tr)=1.                              (18)
```

The identity was checked by exact substitution in the canonical H16
stored in `data/cartan-determinant-counterexample/2026-10-24-balanced-negative-adjunction-arithmetic.json`.
It is a sixteen-entry integer identity, not a new module computation.
The displayed vector v is a short exact witness.

The old right nullvector r has zero F coordinates, and its primitive
left nullvector l satisfies lu=alpha(D)=1-2+2-3+2=0. Hence both
nullvectors are unchanged. More strongly, if adj(H)=r l with the
old cofactor normalization, then (18) gives

```text
adj(H^+)=(I-v e_F^tr) adj(H)=r l.                (19)
```

Thus the cofactor remains exactly one, not merely a nonzero scalar.
The matrix has rank15 and determinant0, and its total dimension is

```text
9097+5*51=9352.                                 (20)
```

The new sixteen-object host is singular. A further actual module
adjunction must still establish its own incoming and outgoing borders;
(19) only supplies the correct orientation formula for that task.

## 7. The newly available coefficient correction

There is a useful actual source map for the parent's D-kernel successor.
Take the pushout W_D of W_y->E along Q_y<=D, identifying the radical
row y_h1 with the coefficient row of D. Give it the old M p-action
epsilon_row psi into that row and the new L p-action onto all D,
using E->Z that sends p to the Z generator and kills q,h2. These
are compatible quotient maps from E tensor(M plus L); the underlying
extension has kernel D and quotient E.

For every F_i^+ there is an actual map to this specified W_D:

```text
first old P1 generator |-> g in D,
second old P1 generator |-> p in W_D,
appended D_first |-> D by identity,
all old P0 coordinates and buffers |-> 0.        (21)
```

The maps descend to all five old quotient modules, since all removed
relations lie in the killed P0/buffer coordinates. For old M, the
coefficient relation g z_1j(t)=epsilon(t)y_h1,j matches the p-channel
augmentation, while g c=g d=0 matches the zero C,D outputs. For new
L, the identity on D_first matches the same Z evaluation on the
second P1 generator. All other generators give zero on both sides.
Thus (21) is B^+-linear.

Its composite to E and then rad P0 sends the second P1 generator
to a. This is the explicit noncoefficient source correction that
the previous ideal-annihilated target could not supply. The full
Hom/Cartan and kernel questions for a further chosen W are separate
constructing tasks; this note does not infer their answers from
(21).

## 8. The parent's D plus Z extension has the same comparison

The proof of Sections3--4 works for any fixed finite right-R target N
in place of D: take L_N=D_k Z tensor N, append one N to each F_i,
and evaluate through the same pi_i. Every old operator still induces
its augmentation scalar on Z, and evaluation at all Z->N maps forces
the appended diagonal block to be that scalar times identity_N.
No indecomposability assumption on N is used. The reverse N->old
block is forced to zero, and the correction ideal for an endomorphism
ring remains square-zero.

In particular, for the parent's subsequent target N=D plus Z, put

```text
F_i^{++}=F_i plus (D plus Z)_first,
B^{++}=R semidirect (M plus D_k Z tensor (D plus Z)).
```

Its host matrix is

```text
H^{++}=H+(u+col_H(Z))e_F^tr.                     (22)
```

The actual additional column and a short witness are

```text
u_N=(1,3,3,7,13,14,14,14,2,0,2,1,2,0,2,2)^tr,
sum(u_N)=80,
v_N=-e_P1+2e_Z+e_Z0+2e_S2,
Hv_N=u_N, e_F^tr v_N=0.                         (23)
```

Thus H^{++}=H(I+v_N e_F^tr), and the same argument as (19) preserves
both primitive nullvectors and the cofactor exactly. The host is
split basic with sixteen objects, dimensions of its five noninflated
objects 63,151,185,189,179, and total algebra dimension

```text
9097+5*80=9497.
```

It has rank15 and determinant0. These are exact host statements;
they do not compute any extra W column or infer the sign of its
adjunction.

## 9. The first-coefficient evaluation on two Y inputs

The following source calculation was supplied to the separate kernel
construction of `/root/graded_realization`. In F1 the actual ordinary
modules are

```text
U1=P1 plus Y_x plus Y_y plus P2,
O1=P1 plus Y_x plus Y_y,
X1=S0_x plus S0_y plus Z.
```

Restrict the source inputs to the two second Y summands, keeping the
whole first U1. Their tops are the x,y classes of I/I^2. The old
evaluation image modulo IA can be determined without any new Hom
formula. The left-T decomposition of A is the free part, the actual
I tensor Z part of the old kernel, and (T/I^2) tensor X.

Every T-map I->T has image in I, so its evaluations vanish modulo IA.
Every T-map I->T/I^2 also has radical image, and vanishes modulo IA.
On the remaining I tensor Z part, an endomorphism of I is a scalar
identity plus two socle maps. Explicitly, writing its values on x,y,
the x^2=y^2=0 and xy=-yx equations force

```text
x |-> lambda x+c z,
y |-> lambda y+d z,
z |-> lambda z.
```

Modulo IA the socle terms vanish. Hence the x and y input tops have
the same scalar evaluation into their respective first Z_x,Z_y
copies, with no cross terms. Right a' transports these two Z chains;
the other radical products of the first b copies lie in IA and vanish.

Consequently this submodule is the actual direct sum of two identical
modules T_Y and inflated P1 plus P2. Here

```text
T_Y=Y_first plus Y_second,
```

with the old M action from the second top into the first radical Z
specified above. The two coordinate inclusions and projections are
B-linear because the action never mixes x and y copies.

For the enlarged B^{++}, these second inputs are S0^2 under rho,
so the new Z evaluation is zero. The appended D plus Z is also
annihilated. Thus the actual submodule containing only these second
Y inputs has the decomposition

```text
T_Y^2 plus inflated P1 plus P2 plus D plus Z.     (24)
```

This is the precise source-action input for the separate kernel
proof. No periodicity or finite-global-dimension verdict follows
from (24) alone.

Finally canonical induction by itself is governed by the separate
[2026-10-24-211137-canonical-induction-retains-a-split-endomorphism-algebra-retract.md](2026-10-24-211137-canonical-induction-retains-a-split-endomorphism-algebra-retract.md),
constructed by `/root/graded_realization`. That source-retract
obstruction concerns the full induced list. The quotient objects
(9),(10) and their explicit Hom comparison are the operation treated
here.
