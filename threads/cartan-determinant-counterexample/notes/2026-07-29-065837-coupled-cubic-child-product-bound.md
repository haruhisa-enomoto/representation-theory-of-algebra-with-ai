# Coupled cubic-child product bounds

Date: 2026-07-29T06:58:37+09:00

Agent: codex, with independent proof audits by `audit_coupled_product` and
`terminal_ext_strengthening`, and exact binary diagnostics by
`measure_coupled_product_impact`

Status: proved/agent; verified-computationally for the stated finite
diagnostics

## Setup

Let `X,Y` be finite-dimensional vector spaces over an arbitrary field. Let

```text
A <= X tensor Y,       C <= Y tensor X,
A intersect tau(C)=0,
```

and choose compatible cubic children

```text
E <= (A tensor X) intersect (X tensor C),
F <= (C tensor Y) intersect (Y tensor A).
```

Put

```text
e=dim E,       f=dim F,
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E),
u=dim W0,      v=dim W1.
```

This note gives characteristic-free sufficient conditions for the coupled
product inequality

```text
u+v <= ef.                                             (1)
```

They are structural presentation-level conditions. The dimensions of the
radical profile alone do not determine the contraction ranks used below.

## Boundary expansion

For a subspace `L<=X*`, simultaneously contract the first outer factor of
`E<=X tensor C`:

```text
c_L^C:E -> L* tensor C.
```

Write `rho_C(L)` for its rank and define

```text
delta_C(E)=max_(L<=X*) (rho_C(L)-dim L).
```

Define `delta_A(E)` analogously by simultaneously contracting the last
outer factor in `E<=A tensor X`. Then

```text
u <= f(e-delta_C(E)),
v <= f(e-delta_A(E)).                                 (2)
```

Consequently,

```text
delta_C(E)+delta_A(E)>=e
```

implies (1). Exchanging the two sources gives the symmetric criterion from
the two boundary-expansion defects of `F`.

For completeness, let `m=dim L`. Contraction sends `W0` into
`L* tensor F`, whose dimension is `mf`. Its kernel is an overlap whose
first parent has dimension `e-rho_C(L)`, so Claim 14's product bound gives

```text
u <= mf+(e-rho_C(L))f
  = f(e+m-rho_C(L)).
```

Minimizing over `L` proves the first inequality in (2); the second follows
by reversing the tensor factors.

## Rectangular children

Suppose one boundary realization of `E` is rectangular. For example, let

```text
E=P tensor k c <= X tensor C
```

for a nonzero `c in C` and an `e`-plane `P<=X`, retaining
`E<=A tensor X`. Write

```text
F_c=F intersect (k c tensor Y)=c tensor R,
s=dim R.
```

Then

```text
W0=P tensor c tensor R,       u=es.                   (3)
```

Choose `lambda in X*` such that
`c_lambda=(1 tensor lambda)c` is nonzero. Contraction of the last factor
injects `W1` into `F`. Its image is disjoint from `F_c`. Indeed, a nonzero
common vector would express the same pure tensor as

```text
z tensor c_lambda = c tensor r
```

with `z in Y tensor P`. Hence `c in Y tensor P`. The inclusion
`P tensor c<=A tensor X` then gives

```text
P tensor S(c)<=A,
```

where `S(c)<=Y` is the left support of `c`. It follows that
`tau(c) in A intersect tau(C)`, contrary to transversality. Thus

```text
v<=f-s,
u+v<=es+f-s
    =ef-(e-1)(f-s)
    <=ef.                                               (4)
```

Factor reversal and source exchange prove the same conclusion for all four
aligned rectangular forms:

```text
E=P tensor k c,       E=k a tensor P,
F=Q tensor k a,       F=k c tensor Q.
```

## Children of dimension at most two

Inequality (1) holds whenever

```text
min(e,f)<=2.                                           (5)
```

The zero case is immediate, and the line case is the strict
opposite-cubic-line theorem of Claim 52. Suppose `e=2`. If both
one-boundary contraction spaces of `E` contain a rank-two map, then

```text
delta_C(E)>=1,       delta_A(E)>=1,
```

so the expansion criterion proves (1).

Otherwise one contraction space has upper rank at most one. A linear space
of rank-at-most-one maps has either a common image line or a common kernel
hyperplane: for two rank-one maps, independent functionals and independent
images would make their sum rank two. A common kernel is impossible here,
because a nonzero tensor cannot be killed by every contraction of an outer
factor. The contraction space therefore has a common image line, making
`E` rectangular in the corresponding boundary realization. The preceding
argument applies. Exchanging `E` and `F` proves (5).

## A recursive shared-kernel reduction

There is a useful reduction beyond (5). Suppose a first-boundary contraction
`E->C` and a last-boundary contraction `E->A` have the same kernel
`K<=E`. Define

```text
U_K=(K tensor Y) intersect (X tensor F),
V_K=(F tensor X) intersect (Y tensor K).
```

The two contractions induce injections

```text
W0/U_K -> F,       W1/V_K -> F.                       (6)
```

If the coupled product inequality is already known for the smaller pair
`(K,F)`, then

```text
u+v
 <= dim U_K+dim V_K+2f
 <= (dim K+2)f.                                       (7)
```

In particular, (1) follows whenever `dim K<=e-2`; it is enough here that
`dim K<=2`, by (5). For `e=3`, two rank-two boundary contractions with a
common kernel line therefore prove `u+v<=3f`.

## A three-dimensional child

Over every field,

```text
dim E=3       implies       u+v<=3f.                  (8)
```

Consequently, after exchanging the two sources if necessary,

```text
min(e,f)<=3       implies       u+v<=ef.              (9)
```

### Reduction to upper-rank-two operator spaces

Extend scalars to an algebraic closure `K`. Flat base change preserves
quadratic transversality, every defining intersection, and all four
dimensions `e,f,u,v`. Boundary upper rank can increase after extension,
so the rank analysis must be repeated over `K`.

If one `E`-boundary contraction space contains a rank-three map, its
expansion defect is at least two. The opposite boundary space either
contains a rank-at-least-two map, contributing defect at least one, or has
upper rank at most one. In the latter case its common kernel is zero because
`E` embeds in the corresponding boundary tensor product. The elementary
rank-one-space dichotomy then gives a common image line, so `E` is
rectangular. Thus (2) or the rectangular-child theorem proves (8).

The same zero-common-kernel argument makes `E` rectangular whenever either
boundary space has upper rank at most one, independently of a rank-three
map on the other side. It remains to assume that both reduced boundary
operator spaces have upper rank exactly two. Here “reduced” means that the
common kernel is zero and the target has been restricted to the span of all
images. For a reduced upper-rank-two operator space with three-dimensional
source, the standard bounded-rank classification gives the following
exhaustive alternatives:

- its essential target has dimension two;
- it has a compression plane: some two-plane in `E` is sent by every
  operator into one fixed target line; or
- it is primitive, hence equivalent over `K` to the full space of
  three-by-three alternating matrices.

The precise input is C. de Seguins Pazzis, *Primitive spaces of matrices
with upper rank two over the field with two elements*,
arXiv:1405.1575v3: definitions at source lines
`165--191`
and the reduced/nonprimitive split at
`204--235`.
The primitive uniqueness statement used here requires more than two field
elements; this is valid over the algebraic closure, including when the
original field is `GF(2)`.

In the primitive alternative, a nonzero alternating matrix

```text
[ 0  a  b ]
[-a  0  c ]
[-b -c  0 ]
```

has rank two and kernel `K(c,-b,a)`. Hence its rank-two kernels run through
every line in `E`. Match the kernel of any rank-two map from the opposite
boundary space and apply the shared-kernel reduction with `dim K=1`.
This proves (8) whenever either boundary space is primitive.

### The nonprimitive alternatives have a common middle line

The two remaining operator types translate tensorially as follows.
For the first boundary `E<=X tensor C`, essential target dimension two
means

```text
E<=X tensor C0,       dim C0=2,
```

while a compression plane has the form

```text
H_C=P tensor k c<=E,       dim P=2,       0!=c in C.
```

For the last boundary `E<=A tensor X`, the corresponding forms are

```text
E<=A0 tensor X,       dim A0=2,
H_A=k a tensor Q<=E,  dim Q=2,       0!=a in A.
```

Every pairing of these nonprimitive types forces a line `k y<=Y` such that

```text
E<=X tensor k y tensor X.                              (10)
```

For two essential-target types, `E` lies in

```text
(A0 tensor X) intersect (X tensor C0).
```

This overlap has dimension at least three. Claim 14's two-by-two
saturation gap says that its dimension is at most two or it is the full
four-dimensional aligned rectangle. The latter alternative therefore
holds, with

```text
A0=P tensor k y,       C0=k y tensor Q,
```

and (10) follows.

For a mixed pair, suppose `E<=X tensor C0` and
`k a tensor Q<=E`. If `S_Y(a)<=Y` is the `Y`-support of `a`, contracting
the first `X` factor gives

```text
S_Y(a) tensor Q<=C0.
```

Since both `Q` and `C0` have dimension two, `dim S_Y(a)=1`.
Thus `a=p tensor y`, and equality of dimensions gives
`C0=k y tensor Q`; again (10) follows. The reversed mixed case is the same.

Finally suppose both sides have compression planes. The two planes
`P tensor k c` and `k a tensor Q` in the three-space `E` meet nontrivially.
For a nonzero vector in their intersection, write

```text
p tensor c=a tensor q.
```

Pure-tensor factorization across the two outer cuts gives
`a=p tensor y` and `c=y tensor q` for some nonzero `y`. The two planes
cannot be equal: after this factorization, equality would identify
`P tensor k q` with `k p tensor Q`, although their first and last supports
have dimensions `(2,1)` and `(1,2)`. They therefore meet in exactly a line,
their sum is all of `E`, and both lie in the right-hand side of (10).

### The common-middle coupling

Assume (10), and define

```text
F_L=F intersect (k y tensor X tensor Y),       s=dim F_L,
F_R=F intersect (Y tensor X tensor k y),       t=dim F_R.
```

The fixed middle factor forces `W0` through `F_L` and `W1` through `F_R`.
The ordinary tensor-overlap product bound then gives

```text
u<=3s,       v<=3t.                                   (11)
```

Moreover, `F_L intersect F_R=0`. A nonzero vector in this intersection
would be `y tensor x tensor y` for some nonzero `x`. Since
`F<=C tensor Y` and `F<=Y tensor A`, contraction of the two outer copies
of `y` would give

```text
y tensor x in C,       x tensor y in A,
```

contrary to `A intersect tau(C)=0`. Hence `s+t<=f`, and (11) proves
`u+v<=3f`.

The common-middle branch is necessary: a universal shared-kernel statement
is false when `dim X>=4`. Choose independent `p,r,q0,q1 in X`, a nonzero
`y in Y`, and put

```text
A=span(p,r) tensor k y,
C=k y tensor span(q0,q1),
e0=p tensor y tensor q0,
e1=p tensor y tensor q1,
e2=r tensor y tensor q0,
E=span(e0,e1,e2).
```

Then `A intersect tau(C)=0`. The first-boundary rank-two kernel locus is
the projective line `P(span(e0,e2))` with `k e0` removed, while the
last-boundary locus is `P(span(e0,e1))` with the same intersection point
removed. Thus the loci have no common rank-two kernel over any extension,
although (10) holds and the common-middle argument closes the product bound.

## Exact diagnostics and current leverage

On the exact D29/G6 Route-1 fixture, 93 of the 110 current survivors have
`min(e,f)<=2`; all 93 were already intercepted by the existing line or
aligned two-arrow contraction screens. All 110 survivors already satisfy
the numerical inequality (1). On the full 6,004-profile fixture, every
profile that violates (1) is already closed by an earlier zero-solver
structural screen. The theorem therefore gives no new Route-1 closure or
solver avoidance on this fixture, so no redundant profile-only stage was
added.

The first rank-three kernel obstruction was also tested exactly over
`GF(2)` for `dim X=2,dim Y=3`. Among 714,240 transverse minimal
boundary-space pairs with dimensions `(3,3)`, there are 17,040 compatible
three-dimensional children and 336 for which both boundary contraction
spaces have upper rank exactly two. Every one of the 336 has a common
rank-two kernel line. Complete smaller covers and 167 modest random larger
tests found no exception in those sampled scopes. The explicit
common-middle example above explains why this empirical shared-kernel
pattern cannot be extrapolated to arbitrary arrow dimension.

The ignored reproducers are:

```text
.research-scratch/cartan-determinant-counterexample/
  coupled-product-impact/measure.py
  coupled-kernel-lines/search.py
```

## Canonical implications

- Strengthen Claim 52 by the rectangular and boundary-expansion criteria
  and by the coupled product theorem whenever one child has dimension at
  most three.
- Do not add a redundant Route-1 profile screen on the current fixture.
- Treat pairs with both child dimensions at least four as the first
  dimension-only branch not covered by this theorem.
