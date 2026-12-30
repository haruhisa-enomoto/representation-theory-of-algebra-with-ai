# Scalar-center reduction and the boundary of central-thickening descent

Date: 2026-09-26T06:54:15+09:00
Agent: codex
Status: proved/agent, using the audited all-degree theorem in homological-implications:181
Scope: finite-dimensional algebras over each fixed field k

## Result and campaign consequence

The universal Auslander--Gorenstein conjecture over k is equivalent to
equality of the two canonical finite-grade supports on the following
restricted class of algebras E:

```text
E is basic and connected;
domdim E=infinity, d=0, and e union f=1;
Z(E)=k;
there is a primitive h in e intersection f with hEh=k.       (1)
```

Here the supports use LEFT modules: D(eE) is the finite-pd injective
sum, f labels the finite-id projectives, and d=pd_E D(eE). The supports
and their generator-cogenerator presentation are those of
[Claim 4's existing reduction](2026-09-26-050920-zero-parameter-support-reduction-through-generator-cogenerators.md).

This is an equivalent-strength restriction, not a proof of support
equality. It follows by placing an arbitrary Auslander--Reiten input
inside a one-point extension with center k, then applying the audited
three-fold construction and the existing generator-cogenerator reduction.
All modules used in the transfer are finite ordinary modules.

No algebra in (1) is free over a central truncated polynomial algebra
k[t]/(t^n) with n>=2. Consequently the
[formal-thickening descent](2026-09-26-063922-self-orthogonality-and-arc-under-formal-central-thickenings.md)
does not act directly on this universally sufficient class. An additional
replacement preserving a hypothetical obstruction is not ruled out here.

## A one-point extension preserving every finite ARC test

Use RIGHT modules until the final generator-cogenerator step. Let A be a
nonzero finite-dimensional k-algebra and set

```text
C = [ A  0 ],
    [ A  k ]
```

where the lower-left corner is the bimodule _k A_A. Write e for the old
diagonal idempotent and f for the new scalar idempotent. A right C-module
is a triple

```text
Z=(X,Y,alpha),  alpha:Y tensor_k A -> X,
```

with X a right A-module, Y a k-vector space, and alpha right A-linear.
Put j(X)=(X,0). The indecomposable projective types come from

```text
j(P), with P projective over A, and fC=(A,k,id).
```

The functor j is exact and fully faithful. It sends projective resolutions
to projective resolutions, and restriction to the old component is exact
and sends C-projectives to A-projectives. Thus

```text
pd_C j(M)=pd_A M,                                      (2)
```

including infinite projective dimension. The old-component adjunction,
applied to such a resolution, gives for all i>=0

```text
Ext_C^i(jM,jN) ~= Ext_A^i(M,N),
Ext_C^i(jM,fC) ~= Ext_A^i(M,A),
Ext_C^i(jM,C)  ~= Ext_A^i(M,A) direct_sum Ext_A^i(M,A).  (3)
```

These are vector-space identifications; no extra module structure is
needed below.

There is also a normal form for every C-module satisfying the first
regular-Ext vanishing:

```text
Ext_C^1(Z,C)=0
  <=> Z ~= j(K) direct_sum (fC)^r with Ext_A^1(K,A)=0,
      where r=dim_k Y.                                 (4)
```

To prove the forward implication, use the exact sequence

```text
0 -> j(Y tensor_k A) -> j(X) direct_sum (Y tensor_k fC)
  -> Z -> 0.                                          (5)
```

On old components its first map is a |-> (-alpha(a),a), and its second
map is (x,a) |-> x+alpha(a); the new component of the second map is the
identity on Y. Both j(Y tensor_k A) and Y tensor_k fC are projective.
Since Hom_C(fC,jA)=0, applying Hom_C(-,jA) to (5) yields the segment

```text
Hom_A(X,A) -> Hom_A(Y tensor_k A,A) -> Ext_C^1(Z,jA)
  -> Ext_A^1(X,A) -> 0.                                (6)
```

The first arrow is restriction along alpha, up to a harmless sign.
The hypothesis makes it onto. Lift the coordinate projections of the
free A-module Y tensor_k A through this arrow. Their combined lifts
give a retraction X->Y tensor_k A of alpha. Thus alpha splits, and

```text
X ~= (Y tensor_k A) direct_sum K,
Z ~= (Y tensor_k fC) direct_sum j(K).
```

Now (3) gives Ext_A^1(K,A)=0. It also proves the converse in (4).

For the normal form in (4), and every i>=1, equations (3) give

```text
Ext_C^i(Z,C) ~= Ext_A^i(K,A)^2,
Ext_C^i(Z,Z) ~= Ext_A^i(K,K) direct_sum Ext_A^i(K,A)^r.  (7)
```

Define ARC_q(A), for 1<=q<=infinity, to mean that every finite M with
Ext_A^i(M,M direct_sum A)=0 for 1<=i<=q is projective. Equations
(2), (4), and (7) prove the exact equivalence

```text
ARC_q(C) <=> ARC_q(A) for every 1<=q<=infinity.         (8)
```

More precisely, every indecomposable nonprojective module satisfying
those vanishing conditions over C is j(K), where K satisfies the same
conditions over A. This transfer needs neither algebraic closure nor
an assumption on characteristic.

## Center and a scalar primitive corner

The one-point extension satisfies

```text
Z(C)=k,  fCf=k,  dim_k C=2 dim_k A+1,  s(C)=s(A)+1.    (9)
```

Indeed, commuting with e and f forces a central element to be diagonal,
say (a,lambda), with a in Z(A) and lambda in k. Commutation with every
lower-left b in A then requires ba=lambda b. Taking b=1 gives
a=lambda 1. Conversely scalar elements are central. The corner fCf=k
makes f primitive. In particular C is connected; if A is basic, so is C.

Two elementary preservation facts will be used next.

First, if a finite right S-module V contains S as a direct summand,
then

```text
Z(End_S(V)) ~= Z(S).                                  (10)
```

A central endomorphism commutes with the projection to S, so its
restriction there is a central element of End_S(S), hence multiplication
by some z in Z(S). For every v in V, commute it with the map S->V
given by 1 |-> v. This forces its value on v to be vz. Conversely
right multiplication by a central z commutes with all S-endomorphisms.
The same assertion holds for left modules and for the opposite
endomorphism algebra. A basic additive generator containing a copy of
a basic regular module therefore satisfies (10) as well.

Second, for the three-fold algebra Gamma=T_3(C),

```text
Z(Gamma)=k,
q Gamma q=k                                           (11)
```

for q obtained by placing f in any one diagonal C-corner. In this
construction the diagonal is C^3, the cyclic corners (1,2),(2,3),(3,1)
are DC, and all products of two off-diagonal terms are zero. Commutation
with the three block idempotents forces a central element to be diagonal.
Equation (9) then makes its coordinates scalars, and commuting with each
nonzero DC corner makes all three scalars equal. The q-corner in (11)
is exactly fCf, so q is primitive.

## Carrying an arbitrary full ARC input to the restricted class

Let M be an arbitrary finite right A-module with

```text
Ext_A^{>0}(M,M direct_sum A)=0.                        (12)
```

By (3), j(M) satisfies the corresponding condition over C. Apply
Marczinzik's audited three-fold construction:

```text
Gamma=T_3(C),
X=j(M) tensor_C e_1 Gamma,
V=Gamma direct_sum X,
B=End_Gamma(V),                                       (13)
```

using ordinary composition in B. The exact all-degree theorem gives

```text
Gamma is self-injective,
domdim B=infinity,
Ext_B^{>0}(DB,B)=0,
B self-injective => j(M) projective => M projective.   (14)
```

The Ext in (14) is on the RIGHT. The load-bearing source is René
Marczinzik, *The Nakayama conjecture, Tachikawa's first conjecture and
derived equivalences*, supplied draft dated September 18, 2026,
Theorem 4.1, pp. 2--6. Its identity, conventions, and full proof audit
are preserved in
[homological-implications:181](../../homological-implications/notes/2026-09-18-184744-marczinzik-tachikawa-first-and-derived-equivalence-audit.md).
No assertion that Gamma is symmetric is used.

Equations (10)--(11) show that Z(B)=k. The summand q Gamma of V
defines a primitive projection p in B, and

```text
pBp ~= End_Gamma(q Gamma) ~= q Gamma q=k.              (15)
```

Moreover pB=Hom_Gamma(V,q Gamma) is projective-injective as a right
B-module. It is projective because q Gamma is a summand of V. It is
injective because q Gamma is an injective Gamma-module: since V
contains Gamma, Hom_Gamma(V,D Gamma) is the dual of a projective
left B-module, and q Gamma belongs to add(D Gamma).

Now switch to LEFT modules. Let R be a basic algebra Morita equivalent
to B^op, choosing primitive representatives so that the type just
identified is retained. Morita equivalence preserves the regular-dual
Ext vanishing, self-injectivity, and the center. It also preserves the
endomorphism ring and projective-injectivity of this distinguished
indecomposable. Thus

```text
Ext_R^{>0}(DR,R)=0,  Z(R)=k,
Ru is projective-injective and uRu=k                  (16)
```

for a primitive u of R. Regular modules and their duals are additive
generators of the projectives and injectives; this is why the Ext
condition is Morita invariant even if the original B was not basic.

Let N be the basic additive generator of add(R direct_sum DR), and put

```text
E=End_R(N)^op.                                        (17)
```

The existing generator-cogenerator reduction proves that E is basic,
has infinite dominant dimension, has d=0 and e union f=1, and satisfies

```text
e=f <=> R is self-injective.                          (18)
```

Here e selects projective R-summands of N and f selects injective
R-summands. Since N contains R, (10) and (16) give Z(E)=k, which also
makes E connected. The summand Ru occurs in both selected collections.
Its primitive projection h therefore lies in e intersection f, and

```text
hEh ~= End_R(Ru)^op ~= uRu=k.                         (19)
```

This proves every restriction in (1).

Suppose now that support equality holds for every algebra in (1).
Apply it to (17). Equations (18), (16), and (14) imply that M in (12)
is projective. Thus ARC holds for every finite-dimensional algebra over
the fixed field k, and the audited universal equivalence
[homological-implications:27](../../homological-implications/CLAIMS.md#27-self-injective-transport-and-universal-nakayama-equivalences)
implies universal Auslander--Gorenstein over k.

Conversely, universal Auslander--Gorenstein makes an algebra E in (1)
Iwanaga--Gorenstein. Infinite dominant dimension and a finite regular
injective coresolution then force E to be self-injective by splitting
backward from its last projective term. Its supports are both 1.
This proves the asserted equivalence.

## Why a nontrivial central thickening cannot occur here

Let O=k[t]/(t^n), n>=2, and let F be a nonzero finite-dimensional
algebra which is finite free as a module over a central unital copy of O.
Then O acts faithfully, so

```text
O embeds into Z(F).                                   (20)
```

In particular Z(F) is not k. There is also a separate corner obstruction.
For any idempotents a,b of F, the O-linear map

```text
F -> F,  x |-> axb
```

is an idempotent projection onto aFb. This corner is therefore a finite
projective O-module, hence free since O is local. Consequently

```text
n divides dim_k(aFb) for all idempotents a,b.          (21)
```

A primitive corner of dimension one excludes such a presentation even
without computing the center. This statement concerns actual corner
dimensions and does not require splitness or a Cartan-matrix convention.

If Lambda is a nonzero finite free central k[[t]]-algebra, then
Lambda/(t^n) is free over O, so both obstructions apply. Each of
Z(E)=k and (19) separately rules out this presentation for E in (1).
The trivial order E[[t]] represents E only at n=1 and supplies no
dimension descent. None of these statements excludes replacing E
by a different algebra before applying a central descent theorem;
preservation of a hypothetical obstruction in such a further step
would need its own proof.

## Canonical implications

- Claim 4's universally sufficient class can be restricted further to
  center k and a primitive k-corner in the intersection of its supports.
- The one-point extension gives an explicit all-field transfer preserving
  every finite ARC test, including the degree-one test, as well as full ARC.
- Claim 10 remains valid at its stated scope, but its nontrivial central
  presentation is absent from this universally sufficient class. The
  next universal step cannot simply infer such a presentation from the
  full homological hypotheses.
- The full Auslander--Gorenstein conjecture remains open in this campaign.
