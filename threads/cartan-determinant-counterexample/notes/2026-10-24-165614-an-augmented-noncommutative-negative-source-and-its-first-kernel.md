# An augmented noncommutative coefficient source and its exact first kernel

Date: 2026-10-24T16:56:14+09:00
Agent: /root/field_reductions
Status: `proved/agent`, every field; not independently audited or
owner-checked. No computation is used.

The parent proposed replacing the one-variable coefficient algebra by an
arbitrary finite-dimensional augmented algebra with two generators. This
note constructs the ordinary source, its multiplication, its Cartan matrix,
and the minimal initial resolution. The endomorphism rings and strict
left-T projective action are separately constructed by
`/root/geometric_orientation` in
[`2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md`](2026-10-24-165614-noncommutative-endomorphisms-and-a-strict-minimal-projective-cover.md).
No old commuting nilpotent lifts are assumed.

## 1. Coefficients and the directed base

Let k be any field and let epsilon:T->k be an augmentation of a
finite-dimensional unital k-algebra. Put I=ker epsilon, d=dim T,
and m=d-1. Choose x,y in I which generate T as a unital algebra.
Any given two algebra generators may be replaced by their augmentation-
zero parts without changing the generated unital algebra. Neither xy=yx
nor nilpotence of I is assumed.

Let Gamma have vertices 0,1,2, arrows

```text
a,b:0->1,       a',c,d_arrow:1->2,
```

and relations bc=bd_arrow=0. In formulas below the arrow d_arrow
is written d_a to distinguish it from dim T. Path products are in
traversal order. A basis is the three idempotents, the five arrows,
and aa',ba',ac,ad_a. In source-projective row convention its Cartan
matrix is

```text
G=[[1,2,4],[0,1,3],[0,0,1]].                         (1)
```

## 2. The actual bimodule and cocycle

Define a Gamma-bimodule J by

```text
e_i J e_j=T except e_2 J e_0=I.
```

Write z_ij(t) for a coefficient vector. The actions of a,a' on
either side are identity transports or their indicated restrictions.
The other arrow actions are

```text
left b=L_x,       right b=0,
left c=left d_a=0,
right c=R_x,      right d_a=R_y.                    (2)
```

Opposite-side actions commute: left multiplication by x commutes
with right multiplication by x and y in every associative algebra,
without commuting x and y. Identity transports and the inclusions
from I are compatible because I is a two-sided ideal. The relations
bc,bd_a act by zero on both sides. Thus these formulas define an
ordinary Gamma-bimodule.

Let E=k^3 be the idempotent subalgebra. Define an E-relative normalized
two-cochain alpha by

```text
alpha(b,c)=z_02(1),       alpha(b,d_a)=z_02(1),       (3)
```

and zero on all other radical basis pairs. It is a cocycle. There
are no composable triples of radical Gamma paths, and its values
at (0,2) admit no further radical path on either side. Thus the
relative Hochschild identity vanishes term by term. The extension

```text
R_T=Gamma direct_sum J,
(g,j)(g',j')=(gg',g j'+j g'+alpha(g,g'))              (4)
```

is therefore an explicit associative unital algebra, with J^2=0.
In it bc=bd_a=z_02(1). Formula (4), the displayed basis of Gamma,
and a chosen basis of T specify every multiplication constant.

The cocycle is not a coboundary: on bc a coboundary has value in
xT+Tx, whose augmentation is zero, whereas (3) has augmentation
one. Thus (4) is a nonsplit square-zero extension.

The ideal rad Gamma direct_sum J is nilpotent. A product with two
J factors is zero. With one J factor, at most two radical Gamma
factors can occur on each side. Products of three Gamma-radical
factors are zero by their vertices, including the possible cocycle
outputs. In particular (rad R_T)^6=0. Its quotient is k^3, so
R_T is split basic with the three displayed primitive idempotents.

## 3. The actual negative Cartan matrix

The vector-space construction gives

```text
dim R_T=12+(9d-1)=9d+11,
C(R_T)=G+d 11^tr-E_(2,0)
 =[[d+1,d+2,d+4],
   [d,d+1,d+3],
   [d-1,d,d+1]].                                   (5)
```

Subtract the original second row from the first and the third row
from the second. The first two rows become (1,1,1) and (1,1,2).
Subtract the new first row from the second and expand along (0,0,1).
The remaining two-by-two determinant is d-(d-1)=1, with negative
cofactor sign. Hence

```text
det C(R_T)=-1                                      (6)
```

for every d and every multiplication on T satisfying the stated
hypotheses. The repository's transposed Cartan convention has the same
determinant.

## 4. The projective radical X and its minimal cover

Let P_i=e_i R_T and let S2 be the simple at vertex 2. Then

```text
X=rad P2=e_2J=(I,T,T).                              (7)
```

Its right a action is I->T by inclusion, b acts zero, a' is the
identity, c acts by right x and d_a by right y. The whole ideal
J annihilates X. In particular dim X=3d-1.

Choose a k-basis v_1,...,v_m of I. The actual minimal projective
cover is

```text
rho:U=P0^m direct_sum P1 -> X,
rho(e0 in copy i)=z_20(v_i),
rho(e1 in the P1 copy)=z_21(1).                     (8)
```

It is onto at all three vertices. The top of X has m copies of
S0 and one copy of S1, so (8) is minimal. All coefficient rows
in U are killed by rho. On directed basis vectors its values are

```text
P0_i: e0↦v_i, a↦v_i, b↦0,
      aa'↦v_i, ba'↦0, ac↦v_i x, ad_a↦v_i y;
P1:   e1↦1, a'↦1, c↦x, d_a↦y,                    (9)
```

in their respective target vertices.

## 5. A basis and complete action description of ker rho

Write

```text
v_i x=sum_l X_li v_l,       v_i y=sum_l Y_li v_l,
x=sum_l x_l v_l,            y=sum_l y_l v_l.
```

The matrices X,Y are right-multiplication matrices on I; they
need not commute. Let K=ker rho. Its coefficient submodule is

```text
F=J0^m direct_sum J1.                               (10)
```

In addition to a basis of F, a vector-space basis of K consists of

```text
B_i=b_i,       B'_i=(ba')_i,
C_i=(ac)_i-sum_l X_li(aa')_l,
D_i=(ad_a)_i-sum_l Y_li(aa')_l,
C_*=c_(P1)-sum_l x_l(aa')_l,
D_*=d_a,(P1)-sum_l y_l(aa')_l.                     (11)
```

There are m vectors of each indexed type and two starred vectors.
To prove exhaustiveness, the vertex-0 equation in (9) removes every
e0 coefficient. At vertex 1 the independence of 1,v_1,...,v_m
removes all a and e1 coefficients, leaving the B_i. At vertex 2,
augmentation first removes the a' coefficient in P1, and the
remaining I equation uniquely determines the coefficients of (aa')_i
from the ac,ad_a,c,d_a coefficients. This yields precisely (11).
Thus

```text
dim K=3d^2+4d-2.                                   (12)
```

For a complete action table, let E_(l,q)(t) denote coefficient t
at vertex q in the l-th P0 row of (10). The right action on F
is the coefficient action (2), with J acting zero. The remaining
nonzero radical products, besides those forced by idempotents, are

```text
B_i a'=B'_i,
B_i c=B_i d_a=E_(i,2)(1),
B_i z_1q(t)=E_(i,q)(x t),
B'_i z_2q(t)=E_(i,q)(x t),
C_i z_2q(t)=-sum_l X_li E_(l,q)(t),
D_i z_2q(t)=-sum_l Y_li E_(l,q)(t),
C_* z_2q(t)=-sum_l x_l E_(l,q)(t),
D_* z_2q(t)=-sum_l y_l E_(l,q)(t).                 (13)
```

Here t belongs to I when the coefficient position is (2,0),
and to T otherwise. The vectors at vertex 2 have no outgoing
Gamma-radical action; their J actions are exactly those displayed.
This specifies the actual module K, not only its dimension vector.

## 6. An explicit direct simple summand and the source singularity

Let D be the terminal relation space spanned by C_i,D_i,C_*,D_*.
Under (11) it is identified with I direct_sum I direct_sum k^2.
Define

```text
mu:D->I,       mu(r,s,alpha,beta)=r x+s y+alpha x+beta y. (14)
```

The map is onto: every positive word in x,y ends in x or y, and
these words span I. Its kernel therefore has dimension
2d-(d-1)=d+1. Formula (13), tested on z_22(1), shows that a
vector of D is killed by J exactly when its mu value is zero.
It is already killed by the Gamma radical. Hence ker mu is an
actual S2^(d+1) submodule of K.

It is a direct summand. At vertex 2 the radical of K is contained
in the coefficient rows and the span of the B'_i; the terminal
space D has zero intersection with that subspace. Choose any
k-linear retraction D->ker mu and extend it by zero on F and
the B_i,B'_i. It kills K rad R_T and is therefore an R_T-map
to S2^(d+1). Its restriction to ker mu is the identity. Thus

```text
K=S2^(d+1) direct_sum K_red                         (15)
```

as actual right R_T-modules. No T-linearity of this splitting is
asserted; that distinction matters for subsequent relative evaluation.

Combining (8) with P2->S2 gives the minimal initial prefix

```text
0 -> K -> P0^(d-1) direct_sum P1 -> P2 -> S2 -> 0.   (16)
```

The simple S2 is nonprojective, and (15) makes it a direct summand
of its second syzygy. Therefore pd_(R_T) S2=infinity and
gldim R_T=infinity, for all the stated coefficient algebras T.

For the common cocycle output there is also an explicit bar witness.
If I!=0, any nonzero v in J20=I satisfies vb=0,
b(d_a-c)=0 and (d_a-c)v=0. All three factors survive in
rad R_T/(rad R_T)^2, so every repeated bar word (v,b,d_a-c)^n
is a nonboundary cycle. If I=0, then T=k and x=y=0; use instead
the two-letter cycle (z_21(1),d_a-c)^n. The exact syzygy proof
(15),(16) does not depend on this particular common-output cycle.

This constructs a singular negative source for the new relative
operation. It makes no claim about the global dimension of a later
endomorphism algebra formed from its strictly T-linear presentations.
