# The active quotient and the first evaluator simple for the eleven-dimensional coefficient

Date: 2026-10-25T05:35:11+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`; not independently audited or owner-checked.
The parent supplied the new coefficient algebra. The field agent owns
its ordinary source, shared evaluator basicness, and Cartan matrix.
This note constructs the active quotient prefix and the next ordinary
carrier for that new source. It does not transfer an old return.

The source input is
`2026-10-25-053511-a-three-dimensional-coefficient-kernel-restores-the-negative-cartan-unit.md`.
The general quotient construction is in
`2026-10-25-051328-the-shared-action-quotient-has-an-actual-full-projective-prefix.md`.
The general arbitrary-domain correction is a separate constructing
input in
`2026-10-25-053300-arbitrary-common-domains-have-an-exact-active-quotient-kernel.md`.

## 1. The new coefficient and the exact scope

Work over Q. The same proof also works over GF(7), using the source
agent's explicit coefficient construction there; this is not an
assertion obtained by reduction of an unrecorded presentation.

Let T have vertices e,f,g,j,k, arrows

```text
e --a--> f,       g --zeta--> f,
f --c--> j,       f --h--> k,
zeta c=zeta h=0.
```

A basis is e,f,g,j,k,a,zeta,c,h,ac,ah. The augmentation selects f.
The specified two generators are

```text
x=2e+3j+4k+5g,
y=e+j+k+a+zeta+c+h.
```

Thus dim T=11, fT=span(f,c,h), Tf=span(f,a,zeta), and

```text
ker R_y=span(f-c-h, a-ac-ah, zeta),
fT intersect ker R_y=k(f-c-h),
{r:rx=ry=0}=k zeta.                                  (1)
```

In particular x-1 is invertible, the nonzero x eigenvalues are distinct,
and 1,x,f,h are independent. Also fTg=0, gT=kg+kzeta,
gx=5g, gy=zeta, and zeta x=zeta y=0. These literal properties are the
ones used below. The new ordinary algebra R has active terminal actions
f,h, and its standard projectives have dimension vectors

```text
P0=(12,13,15),       P1=(11,12,14),       P2=(10,11,12).
```

Retain B_b,V,V',T',A and the shared action with common nonzero domain
D=J_g^n, n>=1, exactly as in the supplied source. Thus

```text
E1=B_b+D,       E2'=V'+D,
G=R+Z+S2+A+E1+E2',       H=Hom_B(G,-).
```

The source proof supplies the split localness and distinctness of E1
and E2'. Their active cross map is

```text
tau:E2'->E1,       (v,d) |-> (j(v),d),
```

where j sends the complement generators to

```text
J_rest -> J_rest,
b* -> b-f_1,       B* -> ba'-f_2,
a* -> aa'-ac,      t* -> f_2,       s_N -> s_N.         (2)
```

## 2. The active quotient still has projective dimension one

The literal quotient Y=E1/tau(E2') is inflated, with

```text
Y=(fT, fT+k a_Y, (fT/kf)+k u_Y+k w_Y),
a_Y a'=a_Y c=u_Y,       a_Y d=w_Y,
Y=P1/[J_rest+kf_2+k(c-a')].                           (3)
```

Its dimension vector is (3,4,4). All the needed source lifts can be
constructed with this coefficient algebra as follows.

Projectives lift the ordinary epimorphism B_b->Y. A Z map would have
vertex-one value r in fT with rx,ry in kf. The diagonal x forces
r in kf, and fy=c+h then forces r=0. Every S2 map is a terminal
coefficient value and lifts. Every A map is its scalar row-and-head
map c->u_Y,d->w_Y plus terminal coefficient corrections; it lifts
through the actual inclusion A->B_b, c->ac,d->ad.

A map R0->Y is precisely

```text
a_path -> alpha a_Y+r,       b_path -> alpha f_1,
alpha in k,       r in fT.                            (4)
```

The alpha part is the first E1 quotient, while the r part lifts as
a coefficient map R0->B_b. A map T'->Y has row zero and is precisely

```text
b* -> r,       B* -> r mod kf,
t* -> rx mod kf,       a* -> v mod kf,
r in fT, ry=0,       v in fT arbitrary.               (5)
```

It lifts coefficientwise to B_b, or to P1. To obtain (5), the
coefficient products of a* have multiplier 1-f, while those of b*
have multiplier x. A possible directed image of a* would give a
row parameter in kh, and comparison at b* would require a scalar
multiple of f to equal a scalar multiple of hx=4h. Both vanish.
The remaining c,d relations are exactly (5).

Finally Hom(J_g,Y)=0. The vertex-one values r,v at g,zeta would obey

```text
5r-rx in kf,       vx in kf,
v-ry in kf,        vy in kf.
```

These force v=0 and ry=0. There is no eigenvalue-5 right x column in
fT, so r is in kf and then r=0. Thus all second-domain maps vanish.
This proves fullness of E1->Y on every summand of G, and gives

```text
0 -> H(E2') -> H(E1) -> H(Y) -> 0,
pd H(Y)=1.                                           (6)
```

For the equality, the nonzero map from the split indecomposable E1
is right minimal, and its nonzero kernel is a retained object. The
nonzero D-identity operator in tau is used literally; no annihilator-only
comparison has been substituted for (6).

## 3. The radical cover at the E1 vertex

Let i:P1->E1 send e1 to the ordinary a_N vector in B_b. Consider

```text
(i,tau):P1+E2' -> E1.                                (7)
```

Its image is all of E1 as an ordinary B-module: modulo tau(E2'),
it is the cyclic epimorphism P1->Y. Its ordinary kernel is, by
the graph pullback, exactly

```text
B_e+S2_f,       B_e=J_rest+k(c-a').                   (8)
```

Projection to P1 identifies the kernel with (8); its E2' coordinate
is the unique negative preimage under tau. The inverse is B-linear,
since (8) is killed by the evaluation ideal and the graph lies in
the annihilator of E2'.

The represented image of (7) is rad H(E1). To prove this sourcewise,
consider a map into E1 from each retained object. For an inflated
source, its composite to Y lifts P1 by the explicit maps above;
subtracting that lift leaves a map into tau(E2'). For E2' the same
argument applies because the lifts (5) can be taken in P1 and its
second-domain maps to Y are zero. For a radical endomorphism of E1,
the supplied full-evaluation formula gives a map through R0+D to
B_b. Its R0 part and its J_g parts factor the retained P1_a, by
their actual coefficient values. Hence every such radical map also
factors (7).

The two displayed components are minimal. The a_N head of i cannot
come through any E2' map: its composite to Y has no a_Y head by
(5). Conversely tau has scalar action operator id_D and cannot
factor through inflated P1. The local residue fields are k. Thus
(7) is a minimal right approximation to the categorical radical at
E1, and if s_E1 denotes the corresponding simple module then

```text
0 -> H(B_e+S2_f) -> H(P1)+H(E2')
  -> H(E1) -> s_E1 -> 0.                             (9)
```

This is an actual vertex-simple prefix in the new shared category.

## 4. A full ordinary cover of B_e

The map

```text
p_e:P2->B_e,       e2 -> a'-c,
```

has coefficient action 1-f. Its kernel is exactly

```text
fX=(fI,fT,fT)=(span(c,h),span(f,c,h),span(f,c,h)).      (10)
```

Thus B_e has dimension vector (8,8,9), and fX has dimension vector
(2,3,3). We verify the full relative lifting property for this map.

Projective sources lift because p_e is an ordinary epimorphism.
A Z map is its zeta coefficient chain and lifts through the same
coefficient vectors of P2. Every S2 map lands in the terminal
coefficient row (1-f)T and lifts as well.

For an A map, the source c coefficient products generate fT. A
possible image of c in the head of B_e would have coefficient
multiplier 1-f; evaluating at 1-f rules it out. The row map is
therefore zero, and the d head is likewise excluded. The remaining
c,d images are coefficient-terminal values, which lift P2.

For a map R0->B_e, both generator images lie in the coefficient
row at vertex one. Its complete equations give

```text
a_path -> r in (1-f)T,       b_path -> mu zeta.
```

These are exactly coefficient maps that already lift to P2. For a
map T'->B_e, the b* coefficient products force the row map to vanish,
since xT=(1-f)T. The head of a* then also has zero image. The
remaining maps have b*->r with ry=0, t*->rx, and arbitrary terminal
coefficient value on a*. They too lift literally to P2. Finally
J_g maps are coefficient-row maps: their unique parameter is g in
(1-f)Tg, and gT lies in I. They lift to P2 without a vertex-zero
compatibility defect.

Since E1 and E2' maps to an inflated target factor respectively
through R0+D and T'+D, these calculations prove fullness on the
two evaluator sources. Therefore

```text
0 -> H(fX) -> H(P2) -> H(B_e) -> 0                   (11)
```

is exact. Its epimorphism is right minimal because P2 is indecomposable
and the map is nonzero. In particular Omega H(B_e)=H(fX).

Combining (9) and (11), with S2 retained projective, gives

```text
Omega^3 s_E1 = H(fX)                                 (12)
```

up to projective summands, or literally after taking minimal projective
resolutions. No opposite return to s_E1 or B_e is claimed.

## 5. Present scope

The module fX in (10) is eight-dimensional. It is inflated, so it
cannot be an evaluator summand; its vertex-zero dimension two also
excludes the retained indecomposable ordinary projectives and A,
while Z and S2 have zero vertex-zero component. Thus H(fX) is not
projective. This uses evaluation on the retained R to lift an alleged
represented projective isomorphism to an actual module isomorphism.

Consequently the E1 simple has projective dimension at least four
if finite. The subsequent approximations of fX, X, A, and the other
old targets are a separate construction lane. The negative-unit
Cartan calculation and the finite prefix (12) do not decide global
dimension on their own.

## Canonical implications

The [separate common-domain return](2026-10-25-053511-the-common-domain-row-and-first-source-force-an-infinite-resolution.md) closes this candidate.
The prefixes above are reusable actual map calculations, not a claim
that this algebra has finite global dimension.
