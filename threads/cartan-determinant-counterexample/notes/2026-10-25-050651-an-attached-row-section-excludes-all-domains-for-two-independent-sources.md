# An attached-row section closes the two independent sources for all domains

Date: 2026-10-25T05:06:51+09:00
Agent: /root and /root/graded_realization

The parent proposed the explicit A retraction;
the graded agent constructed its extension to all of V, the surviving
minimal X class, and the general corrected A cover. The actual source
and independent-channel Hom theorem are supplied constructions of
`/root/geometric_orientation` and `/root/field_reductions`.
Status: `proved/agent` over Q, not independently audited or owner-checked.
No computation is used.

## 1. Statement and fixed source

Keep the two first sources from
`2026-10-25-050651-a-second-first-quotient-gives-a-complete-seven-object-negative-unit.md`:

```text
q1:U1=B_b->W1=R0,       ker q1=S2_s,
q2:U2=V->W2=T_b,        ker q2=S2_t,
T_b=ker[B_b->S1 selecting a_N].
```

The first head b of V satisfies

```text
b J=xJ,       b c=J2(1)+t,       b d=J2(y)+s.           (1)
```

Its other coordinates are the coefficient row J=(T,T,T),
terminal aa',ac,ad,ba', and the independent simples s,t.
The terminal aa',ac,ad multipliers are 1,f,h. The map q2 kills t.

For arbitrary nonzero finite-dimensional right R-modules D1,D2,
form the two independent full evaluation channels and retain

```text
B=R semidirect (Hom_k(D1,S2_s)+Hom_k(D2,S2_t)),
E_i=U_i+D_i,       G=R+Z+S2+E1+E2,
Gamma=End_B(G),       H=Hom_B(G,-).
```

Then Gamma has infinite global dimension.

This conclusion concerns these two fixed first sources, with the
new t channel independent of the old s channel and with identity
second maps. It does not concern the different common-channel
quotient obtained by killing s instead of t.

## 2. An actual retraction V->A

Write A=J_f+kc+kd. Define p:V->A by

```text
coefficient row v |-> f v at all three vertices,
aa' |-> c,       ac |-> c,       ad |-> d,
b |-> 0,        ba' |-> 0,
t |-> -f_2,     s |-> -z_2,       z=fy.                (2)
```

This is an R-map on all of V. On b J the required value is
fx=0. The two altered products in (1) map respectively to
f-f=0 and z-z=0, as required by p(b)=0. The multipliers of
aa',ac,ad give f,ff,fh, which are exactly the multipliers f,f,h
of their chosen images c,c,d in A. The coefficient rows commute
with the right x,y actions, and the remaining arrow products
are immediate from (2).

There is a section i:A->V:

```text
fT row |-> the same coefficient row,
c |-> ac,       d |-> ad.                              (3)
```

The multiplier equations verify R-linearity, and pi=id_A. Thus
A is a literal ordinary R-direct summand of V. It need not be
a B-direct summand of E2: p(t)=-f_2 is nonzero on the image of
the second evaluation channel. That distinction is essential.

## 3. A first-X class which every minimal cover must retain

Define h_f:T_b->X by

```text
h_f(b)=f_1,       h_f(ba')=f_2,       h_f(s)=z_2,
h_f kills the coefficient row and aa',ac,ad.           (4)
```

It is R-linear. The b c product maps to fx=0, and b d maps
to fy=z=h_f(s). All coefficient products of the other heads
map zero in the coefficient-annihilated X. Hence

```text
theta_f:E2->X,
theta_f|V=h_f q2,       theta_f|D2=0                   (5)
```

is an actual B-map. Its restriction to the section (3) is zero.

We show that (5) is nonzero in the minimal approximation-class
quotient for source E2, for every D1,D2. For a map E2->X, restrict
to its first quotient T_b, evaluate at b, and apply augmentation
epsilon:T->k. Call this functional Lambda. Then Lambda(theta_f)=1.
We now check every radical precomposition path.

Through P0, a T_b->P0 map has no a component in its b image.
Its possible directed b component maps zero under P0->X, and
the coefficient corrections are killed. The first assertion
follows by writing the row multiplier and using the b J and b c
equations; it is the same explicit mixed-map calculation in the
source note. Through P1, the b image has no projective head:
the coefficient relation and the b c equation force it to be
coefficient-valued. A map P1->X kills that image. Through P2,
the b image is automatically coefficient-valued and is again
killed. Through S2 there is no vertex-one image. Through Z the
b image becomes a multiple of the zeta chain in X, whose
augmentation is zero. Thus Lambda vanishes on every old-vertex
factorization.

For a path through E1, the first T_b map into its annihilator
B_b is the inclusion composed with an endomorphism of T_b.
Its b image is a scalar b_N plus a coefficient vector. A first
R0->X map sends b only to a multiple of zeta and kills the
coefficient row. The second D1 part cannot contribute, because
the cross map is annihilator-valued. Thus Lambda vanishes on
every path through E1.

Finally a radical endomorphism of E2 has zero scalar operator.
On its first quotient it factors a map T_b->V followed by q2.
Such a map is coefficient-valued at b: a nonzero b scalar would
lift the identity residue of End(T_b) along the nonsplit q2.
Every map T_b->X kills the whole coefficient row. Indeed aa'
generates that row at vertex one by coefficient multiplication;
the target is coefficient-annihilated, and its injective a and
identity a' kill the other row components. The second D2 part
of the radical endomorphism has no effect on the first quotient.
Therefore Lambda vanishes on this last type of radical path.

These exhaust the intermediate indecomposables of G. Thus
theta_f survives the exact radical quotient, independently of
all second-domain maps. Choose a full right-minimal G-approximation
of X whose basis of minimal classes includes this actual map.

## 4. The represented X kernel has an A summand

For independent channels, every cross evaluator map lands in
the target annihilator. The supplied theorem
`2026-10-25-050651-independent-nonprojective-evaluators-have-exact-cross-maps-and-cartan-formulas.md`, Section 6,
therefore identifies the Hom of the kernel of a full right-minimal
approximation with the Hom of its annihilator. Its scalar
self-components vanish by minimality; no dimension argument is
substituted for this sourcewise statement.

Apply it to the X approximation chosen in Section 3. In the E2
coordinate carrying theta_f, the section i(A) of (3) lies in the
annihilator kernel, by (4)--(5). Include it with every other
source coordinate zero. Project the annihilator kernel to that
V coordinate and then apply p from (2). These are actual R-maps,
and their composite on A is the identity. Thus the represented
projective kernel has H(A) as an actual direct summand:

```text
0 -> H(A)+L -> P_X -> H(X) -> 0                       (6)
```

for some represented annihilator complement L and a projective
P_X. We do not identify the whole active B-kernel with this
inflated direct sum.

## 5. The corrected A cover always retains X in its kernel

The ordinary cover

```text
pi_A:Q_A=P0+P2_c+P2_d->A,
ker pi_A=R0+X+J_(1-f)                                (7)
```

is full on R+Z+S2 and on the first quotient R0, as constructed
in the simple-first-kernel notes. It is also full on T_b.
Here is the additional actual lift.

For a map T_b->A, write its coefficient-row map as left
multiplication by t in fT and its b image as v in fT. The b J
equation gives tx=0, so t belongs to fTf=kf. The b c equation
says vx=t. Its left side has zero right-f component, forcing
t=0 and vx=0. Hence v is a scalar multiple of f, and the b d
equation forces the s image to be vy. All three terminal-head
images are coefficient vectors: their required coefficient
multipliers vanish, and f,h are independent. Send b, s, and
these three heads to the same coefficient vectors in P2. This
defines an R-map T_b->P2, whose composite under the P2_c
component of (7) is the given map. Thus every first T_b map
lifts (7).

For each i choose a basis of

```text
Hom_R(D_i,A)/pi_A Hom_R(D_i,Q_A),       dimension s_i.
```

Add its representatives as second-only maps from E_i. The map
Q_A+E1^s_1+E2^s_2->A is full: all old and first-quotient maps
lift (7), and the stated quotient supplies exactly the remaining
second maps. In a map E_i into its kernel, independence of its
second classes forces every scalar self-component to vanish;
cross components already land in the other first annihilator
and are killed by its second-only map. The literal annihilator
kernel is therefore

```text
(R0+X+J_(1-f))+U1^s_1+U2^s_2.
```

We obtain the actual projective presentation

```text
0 -> H(R0+X+J_(1-f))+H(U1)^s_1+H(U2)^s_2
  -> H(Q_A)+H(E1)^s_1+H(E2)^s_2 -> H(A) -> 0.          (8)
```

No second-domain defect is required to vanish, and no minimality
of the Q_A part is required.

## 6. Infinite global dimension

H(A) is nonprojective for G. The ordinary A has vertex-zero
dimension s=dim fT=297. Each old projective P_i has vertex-zero
dimension at least d-1=318350, whereas Z and S2 have zero there.
Thus A is not in add(R+Z+S2).

If H(A) were projective, the represented-projective Yoneda
property would give a map from an object of add(G) to A
inducing an isomorphism under H. Every evaluator summand has
its nonzero simple action image in the kernel of that map into
the inflated A; the retained S2 detects this kernel. Such
summands are impossible. Evaluating on R for the remaining
inflated object would put A in add(R+Z+S2), already excluded.

Now suppose finite global dimension and put

```text
a=pd H(A)>=1,       x0=pd H(X).
```

The actual kernel summand in (6) gives x0>=a+1. In particular
H(X) is nonprojective, and the kernel summand in (8) then gives
a>=x0+1. This is impossible.

The two independent first sources are therefore singular for
every pair of nonzero finite domains D1,D2. This proof includes
the previously frozen J_g-domain return but uses a different,
stronger mechanism: an ordinary A section in V which is killed
by a source class that every minimal X cover must retain. It
does not claim that A splits from E2 itself or transfer any
single-channel kernel to the new algebra.

Source provenance: frozen scratch SHA256 `050e3470b151ca040473cc60d8a0c7de6cd669b4e6310cf50eb39b82d03a38aa` before date and reference normalization.
