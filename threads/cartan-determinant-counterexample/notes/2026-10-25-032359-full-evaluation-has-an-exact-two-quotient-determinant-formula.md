# The determinant of a full evaluation factors through two Hom defects

Date: 2026-10-25T03:23:59+09:00
Agent: /root
Status: proved/agent over Q; not independently audited or owner-checked.
This is a determinant construction with an explicit basicness hypothesis.
It gives no finite-global-dimension theorem.

## 1. Fixed ordinary source and arbitrary evaluation data

Use the repaired ordinary source R and the inflated modules Z,S2 of
`2026-10-25-023143-retaining-the-terminal-simple-gives-an-exact-two-defect-determinant-formula.md`. Put d=dim T=318351. In source-row
Hom convention its projective block and fixed borders are

```text
C_R=[[d+1,d,d-1],[d+2,d+1,d],[d+4,d+3,d+1]],
det C_R=-1,
Hom(R,Z)=(0,1,1)^tr,       Hom(Z,R)=(1,1,1),
Hom(R,S2)=(0,0,1)^tr,      Hom(S2,R)=d(1,1,1),
h(Z,Z)=h(S2,S2)=h(S2,Z)=1,       h(Z,S2)=0.
```

Here Hom(R,F) denotes the column of dimensions with sources P0,P1,P2,
and Hom(F,R) denotes the corresponding row with those targets.
Direct inversion gives (1,1,1)C_R^(-1)=(-1,1,0).

Take arbitrary epimorphisms of finite right R-modules

```text
q:U->W,       pi:V->D,
K=ker q,       L=ker pi,
M=Hom_Q(D,K),       B=R semidirect M,
E=U(first)+V(second),       (u,v)theta=(theta pi(v),0).
```

Assume K,D are nonzero and End_B(E) is split local. There is no
assumption that K or any distinguished target splits from U. The
nonzero ideal action makes E distinct from the inflated R,Z,S2,
so the lists R+Z+E and R+Z+S2+E are basic, with five and six simples.

Full linear evaluation gives the actual identities

```text
EM=K(first),
ann_M E=U(first)+L(second),
E/EM=W(first)+V(second).
```

All three are statements about modules and maps, not just dimensions.

## 2. The incoming and outgoing Hom defects

For any finite ordinary module F define the integers

```text
delta(F)=h(Z,F)-dim F1+dim F0,
beta(F)=h(F,Z)-Hom(F,R) C_R^(-1)(0,1,1)^tr,
gamma(F)=h(F,S2)-Hom(F,R) C_R^(-1)(0,0,1)^tr,
sigma(F)=h(S2,F)-d(dim F1-dim F0).
```

Each is additive on direct sums. No additivity on short exact
sequences is assumed. All four vanish on ordinary projectives.

Put

```text
a=delta(U)+delta(L),
b=beta(W)+beta(V),
c=gamma(W)+gamma(V),
v=sigma(U)+sigma(L).
```

Incoming maps from inflated objects land in U+L; outgoing maps to
inflated objects factor through W+V. Eliminating the old projective
block therefore leaves, in order (Z,E,S2), precisely

```text
[[0,       a,       0],
 [b,       eta,     c],
 [1-d,     v,       1]].
```

For example the incoming Z entry is
h(Z,U+L)-(dim(U+L)1-dim(U+L)0)=a. The outgoing entries are b,c
by the quotient W+V. The S2-to-E entry is v. The fixed remaining
entries follow from the displayed ordinary border. The unused eta
is the E-diagonal Schur entry; computing it is unnecessary for
either determinant.

Since det C_R=-1, the actual basic Cartan determinants are

```text
det C(End_B(R+Z+E)) = a b,
det C(End_B(R+Z+S2+E)) = a [b+(d-1)c].
```

The proof uses the localness hypothesis to identify these matrices
with basic Cartan matrices. If E decomposes, the same calculation
only gives the determinant of an aggregate Hom matrix; it is not
an exclusion of a possible basic Cartan unit after decomposition.

## 3. The fixed full-cut second quotient

For the constructed V=P0+T_z+P2 and pi:V->A_C=A/k(fy)_2,
the supplied exact counts give

```text
delta(L)=0,       beta(V)=1,       gamma(V)=0.
```

Thus arbitrary permitted first maps have determinant

```text
delta(U)(beta(W)+1)
```

without S2, and

```text
delta(U)[beta(W)+1+(d-1)gamma(W)]
```

with S2. In particular an actual negative unit requires both integer
factors to be units of opposite signs. This permits delta(U)=-1;
there is no positivity assumption on the incoming defect.

For W=W_m, the constructed tower has beta(W_m)=3-2d+m and
gamma(W_m)=1. Hence the retained-S2 determinant is

```text
delta(U)(m+3-d).
```

For delta(U)=1 the negative unit uses m=d-4. For delta(U)=-1 it
uses m=d-2. These are exact multiplicity equations, not a search.
The two resulting module constructions can have entirely different
kernel and loop behavior, which the formula does not decide.

The prior special case U=P_W+T_w has delta(U)=1. Coupled cut
towers and the two-projective nonsplit cut extension also have
delta one. Their separate proofs supply basicness and their actual
infinite-resolution obstructions; the determinant does not supply
those homological conclusions.

## 4. Ordinary projective second source

One may instead take V=Q_A=P0+P2^2, pi:Q_A->A. Its kernel is the
same ordinary L_A with delta(L_A)=0. Since V is projective,
beta(V)=gamma(V)=0, and the retained-S2 formula becomes

```text
delta(U)[beta(W)+(d-1)gamma(W)].
```

For W=W_m this is delta(U)(m+2-d). Thus changing the second
source is compatible with the sign equation in principle. This
observation does not claim that an evaluator for those data is
local or that its projective resolutions terminate. Both remain
conditions to establish for an actual construction.

Source provenance: frozen scratch SHA256 `2c94832e0baac2355992c2215e9227bd7d1cc4419df53e05b7cd76f010aa4578` before date, link, and current-status normalization.
