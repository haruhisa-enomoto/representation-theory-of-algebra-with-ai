# The coupled cubic-child product bound through dimension seven

Date: 2026-07-29T09:31:33+09:00

Agent: codex, with proof development by `audit_coupled_product` and
independent audit by `audit_dim3_canonical`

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

Put `e=dim E` and `f=dim F`, and write the product inequality as

```text
dim W0+dim W1<=ef.                                     (1)
```

Over every field, (1) holds whenever `min(e,f)<=7`. More generally, after
scalar extension to an algebraic closure and recomputation of ranks there,
it holds if `e>=7` and both reduced boundary contraction spaces of `E`
have upper rank three.

## A common-middle hyperplane

Suppose a hyperplane `H<E` satisfies

```text
H<=X tensor k y tensor X
```

for a line `k y<=Y`. Put

```text
F_L=F intersect (k y tensor X tensor Y),    s=dim F_L,
F_R=F intersect (Y tensor X tensor k y),    t=dim F_R.
```

Transversality gives `F_L intersect F_R=0`, hence `s+t<=f`.

Quotient the relevant middle `Y` factor by `k y`. The kernel of the
resulting map on `W0` is

```text
(H tensor Y) intersect (X tensor F_L),
```

of dimension at most `(e-1)s`. Its image is an overlap of a line with the
`(f-s)`-dimensional image of `F`, so it has dimension at most `f-s`.
Thus

```text
dim W0<=f+(e-2)s.
```

The corresponding last-factor quotient for `W1` gives

```text
dim W1<=f+(e-2)t.
```

Therefore

```text
dim W0+dim W1<=2f+(e-2)(s+t)<=ef.                    (2)
```

If all of `E` has a common middle, (1) instead follows from the
[full common-middle theorem](2026-07-29-065837-coupled-cubic-child-product-bound.md);
the hyperplane calculation above does not take `H=E`.

## Two upper-rank-three boundaries

Assume `e>=7` and both reduced `E`-boundary spaces have upper rank three.
Write one as `S<=Hom(E,T)`.

### The non-semiprimitive case

If `S` is not semiprimitive, there is a hyperplane `H<E` on which the
upper rank is at most two. The restriction has zero common kernel.

Upper rank at most one forces a fixed image line, giving a compression of
dimension `e-1>3`, incompatible with the opposing upper-rank-three
boundary.

At upper rank two, the reduced bounded-rank classification excludes the
primitive alternating space because the source has dimension at least six.
It leaves an essential two-dimensional target or `R(1,1)`.

- `R(1,1)` contains an `(e-2)`-dimensional compression into a line, again
  larger than the opposing upper rank.
- With a two-dimensional essential target `C0`, every opposite evaluation
  `C0->Y` has rank at most one: a rank-two evaluation would be injective
  and have rank `e-1` on `H`. The evaluation family has zero common kernel,
  so the rank-one-space dichotomy gives a fixed image line. Hence `H` has
  the common-middle form and (2) applies.

Thus a non-semiprimitive boundary proves (1).

### The semiprimitive case

Assume `S` is semiprimitive. Atkinson's rank-three theorem says that a
primitive upper-rank-three matrix space has source and target dimensions
`4` and one of `4,5,6`, up to transpose. Since `e>=7`, `S` is not
primitive. Hence there is a target line `ell<=T` such that the quotient
space

```text
Sbar:E -> T/ell
```

has upper rank at most two. Put

```text
K=ker Sbar={z in E:S(z)<=ell},       q=dim K.
```

Tensorially `K=P tensor ell`. If `q>3`, this is a compression larger than
the opposing upper rank. If `q=3`, the
[exact balanced-compression lemma](2026-07-29-074924-minimal-defect-compression-and-dimension-five-product.md)
applies: a complement either forces its middle generator to have tensor
rank one, giving a common middle, or forces the complement back into `K`.
In either case (1) holds.

It remains that `q<=2`. Reduce `Sbar` on `E/K` and its essential target.
The source has dimension at least five. The upper-rank-two classification
again leaves target dimension at most two or `R(1,1)`. The latter lifts to
a hyperplane of `E` whose image under `S` lies in a two-dimensional target,
contradicting semiprimitivity. Restoring `ell`, the essential target of
`S` has dimension at most three; upper rank three makes it exactly three.

Write this target as `C0`, so `E<=X tensor C0` and `dim C0=3`. Evaluate the
last `X` factor of `C0<=Y tensor X`. The resulting family
`R<=Hom(C0,Y)` has upper rank at most two and zero common kernel. A
rank-three evaluation would be injective on `C0` and induce rank `e` on
`E`, contradicting the opposing upper rank three.

Suppose `R` has upper rank two. For a rank-two evaluation with kernel line
`L<=C0`, the associated opposing contraction has rank at most three, so

```text
dim(E intersect (X tensor L))>=e-3.                   (3)
```

Two distinct such kernel lines give disjoint subspaces of `E`, each of
dimension at least `e-3`, but

```text
2(e-3)>e
```

for `e>=7`. Thus all rank-two evaluations have one kernel line. The
rank-two locus is nonempty and Zariski dense, so every evaluation kills
that line, contradicting the zero common kernel.

Consequently `R` has upper rank at most one. Its zero common kernel forces
a fixed image line, so the
[full common-middle theorem](2026-07-29-065837-coupled-cubic-child-product-bound.md)
gives (1). This proves the general two-rank-three-boundary statement.

## Closing dimension seven

Let the two boundary upper ranks of a seven-dimensional `E` be `r>=s`.
The [expansion-defect criterion](2026-07-29-065837-coupled-cubic-child-product-bound.md),
[minimal-defect compression theorem](2026-07-29-074924-minimal-defect-compression-and-dimension-five-product.md),
one-sided upper-rank-two theorem, and rectangular cases reduce the unclosed
numerical pairs to

```text
(5,3), (4,4), (4,3), (3,3).
```

The first three close by expansion or minimal-defect compression. The last
is precisely the two-upper-rank-three case just proved. Therefore
`e=7` implies (1). The
[existing results](2026-07-29-083820-one-sided-rank-two-and-dimension-six-product.md)
already cover `e<=6`, and
exchanging `E,F` gives the stated `min(e,f)<=7` theorem.

The dimension-only reduction at `e=8` now leaves just boundary ranks
`(4,3)` with exact expansion defects `(4,3)`.

## Literature locator

M. D. Atkinson, *Primitive spaces of matrices of bounded rank. II*,
J. Austral. Math. Soc. Ser. A **34** (1983), 306--315, assumes the field
has more elements than every matrix rank at
`atkinson-primitive-spaces-bounded-rank-ii.txt`,
lines 47--48. Theorem C's rank-three dimension list is at lines 323--329.
The proof above first extends to an algebraic closure and recomputes all
boundary ranks, so the field-size hypothesis holds. Flat scalar extension
preserves the dimensions and intersections needed to descend (1).

## Canonical implications

- Strengthen Claim 52 from `min(dim E,dim F)<=6` to `<=7`.
- Record the two-upper-rank-three theorem for every source dimension at
  least seven.
- Focus the next dimension-only coupled-product attack on the single
  `e=8`, boundary-rank `(4,3)`, defect `(4,3)` configuration.
