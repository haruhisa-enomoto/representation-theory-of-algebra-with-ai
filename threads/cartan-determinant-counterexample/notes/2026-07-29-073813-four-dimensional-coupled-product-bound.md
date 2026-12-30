# Four-dimensional coupled cubic-child product bound

Date: 2026-07-29T07:38:13+09:00

Agent: codex, with proof development by `coupled_product_e4` and independent
audits by `audit_coupled_product` and `audit_dim3_canonical`

Status: proved/agent

## Statement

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

Then

```text
e=4       implies       u+v<=4f.                      (1)
```

Together with the preceding dimension-at-most-three theorem and source
exchange, this proves

```text
min(e,f)<=4       implies       u+v<=ef.               (2)
```

## Boundary ranks

Extend scalars to an algebraic closure `K`. Flat base change preserves
transversality, every displayed intersection, and all dimensions in (1).
Boundary ranks can increase after extension, so all rank and defect
arguments below are made anew over `K`.

Let

```text
S_C <= Hom(E,C),       S_A <= Hom(E,A)
```

be the spaces obtained by contracting the first and last `X` factors of
`E`, respectively. Restrict their targets to the spans of all images.
Both operator spaces are then reduced: their common kernels are zero because
`E` embeds in both boundary tensor products. Write `r_C,r_A` for their upper
ranks.

The boundary-expansion defect from Claim 52 is defined using subspaces of
the relevant outer-covector parameter space, not merely from the abstract
operator space. A single contraction of rank `r` gives defect at least
`r-1`. Hence the expansion theorem proves (1) if

```text
r_C+r_A>=6.                                         (3)
```

An upper-rank-at-most-one boundary space has a common image line by the
rank-one-space dichotomy, since a common kernel is impossible. It therefore
makes `E` an aligned rectangular child, which also proves (1).

It remains to analyze the upper-rank pairs `(2,2)` and `(3,2)`, up to
order. Two lemmas do this.

## Compression hyperplanes force a common middle line

Suppose one boundary operator space has a compression hyperplane. After
factor reversal if necessary, this means

```text
H=P tensor k c <= E,
dim P=3,       0!=c in C.                            (4)
```

Assume that the opposite boundary operator space has upper rank at most
three. Then there is a line `k y<=Y` such that

```text
E<=P tensor k y tensor X.                            (5)
```

Choose `z in E\H`. For `lambda in X*`, put

```text
c_lambda=(1 tensor lambda)c in Y.
```

Whenever `c_lambda!=0`, contraction of the last `X` factor maps `H` onto
the three-plane `P tensor k c_lambda`. The upper-rank-three hypothesis
therefore forces the contraction `z_lambda` into the same plane. This holds
on the nonempty Zariski-open set on which `c_lambda!=0`.

Projection of the first `X` factor modulo `P` now vanishes on that open set
and hence identically. Thus `z in P tensor Y tensor X`. For a basis
`p_1,p_2,p_3` of `P`, write

```text
z=sum_i p_i tensor d_i,       d_i in Y tensor X.
```

Uniqueness of the coefficients gives

```text
d_i(lambda) in k c(lambda)
```

on the same open set, hence
`c(lambda) wedge d_i(lambda)=0` for every `lambda`.

We use the following elementary local-linear-dependence fact. If linear maps
`c,d:X*->Y` have dependent values at every input, then:

- if `rank c>=2`, there is one scalar `alpha` with `d=alpha c`;
- if `rank c=1`, then `im d<=im c`.

For the first assertion, choose two inputs with independent `c`-images and
compare those inputs, their sum, and then an arbitrary third input. Adding
the first two inputs also handles `ker c`. For the second, use the dense
open set where `c` is nonzero.

If `rank c>=2`, every `d_i` is a scalar multiple of `c`, placing `z` in
`H`, a contradiction. Thus `rank c=1`; write `c=y tensor q`. Every `d_i`
has image in `k y`, so both `z` and (4) lie in the right-hand side of (5).
Since `E=H+kz`, this proves (5).

## A target-two space of defect one is compressed

Let

```text
S<=Hom(E,T),       dim E=4,       dim T=2,
```

be reduced of upper rank two. Assume that its boundary-expansion defect for
the given outer-covector parametrization is one.

For two projectively distinct rank-two maps in `S`, choose independent
outer-covector lifts. The combined map has rank at most three, since a
two-plane of parameters can have contraction rank at most `2+1`. Their
two-dimensional kernels therefore meet. The projectivized kernels of all
rank-two maps form a pairwise-intersecting family of lines in `P(E)=P^3`;
proportional maps have the same line.

Every pairwise-intersecting family of projective lines in `P^3` is
concurrent or coplanar. To see this, take two distinct lines and their
spanning plane. A third line not passing through their intersection lies in
that plane, after which every line meeting all three must also lie there.

Concurrency is impossible. The rank-two locus is a nonempty Zariski-open
dense subset of `S`, so a vector killed by every rank-two map would be
killed by every map in `S`, contrary to reducedness. Thus all rank-two
kernels lie in one hyperplane `H<=E`. Restriction to `H` has upper rank at
most one, first on the dense rank-two locus and hence everywhere. Moreover,

```text
intersection_(s in S) ker(s|H)=0.
```

The rank-one-space dichotomy now forces all restrictions `s|H` to have a
common image line. Thus `S` is contained in `R(1,1)`: it has a compression
hyperplane.

## Exhausting the boundary-rank cases

Over `K`, a reduced upper-rank-two operator space with four-dimensional
source either has two-dimensional essential target or is contained in
`R(1,1)`. Indeed, the only primitive upper-rank-two space over a field with
more than two elements is the three-by-three alternating space, while the
standard reduced/nonprimitive split leaves precisely the two alternatives
above. The exact literature input is C. de Seguins Pazzis,
*Primitive spaces of matrices with upper rank two over the field with two
elements*, arXiv:1405.1575v3, source lines
`165--191`
and
`204--235`.

Consider first `(r_C,r_A)=(2,2)`. If either side is contained in `R(1,1)`,
the compression-hyperplane lemma applies because the opposite upper rank is
at most three, and gives (5). Otherwise both essential targets are
two-planes `C_0<=C` and `A_0<=A`. Then

```text
E <= (A_0 tensor X) intersect (X tensor C_0).
```

The ordinary product bound makes this universal overlap at most
four-dimensional. It contains the four-plane `E`, so equality holds.
Claim 14's saturation normal form gives

```text
A_0=P tensor k y,       C_0=k y tensor Q,
```

and again `E` has a common middle line.

Now take `(r_C,r_A)=(3,2)`. The rank-three side contributes defect at least
two. If the rank-two side is contained in `R(1,1)`, the
compression-hyperplane lemma applies. Otherwise it has two-dimensional
essential target. Defect at least two closes (1) by expansion. The only
remaining value is defect one, when the target-two lemma converts this side
to `R(1,1)` and the compression-hyperplane lemma applies.

These cases, (3), and the rectangular upper-rank-one case exhaust all
boundary-rank pairs.

## Common-middle coupling

The final step works for arbitrary `e`. If

```text
E<=X tensor k y tensor X,
```

put

```text
F_L=F intersect (k y tensor X tensor Y),       s=dim F_L,
F_R=F intersect (Y tensor X tensor k y),       t=dim F_R.
```

The fixed middle factor forces `W0` through `F_L` and `W1` through `F_R`.
The ordinary overlap product bound gives

```text
u<=es,       v<=et.                                  (6)
```

Also `F_L intersect F_R=0`: a nonzero vector in that intersection is
`y tensor x tensor y` for some nonzero `x`, and membership in
`F<=(C tensor Y) intersect (Y tensor A)` would give

```text
y tensor x in C,       x tensor y in A,
```

contrary to `A intersect tau(C)=0`. Hence `s+t<=f`, and (6) proves
`u+v<=ef`. This completes (1) and (2).

## Current computational leverage

The exact current D29/G6 Route-1 residual has 93 profiles with a cubic child
of dimension at most two and 17 more with a cubic child of dimension three.
Thus the preceding theorem already covers all 110 at the numerical product
level. The dimension-four extension creates no additional current closure
and should not be added as a redundant profile-only runner stage.

## Canonical implications

- Strengthen Claim 52's coupled product conclusion from child dimension
  three to child dimension four.
- Keep the theorem as a structural presentation-level constraint rather
  than a redundant current Route-1 screen.
- Treat pairs with both cubic-child dimensions at least five as the first
  dimension-only branch not covered by this argument.
