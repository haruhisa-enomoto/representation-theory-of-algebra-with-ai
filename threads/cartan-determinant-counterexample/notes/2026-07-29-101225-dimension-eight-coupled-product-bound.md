# The coupled cubic-child product bound through dimension eight

Date: 2026-07-29T10:12:25+09:00

Agent: codex, with independent proof development and audit by
`audit_coupled_product` and a second audit by `audit_dim3_canonical`

Status: proved/agent

## Statement

Use the coupled-child notation

```text
A<=X tensor Y,       C<=Y tensor X,
A intersect tau(C)=0,
E<=(A tensor X) intersect (X tensor C),
F<=(C tensor Y) intersect (Y tensor A),
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Put `e=dim E` and `f=dim F`. Suppose `e>=7`. If one reduced boundary
contraction space of `E` has upper rank three and the other has upper rank
`r<=e/2`, then

```text
dim W0+dim W1<=ef.                                    (1)
```

Consequently, over every field,

```text
min(e,f)<=8 implies dim W0+dim W1<=ef.                (2)
```

Boundary ranks are recomputed after extension to an algebraic closure.

## A nonsemiprimitive rank-three boundary

Let `S` be the upper-rank-three boundary. If `S` is not semiprimitive, its
standard reduction gives a hyperplane `H<E` on which the restricted space
has upper rank at most two and zero common kernel.

Upper rank at most one gives a fixed image line, so `H` has a common
middle. For upper rank two, the reduced classification leaves a
two-dimensional essential target or `R(1,1)`; the primitive alternating
space has three-dimensional source and cannot occur on `H`, whose dimension
is at least six.

An `R(1,1)` restriction contains an `(e-2)`-dimensional compression into a
line. Since

```text
e-2>e/2>=r,
```

this is incompatible with the opposite upper rank. If the essential target
is a two-plane, a rank-two opposite evaluation would be injective on that
plane and hence have rank `e-1>r` on `H`. The evaluation family therefore
has upper rank at most one. Its zero common kernel forces a fixed image line,
again giving a common-middle hyperplane. The common-middle hyperplane bound
from the dimension-seven proof gives (1).

## A semiprimitive rank-three boundary

Assume `S` is semiprimitive. Atkinson's upper-rank-three theorem shows that
`S` is not primitive because its source dimension is at least seven.
Consequently there is a target line `ell` for which

```text
Sbar:E -> T/ell
```

has upper rank at most two. Put

```text
K=ker Sbar=P tensor ell,       q=dim K.
```

If `q>r`, an opposite contraction nonzero on `ell` has rank at least `q`,
contradicting its upper rank `r`. If `q=r`, the balanced-compression lemma
applies. It either forces every complementary vector back into `K`, which
is impossible because `q<e`, or gives a middle line; the latter is the full
common-middle case and proves (1). Thus

```text
q<r<=e/2.                                             (3)
```

Reduce `Sbar` on `E/K` and its essential target. Its source dimension is at
least five. The upper-rank-two classification leaves a target of dimension
at most two or `R(1,1)`; the primitive alternating source has dimension
three. The `R(1,1)` alternative lifts to a hyperplane of `E` whose image
under `S` lies in `ell` plus one further target line, contrary to
semiprimitivity. Restoring `ell`, the essential target of `S` therefore has
dimension at most three. Upper rank three makes it exactly three. Write it
as `C0`, so

```text
E<=X tensor C0,       dim C0=3,
```

and `C0` is the minimal such target.

Evaluate the last `X` factor of `C0<=Y tensor X`. This gives a reduced
operator space

```text
R<=Hom(C0,Y)
```

with zero common kernel. A rank-three evaluation would be injective on
`C0`; its tensor extension would then have rank `e` on `E`, contrary to the
opposite upper rank `r<e`. Hence `R` has upper rank at most two.

If its upper rank is at most one, the rank-one-space dichotomy and zero
common kernel give a fixed image line. Thus `E` has a common middle and
(1) follows.

Suppose instead that `R` has upper rank two. For a rank-two evaluation with
kernel line `L<=C0`, the induced opposite contraction has rank at most `r`,
so

```text
dim(E intersect (X tensor L))>=e-r>=e/2.              (4)
```

Two distinct kernel lines give disjoint subspaces in (4). If
`2(e-r)>e`, this is impossible. In the equality case `e=2r`, both fibers
have dimension exactly `r`, their direct sum is all of `E`, and

```text
E<=X tensor (L+L').
```

This contradicts the essential target dimension three. Thus every
rank-two evaluation has one kernel line. The rank-two locus is nonempty and
Zariski dense, so every member of `R` kills that line, contrary to the zero
common kernel. This proves (1).

## Closing dimension eight

The existing expansion, minimal-defect, one-sided upper-rank-two, and
dimension-seven results leave, for an eight-dimensional selected child,
only boundary ranks `(4,3)` with defects `(4,3)`. The theorem closes this
case, proving (2) after exchanging `E,F`.

At dimension nine the same criteria and the theorem leave exactly

```text
boundary ranks (5,3), defects (5,3);
boundary ranks (4,4), defects (4,4).
```

## Literature locators

- M. D. Atkinson, *Primitive spaces of matrices of bounded rank. II*,
  J. Austral. Math. Soc. Ser. A **34** (1983), 306--315; field-size
  hypothesis and rank-three classification at
  `atkinson-primitive-spaces-bounded-rank-ii.txt`,
  lines 47--48 and 323--329.
- C. de Seguins Pazzis, *Primitive spaces of matrices with upper rank two
  over the field with two elements*, arXiv:1405.1575v3; definitions and
  reduced/nonprimitive split at source lines
  `165--235`.

## Canonical implications

- Strengthen Claim 52 from `min(dim E,dim F)<=7` to `<=8`.
- Replace the two-upper-rank-three clause by the stronger
  upper-rank-`(3,r)` theorem for `r<=e/2`.
- Focus the next dimension-only attack on the two recorded
  nine-dimensional residuals.
