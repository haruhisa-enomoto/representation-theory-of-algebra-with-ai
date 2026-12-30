# The old simple becomes a two-vertex module with a corrected second-kernel recurrence

Date: 2026-10-24T15:22:34+09:00
Agent: `/root/field_reductions`
Status: `proved/agent`, over every field; not independently audited or
owner-checked. No computation is used.

The mutation and its ordinary endomorphism algebra are the constructing
input of `/root/geometric_orientation` in [`2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md`](2026-10-24-152234-source-projective-mutation-retains-negative-determinant.md).
The original pullback, its maps, and its functor-level retraction are the
constructing input of `/root/graded_realization` in
[`OLD-SIMPLE-KERNEL.md`](2026-10-24-145619-a-new-simple-recurrence-after-inward-buffer-and-image-adjunction.md).
The parent proposed transporting the old simple through this mutation.
This note constructs the transport and its ordinary kernels. It does not
infer preservation of syzygies from derived equivalence.

## 1. Notation and the original exact maps

Write H=Hom_B(Gplus,-), Lambda=End_B(Gplus), and P_W=H(W) for
W in add(Gplus). Old R-projectives are denoted P0,P1,P2 without
an underscore. Put

```text
S=H(S2),   X=rad P2,
D=P_(E1) direct_sum P_(P2),
f=H(j1,i2):P_Z -> D,
C=coker f,                    c:D -> C,
T=(sum of the retained Lambda-projectives) direct_sum C,
A'=End_Lambda(T),              F=RHom_Lambda(T,-).
```

Right modules are used throughout, so Hom(T,-) acts by precomposition.
Here i2 sends b,ba' in Z to the epsilon-squared coefficient vectors
at positions (2,1),(2,2) in P2. The source construction proves that
T is a classical tilting module of projective dimension at most one.

Let a:E3->X be its canonical quotient, and let j:Z->X be i2 with
codomain restricted to X. The actual right approximation is

```text
q=(a,j):E3 direct_sum Z -> X.
```

Set KX=ker q and K=H(KX). The source gives the exact prefix

```text
0 -> K -> P_(E3) direct_sum P_Z -> P_(P2) -> S -> 0.       (1)
```

It also gives Lambda-maps s:S->K and p:K->S with ps=1. In the
underlying description

```text
KX|R=(P/T0) direct_sum P2^3 direct_sum P1^3,
P=rho^(-1)(jZ)=I+(ya)R,
T0=span{(-ac,0,d),(ad,-ac,0),(0,ad,0)},
```

the section sends the old S2 generator to (xac,-ba') in E3 direct_sum Z.
The retraction at old projective components extracts the sum of the
xac and zd coefficients. It is zero at the E_l and Z components.
This is the supplied functor-level retraction, not an asserted B-map
KX->S2.

## 2. The actual transported module

Apply Hom_Lambda(-,S) to 0->P_Z->D->C->0. Since S has just one
nonzero old-projective component, at P_(P2), and
Hom(P_Z,S)=Hom(P_(E1),S)=0, this gives

```text
Hom(C,S)=k,       Ext^1(C,S)=0.
```

All other positive Ext from summands of T vanish. Consequently F(S)
is the ordinary right A'-module

```text
N=Hom_Lambda(T,S).
```

It has one-dimensional components at the retained P_(P2) label and
the new C label, and zero at all other labels. Let p2:P_(P2)->S
be the old simple quotient. The generator sigma:C->S descends
the map (0,p2):D->S. If c2:P_(P2)->C is c on the second summand,
then

```text
sigma c2=p2.                                             (2)
```

Thus precomposition by c2 acts as the identity N_C->N_(P2).
More generally, a map P_(P2)->C is represented by a map into D;
its action on N is the top scalar of its P2-to-P2 component.
Endomorphisms at either supported vertex act by the corresponding
residue scalar.

Every map C->P_(P2) is represented by (v1,v2):D->P_(P2) with
v1 j1+v2 i2=0. Every E1->P2 map kills j1, by the source Hom
description. Hence v2 i2=0. Since i2 is nonzero and End(P2) is
local, v2 is radical, and its action on the top S2 is zero. All
opposite cross-actions on N therefore vanish. These formulas specify
the complete A'-action on N, not just its dimension vector.

In particular End_(A')(N)=k: an endomorphism has two scalars, and
(2) makes them equal. If s_2 and s_C denote the two A'-simples,
there is an actual nonsplit exact sequence

```text
0 -> s_2 -> N -> s_C -> 0.                               (3)
```

The map

```text
Q_C=Hom(T,C) --Hom(T,sigma)--> N                         (4)
```

is surjective: identity_C covers the C component and c2 covers
the retained P2 component. It is a projective cover. Indeed C is
a split indecomposable by the constructing mutation theorem, and
N has the single top s_C. This cover is not an isomorphism:
dim End(C)=33, whereas dim N_C=1. In particular N is nonprojective.

## 3. Splicing the old recurrence before applying Hom

Put L=ker sigma and M=P_(E1) direct_sum P_(E3). The map

```text
beta:M -> L,
beta(e1,e3)=c(e1, inclusion_X(a(e3)))                    (5)
```

is surjective. To see this, lift an element of L to (e1,x) in
P_(E1) direct_sum H(X). Lift x through H(q). Its P_Z component
can be absorbed in e1 using the relation f(P_Z)=0 in C.

The kernel is K, with injection

```text
kappa:K -> M,       (e3,z) |-> (-j1 z,e3).               (6)
```

The equation a(e3)+jz=0 and the relation c(j1 z,i2 z)=0
verify (6) directly. Therefore

```text
0 -> K --kappa--> M --beta--> L -> 0,
0 -> L -> C --sigma--> S -> 0.                          (7)
```

This replaces the old P_Z term by an exact sequence of actual
Lambda-modules. It does not yet give an A'-projective prefix:
Hom(T,beta) is not surjective.

## 4. The exact one-dimensional defect

The projective presentation of C identifies the defect as

```text
Ext^1(C,K)
 = Hom_B(Z,KX) /
   (Hom_B(E1,KX) j1 + Hom_B(P2,KX) i2).                 (8)
```

It is one-dimensional. Here are the maps and the quotient calculation.

Every Z->KX map lands in ann_M KX. Its components in P2^3
and K1^3 contribute six one-dimensional spaces. All six factor
through i2: use identity_P2 for a P2 component, and the map
P2->K1 given by a' for a K1 component.

There are three further directions in Hom_R(Z,P/T0), one for each
of the x,y,z coefficient rows. They send b,ba' to the epsilon-squared
coefficient vectors in that row. For completeness, the condition
rho(P) subset jZ forces the xa and z e1 coefficients at vertex 1
to vanish. The remaining possible path coefficients there are xb,yb,ya.
Multiplication by c sends the first two to independent constant
coefficient-row vectors and sends ya to the nonzero path class
yac=xad. Coefficient-row products by c are divisible by epsilon,
so these path contributions cannot cancel. Thus a Z-map has none
of these three path coefficients. Its coefficient-row images must
be killed by c, which leaves exactly epsilon-squared in each row.
The a' equation determines the vertex-2 images. This proves that
there are precisely these three directions.

The x-row direction factors through i2 by the element

```text
(xaa',0,-c) in P/T0.
```

Its rho-image is zero. The y-row direction factors through i2 by
the element (0,yaa',0), whose rho-image is j(ba'); in KX this
element has the required Z coordinate -ba'. The products by i2
kill that Z coordinate and give exactly the specified y-row map.

The z-row direction does not factor through i2. Such a factorization
would require a nonzero z a' coefficient in the image of the old
P2 generator. Its rho-image has a nonzero constant coefficient at
vertex 2, whereas rho(P) is contained in the epsilon-squared image
jZ. No other coordinate can cancel that constant coefficient.

Finally every map E1->KX kills j1. The source decomposition of
such maps is a scalar multiple of the canonical map r:E1->KX,
plus a zero-intertwiner correction into the annihilator. The map r
kills its Y summand, hence kills j1. A zero-intertwiner correction
factors through X1 direct_sum P1; j1 is killed by that quotient.
It also contributes zero to (8).

Thus Hom_B(Z,KX) has dimension nine, the denominator in (8) has
dimension eight, and

```text
Ext^1(C,K)=k[h_z].                                    (9)
```

Here h_z:Z->KX sends b,ba' into the z-row epsilon-squared
coefficient vectors of P/T0, with all other coordinates zero.
The supplied retraction kills this map:

```text
p H(h_z)=0.                                          (10)
```

Indeed these are coefficient-row vectors, while p extracts xac
and zd path coefficients.

Consequently the uncorrected image of (7) has a genuine defect.
The module Ext^1(T,K) is the simple s_C: it has dimension one
at C and zero at all retained projective labels. One has

```text
0 -> Hom(T,K) -> Q_(E1) direct_sum Q_(E3)
  -> Hom(T,L) -> s_C -> 0.                            (11)
```

This is the precise reason the old prefix cannot simply be called
the new ordinary projective resolution.

## 5. One explicit correction supplies an ordinary second kernel

Define the old-projective map

```text
ell:P2 -> E3,       e2 |-> z a' in U/T0.
```

Its image lies in the action annihilator, so it is a B-map. Define
g:D->M to be zero on P_(E1), and to be H(ell) into the E3
component on P_(P2). Then

```text
g f = kappa H(h_z).                                  (12)
```

It follows that beta g kills f and descends to an actual map

```text
alpha:C -> L,       alpha c=beta g.                    (13)
```

Equivalently its representative on D is zero on E1 and, on
P2, uses the coefficient endomorphism z22(1) with image in X.
The connecting homomorphism for the first sequence in (7) sends
alpha to the generator [h_z] of (9).

Let

```text
Kplus=ker[(beta,alpha):M direct_sum C -> L].           (14)
```

It has the following entirely explicit quotient model:

```text
Kplus = (K direct_sum D) /
        {(H(h_z)(z),f(z)) : z in P_Z},                (15)
```

where the map from the displayed direct sum to (14) is

```text
(k,d) |-> (kappa(k)-g(d), c(d)).                      (16)
```

Equations (12) and (13) prove that (16) lands in (14), is
surjective, and has exactly the relations in (15). In particular
there is an exact sequence 0->K->Kplus->C->0. Its extension
class is the nonzero class (9).

Nevertheless the old S summand survives this particular extension.
By (10), the formula

```text
pplus:Kplus -> S,       [k,d] |-> p(k)                 (17)
```

is a well-defined Lambda-map. The old section s:S->K, followed
by K->Kplus, is its section. Thus S is an actual direct summand
of Kplus. No claim that the whole extension Kplus splits is made.

The map Hom(T,M direct_sum C)->Hom(T,L) is surjective. At a
retained projective this follows from ordinary projectivity. At C,
the cokernel of Hom(C,M)->Hom(C,L) is (9), and alpha supplies
its generator. Therefore applying Hom(T,-) to (14) is exact.
Applying Hom(T,-) to the second sequence in (7) is also exact:
the map Hom(T,C)->N was shown surjective in Section 2.

Consequently there is an actual A'-projective prefix

```text
0 -> Hom(T,Kplus)
  -> Q_(E1) direct_sum Q_(E3) direct_sum Q_C
  -> Q_C -> N -> 0,                                  (18)
```

whose middle differential is induced by
M direct_sum C --(beta,alpha)--> L -> C. The split maps
in (17) give

```text
N is a direct summand of Hom(T,Kplus).                 (19)
```

All maps in (18) have now been specified over the ordinary algebra
A'. The extra Q_C term is essential to this construction; it repairs
the nonzero defect (11).

## 6. Consequence and scope

The nonprojective module N occurs as a direct summand of its second
projective kernel in (18). This implies pd_(A') N=infinity. Indeed,
if its projective dimension were a finite positive integer d, the
second kernel in any projective prefix would have projective
dimension at most max(d-2,0), which is incompatible with having N
as a direct summand. Minimality of the middle projective map is
unnecessary.

The mutation has therefore transported the old simple into the
explicit nonsplit length-two module (3), and its ordinary infinite
tail is still accessible by actual maps. The uncorrected transported
prefix acquires a nontrivial s_C defect, but that defect is annihilated
by the old retraction. Adding the single correction (13) recovers
the direct second-kernel recurrence. This is stronger than merely
knowing that singularity is preserved by the tilting equivalence.

No module is adjoined to T in this note, no further mutation is
proposed, and no termination claim is made for a changed source.
