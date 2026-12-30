# The rank-two orientation energy for image-closed subcategories

Date: 2026-08-12T18:12:22+09:00
Agent: codex
Type: theorem
Strand: BIP-I

## Summary

Let `Q` be an orientation of `A_n`, let

```text
w=w_1...w_(n-1),       w_i in {L,R},
N=n(n+1)/2,
R_I(Q;q)=sum_(Z in L_I(kQ))q^|Z|.
```

Define the rank-two orientation defect

```text
D_2(w)=sum_(1<=i<j<=n-1, w_i=w_j) i(n-j).          (1)
```

Then, over every field,

```text
[q^2]R_I(Q;q)=binom(N,2)-D_2(w).                   (2)
```

This coefficient has exact, strict orientation extrema.  It is uniquely
maximal at the two alternating source--sink orientations and uniquely
minimal at the two equioriented orientations.  If `w_alt` is alternating,
then

```text
D_2(w_alt)=
  m(m-1)(2m^2-2m-1)/6       if n=2m,
  m^2(m-1)(m+1)/3           if n=2m+1.              (3)
```

For an equioriented word,

```text
D_2(w_lin)=binom(n+1,4).                            (4)
```

Thus the degree-two part of coefficientwise bipartite maximality `BIP-I`
holds in all rank, with no field restriction.  The result is stronger than
an extremal inequality: (1) is an exact finite orientation energy, and its
gap from the bipartite value is a sum of nonnegative squares over all
contiguous subwords.

All statements below are `proved/agent`.

## 1. Two intervals force precisely their nontrivial image

The interval modules of `kQ` are bricks, and the Hom-space between two of
them has dimension at most one.  For two distinct intervals, at most one
of the two Hom directions is nonzero.  These assertions also follow
immediately from the oriented-overlap Hom rule in `image-closed:49`.

We first isolate a small additive-category observation.  Suppose `X,Y` are
bricks with

```text
Hom(Y,X)=0,       Hom(X,Y)=k phi.
```

A morphism between two objects of `add{X,Y}` is a block matrix whose
diagonal blocks are scalar matrices and whose sole possible off-diagonal
block is a scalar matrix times `phi`.  Ordinary row and column operations
first reduce the two diagonal blocks.  Off-diagonal operations clear every
entry meeting a diagonal pivot, and ordinary row and column reduction then
reduces the remaining scalar block.  Hence the morphism is isomorphic to a
direct sum of zero maps, identity maps of `X` or `Y`, and copies of `phi`.
Consequently

```text
add{X,Y} is image-closed
<=> im(phi) belongs to add{X,Y},                    (5)
```

with the right side understood as automatic when the cross Hom-space is
zero.  This also proves directly that no collective matrix map produces an
additional obstruction for a two-element family.

Now take two distinct interval modules.  If they are disjoint, every cross
map is zero.  If they are nested, every nonzero cross map has image equal
to the smaller interval.  The only possible failure of (5) is therefore a
crossing pair.  After interchanging the two intervals if necessary, write it
as

```text
I=[a,c],       K=[b,d],       a<b<=c<d.             (6)
```

Every nonzero cross map has image `[b,c]`, which is different from both
`I` and `K`.  The four boundary conditions in the oriented-overlap rule give

```text
Hom(I,K) != 0  <=> w_(b-1)=L=w_c,
Hom(K,I) != 0  <=> w_(b-1)=R=w_c.                  (7)
```

Thus `{I,K}` is not image-closed exactly when the two inner boundary arrows
in (6) have the same direction.  In that case its unique new indecomposable
image is `[b,c]`.

## 2. Exact coefficient formula

There are `binom(N,2)` unordered two-element interval families.  Fix the
inner boundary edges

```text
i=b-1,       j=c,       1<=i<j<=n-1.
```

There are `i` choices for `a` and `n-j` choices for `d`.  By (6)--(7), all
of those `i(n-j)` crossing pairs fail image closure precisely when
`w_i=w_j`.  Distinct crossing pairs are counted once.  Subtracting them
from all pairs proves (1)--(2).

## 3. The contiguous-subword form and strict extrema

For `1<=a<d<=n`, let `L_(a,d)` and `R_(a,d)` be the numbers of `L` and `R`
letters in the contiguous subword

```text
w_a w_(a+1) ... w_(d-1).
```

Double-counting a same-letter pair `i<j` by the choices `a<=i<j<d` gives

```text
D_2(w)=sum_(1<=a<d<=n)
 {binom(L_(a,d),2)+binom(R_(a,d),2)}.               (8)
```

For a binary word of length `ell`, the summand in (8) is minimized exactly
when the two letter counts differ by at most one, and is maximized exactly
when all letters agree.  An alternating orientation balances every
contiguous subword simultaneously.  Conversely, equality with its value in
(8) forces every length-two subword to be balanced, so the whole word is
alternating.  This proves the unique minimum of `D_2`, hence the unique
maximum in (2).

Similarly, a constant word maximizes every summand in (8).  Equality forces
every length-two subword to be constant, so the word is constant.  This
proves the other strict extremum.

There are two useful exact gap forms.  Encode `L,R` by signs
`epsilon_i in {+1,-1}`, put

```text
S_(a,d)=sum_(k=a)^(d-1)epsilon_k,       ell=d-a,
```

and let `ell mod 2` mean zero or one.  Since

```text
binom(L,2)+binom(R,2)=(ell^2+S^2-2ell)/4,
```

equation (8) yields

```text
D_2(w)-D_2(w_alt)
 =1/4 sum_(1<=a<d<=n){S_(a,d)^2-(ell mod 2)}.       (9)
```

Every summand in (9) is a nonnegative integer multiple of four before
division.  At the opposite end,

```text
D_2(w_lin)-D_2(w)
 =sum_(1<=a<d<=n)L_(a,d)R_(a,d)                    (10)
 =sum_(1<=i<j<=n-1, w_i!=w_j)i(n-j).
```

Equations (9)--(10) quantify the complete degree-two orientation spectrum.
In particular, the coefficient depends on all subword imbalances, not only
on the total number of turns.

## 4. Closed endpoint values

For a constant word, (8) becomes

```text
sum_(ell=2)^(n-1)(n-ell)binom(ell,2)=binom(n+1,4),
```

which proves (4).  For an alternating word, each length-`ell` subword has
letter counts `floor(ell/2),ceil(ell/2)`, so

```text
D_2(w_alt)=sum_(ell=2)^(n-1)(n-ell)
 {binom(floor(ell/2),2)+binom(ceil(ell/2),2)}.      (11)
```

Separating even and odd `ell` in (11) gives (3).  Therefore the extremal
coefficients themselves are

```text
max_Q [q^2]R_I(Q;q)=binom(N,2)-D_2(w_alt),
min_Q [q^2]R_I(Q;q)=binom(N,2)-binom(n+1,4).        (12)
```

## Canonical implications

- Add (1)--(12) as Claim 58.
- Mark the degree-two slice of `BIP-I` resolved in every rank and over every
  field.  Since the constant and linear coefficients are orientation
  independent, degree three is now the first open low-rank coefficient.
- Use the subword-energy form (8)--(9), rather than a one-parameter turn
  count, as the orientation statistic suggested by the exact theory.
