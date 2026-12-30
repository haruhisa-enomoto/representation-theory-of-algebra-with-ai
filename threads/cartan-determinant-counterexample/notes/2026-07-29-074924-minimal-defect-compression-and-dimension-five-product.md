# Minimal-defect compression and the dimension-five product bound

Date: 2026-07-29T07:49:24+09:00

Agent: codex, with proof development by `audit_coupled_product` and
`coupled_product_e4`, and independent audits by `audit_coupled_product` and
`audit_dim3_canonical`

Status: proved/agent

## Setup

Use the coupled cubic-child notation

```text
A <= X tensor Y,       C <= Y tensor X,
A intersect tau(C)=0,
E <= (A tensor X) intersect (X tensor C),
F <= (C tensor Y) intersect (Y tensor A),
```

and

```text
e=dim E,       f=dim F,
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E),
u=dim W0,      v=dim W1.
```

For either boundary contraction space of `E`, let `r` be its upper rank and
let

```text
delta=max_(L<=X*) (rho(L)-dim L)
```

be its expansion defect for the actual outer-covector parametrization.
The defect is not an invariant of the abstract operator space alone.

All arguments may be made after extension to an algebraic closure. Flat
base change preserves transversality, the defining intersections, and their
dimensions. Upper ranks and defects are recomputed after extension, so the
argument also handles rank jumps from a finite base field.

## Minimal-defect compression theorem

Suppose one reduced `E`-boundary contraction space has

```text
1<=r<=e-2,       delta=r-1.                           (1)
```

Then

```text
u+v<=ef.                                               (2)
```

The rank-one case is the aligned rectangular-child theorem, so assume
`r>=2`. Put `k=e-r>=2`. For two projectively distinct rank-`r` contractions
`s,t`, choose independent outer-covector lifts. Condition (1), applied to
their two-plane of parameters, gives

```text
rank(s,t)<=r+1.
```

Thus their `k`-dimensional kernels satisfy

```text
dim(ker s intersect ker t)>=k-1.                      (3)
```

The rank-`r` kernels therefore form a clique in the Grassmann graph of
`k`-planes in `E`. Every such clique is contained in a star or a top:

- in a star, all kernels contain one fixed `(k-1)`-plane;
- in a top, all kernels lie in one fixed `(k+1)`-plane `H`.

If all rank-`r` kernels were equal, that common nonzero kernel would already
contradict reducedness by density. For completeness, take two distinct
kernels, let their intersection be `D` and their sum be `H`. A third kernel
satisfying (3) either contains `D` or lies in `H`. If one does not contain
`D`, then (3) forces every other kernel into `H`; otherwise all contain `D`.

The star is impossible. Since `k-1>0`, it gives a nonzero common kernel on
the nonempty Zariski-open dense rank-`r` locus and hence on the entire
reduced operator space. We are therefore in the top case.

Every rank-`r` map restricts to rank at most one on `H`, because its kernel
is a `k`-plane inside the `(k+1)`-plane `H`. Determinantal closure extends
this to every map in the contraction space. The restricted space has zero
common kernel, so the rank-one-space dichotomy gives one common image line.
Tensorially, after factor reversal if necessary,

```text
H=P tensor k c <= E,
h=dim P=dim H=e-r+1,       0!=c in C.                 (4)
```

The following balanced-compression argument finishes the proof. A
contraction of the opposite boundary for which the corresponding contraction
of `c` is nonzero maps (4) onto an `h`-plane. Hence opposite upper rank below
`h` is impossible.

If the opposite upper rank is `h`, every complementary vector of `E`
contracts into that same `h`-plane. Projection modulo `P`, followed by
coefficientwise local linear dependence, gives two alternatives:

- `rank c>=2`, when every complementary vector lies back in `H`, impossible
  because `H<E`;
- `rank c=1`, when all of `E` lies in `P tensor k y tensor X` for one
  middle line `k y<=Y`.

In the second alternative, define

```text
F_L=F intersect (k y tensor X tensor Y),
F_R=F intersect (Y tensor X tensor k y).
```

The ordinary product bounds give

```text
u<=e dim F_L,       v<=e dim F_R.
```

Transversality gives `F_L intersect F_R=0`, since a nonzero common tensor
would be `y tensor x tensor y` with
`y tensor x in C` and `x tensor y in A`. Thus (2) follows.

Finally, if the opposite upper rank is at least `h+1`, its defect is at
least `h`. Together with (1),

```text
(r-1)+h=e,
```

so the boundary-expansion criterion proves (2). This exhausts the opposite
rank possibilities.

## Two general corollaries

First, any `R(1,1)` boundary contraction space proves the coupled product
bound in every child dimension. Its compression hyperplane has dimension
`e-1`. Opposite upper rank below `e-1` is impossible, equality gives a
common middle line by balanced compression, and upper rank `e` combines
with the rank-two defect to trigger expansion. An upper-rank-one degeneration
is rectangular.

Second, if both `E`-boundary contraction spaces have upper rank at most two,
then (2) holds. Rank at most one is rectangular. For child dimension at most
four this is contained in the already proved low-dimensional theorem. For
`e>=5`, the reduced upper-rank-two classification over the algebraic closure
gives either an `R(1,1)` space or two-dimensional essential target; the
primitive three-by-three alternating model cannot have source dimension
`e>=5`. An `R(1,1)` side closes by the first corollary. If both essential
targets have dimension two, then `E` lies in a universal two-by-two overlap
of dimension at most four, impossible.

The classification input is C. de Seguins Pazzis, *Primitive spaces of
matrices with upper rank two over the field with two elements*,
arXiv:1405.1575v3, source lines
`165--191`
and
`204--235`.

## Five-dimensional children

If `e=5`, then

```text
u+v<=5f.                                               (5)
```

Order the two boundary upper ranks as `r>=s`. Upper rank at most one is
rectangular. If `r+s>=7`, the two single-contraction defects total at least
five. The only remaining pairs are

```text
(4,2),       (3,3),       (3,2),       (2,2).
```

- For `(4,2)`, rank four contributes defect at least three. Rank two has
  minimal defect one, when the minimal-defect theorem applies, or defect at
  least two, when expansion applies.
- For `(3,3)`, a side of minimal defect two closes by the theorem. If
  neither side has minimal defect, both defects are at least three and
  expansion applies.
- For `(3,2)`, minimal defect on either side closes by the theorem. Otherwise
  the defects are at least three and two, respectively, so expansion
  applies.
- The `(2,2)` case is the second general corollary.

This proves (5). Combining it with the dimension-at-most-four theorem and
exchanging the two sources gives, over every field,

```text
min(e,f)<=5       implies       u+v<=ef.               (6)
```

## Current computational leverage

Every current D29/G6 survivor already has a cubic child of dimension at most
three and obeys the numerical product conclusion. Neither the
minimal-defect theorem nor (6) gives a new profile-only closure on that
fixture, so no redundant Route-1 stage should be added. The structural
criteria remain available for presentation-level screening and for future
larger profiles.

## Canonical implications

- Strengthen Claim 52's coupled product conclusion from child dimension
  four to child dimension five.
- Add the dimension-independent minimal-defect, `R(1,1)`, and
  two-upper-rank-two criteria to Claim 52.
- Treat pairs with both cubic-child dimensions at least six as the first
  dimension-only branch not covered by the low-dimensional theorem.
