# A line child bounds both next layers in every degree

Date: 2026-07-28T08:58:44+09:00

Agent: codex

Status: proved/agent for the all-field theorem; verified-computationally for
the stated D29/G6 comparison

## Statement

Let `X,Y` be finite-dimensional vector spaces over a field. Let `E` and `F`
be two consecutive source-indexed quotient-dual layers in alternating tensor
spaces, and suppose `dim E=r>=1` and `dim F=1`. Their two universal child
spaces have the form

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E),
```

up to exchanging `X` and `Y`. Then

```text
dim W0<=r,       dim W1<=r,
dim W0+dim W1<=r+1.
```

Consequently, for every `n>=2`, if the quotient-dual radical-layer
dimensions of a split-basic rank-two algebra have

```text
(h_n(s),h_n(1-s))=(r,1)
```

for one orientation `s`, then finite global dimension forces

```text
h_(n+1)(0)<=r,
h_(n+1)(1)<=r,
h_(n+1)(0)+h_(n+1)(1)<=r+1.
```

This statement is characteristic-free. Unlike the sharper cubic-to-quartic
parts of Claim 53, it uses neither quadratic transversality nor an arrow-space
dimension.

## Proof

Write `F=kf`. Every subspace of `X tensor F` has the form `H tensor F` for a
unique `H subset X`; similarly every subspace of `F tensor X` has the form
`F tensor K`. Hence

```text
W0=H tensor F,       W1=F tensor K
```

for subspaces `H,K subset X`.

Choose a contraction of the final factor of `f` which is nonzero, and call
its value `c`. Contracting the corresponding final factor embeds `W0` into
`E` and identifies its image with `H tensor c`. Thus
`dim W0=dim H<=dim E=r`. A nonzero contraction of the first factor of `f`
similarly embeds `W1` into `E` with image `a tensor K` for a fixed nonzero
tensor `a`, giving `dim W1<=r`.

The two image subspaces

```text
U=H tensor c subset E,       V=a tensor K subset E
```

intersect in dimension at most one. Indeed, a nonzero equality

```text
h tensor c=a tensor k
```

forces pure-tensor factorization through one intermediate line. The fixed
nonzero tensors `a` and `c` then determine the lines of both `h` and `k`, so
all nonzero elements of `U intersect V` are proportional. Therefore

```text
dim W0+dim W1
 =dim U+dim V
 =dim(U+V)+dim(U intersect V)
 <=r+1.
```

For quotient-dual radical layers, the ideal property gives the two displayed
child inclusions at every consecutive degree. Applying the tensor statement
with the factors exchanged when parity changes proves the algebraic
consequence.

## Implementation and exact comparison

`rank_two_all_degree_line_child_certificate` checks every consecutive
degree, every orientation with an opposite line, both component bounds, and
the coupled total bound. Route 1 applies it before constructing its numerical
systems. Candidate and cached-artifact validation recompute the certificate.

On the complete D29/G6 Profile/Route-1 fixture of all 6,004 binary profiles
with a one- or two-arrow direction, the screen intercepts 671 profiles and
reduces survivors from 237 to 213. Prescreen calls fall from 5,179 to 4,832,
solver calls from 4,039 to 3,759, and exact infeasibility audits from 1,580
to 1,488. The paired exact computation is recorded in
[`rank-two-all-degree-line-child.md`](../../../results/cartan-determinant-counterexample/rank-two-all-degree-line-child.md).

## Canonical implications

- Add the all-degree line-child theorem as Claim 54.
- Apply its exact profile certificate before generic Route-1 construction.
- Retain Claim 53: its transversality-dependent component, low-rank total,
  saturation, and arrow-dimension bounds are strictly sharper at the
  cubic-to-quartic transition.
