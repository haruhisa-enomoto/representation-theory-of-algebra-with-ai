# Hom spaces and basic Cartan determinant of the relative S³ chain

Date: 2026-10-24T14:56:19+09:00
Agent: /root/geometric_orientation (constructing); /root (recording)

Status: `proved/agent`, arbitrary field, no independent audit or owner
check. No computation. The relative evaluation construction was proposed
by `/root`. Its S-module restrictions and truncation maps are constructing
inputs from `/root/graded_realization`, `2026-10-24-145619-relative-source-tensor-actions-and-the-strict-lift-obstruction.md` in this directory;
they are used with that provenance, not independently audited here.

The actual basic endomorphism algebra in this note has six simples,
dimension 667 and Cartan determinant −8. Scalar multiplication by t
factors through shorter truncations, but a different new-vertex loop
remains. These facts are separate from the old-simple recurrence proved
in the source note.

## 1. Actual source data and action images

Keep the A38 algebra R. Write X=rad P_2 and

```
U=P_0²⊕P_1,       ρ=(v,εv,u):U→X,
A(x,y,z)=(az,x,0),       S=k[t]/(t³),       t=A.
```

The map ρ is S-linear when t acts on X by coefficient ε. Put
I=ker ρ, D=S⊗S_1, V=S⊗P_1, and

```
B=R⋉Hom_S(D,I),       E=U⊕V,
(u,v)θ=(θ(f(v)),0).
```

For l=1,2,3 set S_l=S/(t^l), U_l=U/t^lU, V_l=S_l⊗P_1,
X_l=X/t^lX and E_l=E/t^lE. Because D is free of rank one as a
left S-module, Hom_S(D,I) identifies with I; the action is evaluation
of a scalar in S_l on an element of I, followed by passage to U_l.

The supplied source calculation gives injective I/t^lI→U_l. Its
image J_l is the common action image, and U_l/J_l=X_l. The action
of S_l on J_l is faithful. One direct witness for this last fact is

```
ζ=(-ac,0,d)∈I,
Aζ=(ad,−ac,0),       A²ζ=(0,ad,0).
```

For l=1, ζ has nonzero third component, unlike every element of
AU; for l=2, Aζ has nonzero first component, unlike every element
of A²U; for l=3, A²ζ≠0. Thus t^(l−1) does not annihilate the
action image, proving faithfulness over the truncated polynomial ring.
Consequently

```
ann_M E_l=U_l⊕K_l,       K_l=S_l⊗K,       K=rad P_1.
```

## 2. The reusable Hom decomposition

For l,m∈{1,2,3}, the following is a natural vector-space direct sum:

```
Hom_B(E_l,E_m)
 =Hom_S(S_l,S_m)
  ⊕Hom_R(X_l,U_m) ⊕Hom_R(V_l,K_m)
  ⊕Hom_R(V_l,U_m) ⊕Hom_R(X_l,K_m).                   (1)
```

No projectivity of U_l or U_m is assumed. To prove (1), write an
R-map in blocks a,b,c,d relative to U_l⊕V_l and U_m⊕V_m.
Commutation with evaluation first forces c to kill J_l and have
image in K_m, while b is arbitrary. It also forces d to induce a
map d_D:S_l→S_m on the simple-top blocks. Put s=d_D(1). Evaluation
on every i∈I gives

```
a(i mod t^lU)=s i mod t^mU.
```

Evaluating this same formula on t^j i gives d_D(t^j)=t^j s,
because the target action is faithful. Evaluating at t^l i forces
t^l s=0 in S_m. Thus d_D is the S-linear map given by multiplication
by s, and the canonical multiplication maps U_l→U_m and V_l→V_m
lift it. After subtracting them, a factors through X_l, d has image
in K_m, and c factors through X_l with image in K_m. These are the
four independent remaining blocks in (1).

For old projectives,

```
Hom_B(P_i,E_l)=Hom_R(P_i,U_l⊕K_l),
Hom_B(E_l,P_i)=Hom_R(V_l⊕X_l,P_i).                   (2)
```

The latter uses E_l/E_lM=X_l⊕V_l.

## 3. Evaluating all terms from the source modules

Put Y=P_0/aP_1. It has basis e_0,b,ba', with only the b,a' path
actions nonzero. The supplied restrictions are

```
U_1=Y⊕P_1,
U_2=P_0⊕Y⊕P_1,
U_3=P_0²⊕P_1.                                      (3)
```

The X_l representations have vertex spaces

```
(εS)/(εt^lS),       S_l,       S_l;
```

a sends εr to εr, a'=id, c=t, d=t², and b,J act by zero.
Their dimension vectors are (1,1,1),(2,2,2),(2,3,3).
Since a' surjects onto the vertex-2 space,
Hom_R(X_l,S_2)=0. A map X_l into a full coefficient row J_i is
specified by multiplication by an element of t^(3−l)S on the last
two spaces; the a-equation determines the first space. It has
dimension l. The same statement for target X is supplied in 2026-10-24-145619-relative-source-tensor-actions-and-the-strict-lift-obstruction.md.

The J-annihilators of the old projectives consist of their coefficient
rows and, for P_0,P_1, two extra S_2 summands. The latter receive no
maps from X_l. It follows that

```
dim Hom_R(X_l,P_i)=l for every i,
dim Hom_R(X_l,K)=l.
```

A map X_l→Y has zero vertex-0 component: its b-equation forces
this, since b acts injectively from Y_0 to Y_1 and vanishes on X_l.
Its last two components are the same constant-term functional on S_l,
because a'=id and c=t. Thus Hom_R(X_l,Y)=k; its image is rad Y.
Equations (3) now give

```
dim Hom_R(X_l,U_m)=ml+δ_(m<3).
```

The remaining terms in (1) are

```
dim Hom_R(V_l,K_m)=3lm,
dim Hom_R(V_l,U_m)=l·(5,10,14)_m,
dim Hom_R(X_l,K_m)=lm,
dim Hom_S(S_l,S_m)=min(l,m).
```

Therefore the new-to-new Hom block is

```
[[12,22,30],
 [22,43,60],
 [32,63,90]].                                       (4)
```

## 4. Basicization is exact: there are no old summands to remove

Every map X_l→P_i has image in rad P_i. This follows also from
projective-freeness: dim X_l≤8 whereas every old indecomposable
projective has dimension at least 9, so no X_l can surject onto P_i.
Every proper submodule of an indecomposable projective is contained
in its radical.

Suppose an old projective P_i split from E_l. Compose its inclusion
and projection. The inclusion has V_l-component in K_l⊂rad V_l,
because P_i is inflated. The projection has U_l-component factoring
through X_l, because it kills J_l. Thus their composite has image
in rad P_i: its U_l part does by the preceding paragraph, and its
V_l part does because any map V_l→P_i sends rad V_l into rad P_i.
It cannot be the identity. Hence E_l has no old projective summand.

Modulo maps through old projectives, the first three correction
blocks in (1) vanish except for the maps X_l→Y inside U_m when
m=1,2. The lower-left block vanishes as well: all maps X_l→K
factor through X_l→X⊂P_2 followed by a':P_2→K. Maps X_l→Y do
not factor through a projective, because their images are nonzero,
all maps X_l into old projectives have image in J, and J annihilates Y.

Thus the new quotient category is End_S(S_1⊕S_2⊕S_3) plus the
six one-dimensional spaces η_lm, l=1,2,3 and m=1,2, represented
by X_l→rad Y⊂U_m. Their ideal has square zero: U_m→X_m kills
rad Y, in both occurrences of Y in (3). Each diagonal quotient is
therefore the local ring End_S(S_l) extended by a nilpotent ideal.
So E_l is one new indecomposable plus old projectives; the latter
have already been excluded. The three are distinct because their
further coefficient quotient is the three distinct S_l. All residue
endomorphism fields are k. Hence G=R⊕E_1⊕E_2⊕E_3 is basic.

## 5. Full Cartan matrix and the surviving loop

In source-row Hom convention and order P_0,P_1,P_2,E_1,E_2,E_3,
equations (2)–(4) give

```
H = [[ 4, 3, 2, 7,14,20],
     [ 5, 4, 3, 8,16,23],
     [ 7, 6, 4,13,26,38],
     [ 6, 5, 4,12,22,30],
     [12,10, 8,22,43,60],
     [18,15,12,32,63,90]].                           (5)
```

Its entries sum to 667. The old block has determinant −1; its Schur
complement is

```
[[3,4,4],
 [4,7,8],
 [5,9,12]],                                         (6)
```

of determinant 8. For example the first new-to-old row times the
inverse old block is (−1,2,0), and the other two are its multiples.
Thus det H=−8. Basicization does not change this result because all
six displayed summands are already distinct split indecomposables.

Scalar multiplication by t factors through adjacent truncations:
t on E_2 factors E_2→E_1→E_2 and t on E_3 factors E_3→E_2→E_3.
These are maps between different indecomposables, so they put the
scalar t-endomorphisms in the square of the radical. No monomorphism
of the multiplication-by-t map is asserted.

There is nevertheless a different loop, η_11. Its actual map is

```
E_1→X_1→rad Y⊂U_1→E_1.
```

The quotient X_1=S_0⊕(a'-path module) maps its a'-path summand
isomorphically onto rad Y. To see that η_11 is not in rad², in
the quotient category above all η_lm with l>1 factor η_1m through
the canonical quotient E_l→E_1, and all η_l2 factor through
E_1→E_2 given by t after η_l1. Conversely, every radical
coefficient map into E_1 kills the Y_2 image, and every radical
coefficient map out of E_1 kills the constant-term functional used
by η_l1. Hence η_11 cannot be such a product. The η ideal itself
has square zero. Old-projective factorizations are also in the
square of the full radical. Thus this is an actual new-vertex loop.

The scalar S-loop has been factored, but the nonprojective quotient
U_1 has supplied another loop. This map-level explanation is
consistent with the determinant −8 and with the separate old-simple
recurrence in 2026-10-24-145619-relative-source-tensor-actions-and-the-strict-lift-obstruction.md; neither of those is being independently
audited here.

## Canonical implications

The displayed strict source-tensor algebra has actual basic Cartan determinant -8 and a residual non-scalar loop. Its Hom formula identifies the image module later adjoined to the inward-buffer construction.
