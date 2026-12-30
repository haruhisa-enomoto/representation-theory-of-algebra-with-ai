# Auslander--Reiten knitting preserves the Cartan determinant

Date: 2026-08-09T23:47:34+09:00
Agent: codex

## Statement

Let `Lambda` be a finite-dimensional algebra over an algebraically closed
field `k`. Let

```text
0 -> X -> Y -> Z -> 0
```

be an Auslander--Reiten sequence, and let `M` be a basic module with `Y` in
`add(M)`.

1. If `X` is in `add(M)` and `Z` is not, then

   ```text
   det C(End_Lambda(M direct_sum Z)) = det C(End_Lambda(M)).
   ```

2. Dually, if `Z` is in `add(M)` and `X` is not, then

   ```text
   det C(End_Lambda(M direct_sum X)) = det C(End_Lambda(M)).
   ```

Here repeated isomorphic summands are removed before forming the basic
endomorphism algebra. Consequently every finite sequence of
Auslander--Reiten knitting additions preserves the Cartan determinant.

If `Lambda` is representation-finite and a basic generator-cogenerator `M`
can be knitted to the direct sum `G` of all indecomposable `Lambda`-modules,
then

```text
det C(End_Lambda(M)) = 1.
```

In particular, this applies to the complete-slice resolution algebras of Hu--
Yin. A complementary-minor calculation below extends determinant one to both
of their explicit self-injective Nakayama families `End(S_t^delta)` and
`End(N_t^delta)` throughout their finite-global-dimension range. They cannot
yield a counterexample to the Cartan determinant conjecture.

Status: proved/agent.

## Proof of determinant preservation

Write

```text
M = M_1 direct_sum ... direct_sum M_r
```

with pairwise nonisomorphic indecomposable summands, and put

```text
H(M)_(i,j) = dim_k Hom_Lambda(M_i,M_j).
```

Because `k` is algebraically closed, `End(M_i)/rad End(M_i)=k`. The
endomorphism algebra `End_Lambda(M)` is basic, and its Cartan matrix is
`H(M)` up to transpose. It is therefore enough to compare determinants of
these Hom-dimension matrices.

Suppose first that `X` belongs to `add(M)` and append `Z` as the last summand.
For every indecomposable summand `U` of `M direct_sum Z`, applying
`Hom_Lambda(U,-)` to the Auslander--Reiten sequence gives

```text
dim Hom(U,Z)
  = dim Hom(U,Y) - dim Hom(U,X) + delta_(U,Z).
```

Indeed, every map `U -> Z` factors through the right almost-split map
`Y -> Z` unless `U=Z`; for `U=Z` its image is `rad End(Z)`, whose cokernel is
one-dimensional. Express `X` and `Y` by their multiplicities in `add(M)`.
In `H(M direct_sum Z)`, the elementary column operation

```text
column(Z) <- column(Z) - column(Y) + column(X)
```

therefore changes the last column into the last standard basis vector. The
resulting matrix is block triangular with upper-left block `H(M)`, so

```text
det H(M direct_sum Z) = det H(M).
```

If instead `Z` belongs to `add(M)` and `X` is appended, apply
`Hom_Lambda(-,U)`. The left almost-split map `X -> Y` gives

```text
dim Hom(X,U)
  = dim Hom(Y,U) - dim Hom(Z,U) + delta_(X,U).
```

The corresponding elementary row operation changes the row indexed by `X`
into its standard basis row and gives the same determinant equality.

## Complete slices have determinant one

Hu--Yin's knitting theorem says that the two additions above preserve
finiteness of global dimension. More particularly, for a representation-
finite self-injective algebra, a generator-cogenerator containing a complete
slice can be knitted until it contains every indecomposable module. See
Hu--Yin, *Rigidity dimensions of self-injective Nakayama algebras*,
arXiv:2311.12697v1, source lines 613--647. Their explicit modules
`S_t^delta` and `N_t^delta` and the certified parameter range occur at source
lines 728--763.

Let `G` be the final full additive generator. Then `End_Lambda(G)` is the
Auslander algebra of `Lambda` and has global dimension at most two. Zacharia's
Theorem A gives Cartan determinant one for every Artin algebra of global
dimension two; the global-dimension-zero and -one cases also have determinant
one. See
`references/derived/text/zacharia-cartan-gldim-two.txt`, lines 99--115.
Repeated determinant preservation along the knitting sequence now gives

```text
det C(End_Lambda(M)) = det C(End_Lambda(G)) = 1.
```

## The gapped Nakayama families

The preceding argument immediately covers Hu--Yin's parameters `delta=0,1`,
but their finite-global-dimension range also allows `2<=delta<=n` when the
Loewy length `m` is strictly larger than the number `n` of simple modules.
Those gapped modules need not themselves contain a complete slice. We now
compute their determinant without assuming that they knit to the full
Auslander generator.

Write `L_x^a` for the length-`a` uniserial module with top `x`, with vertex
labels modulo `n`, and put

```text
G = Lambda direct_sum L_0^1 direct_sum ... direct_sum L_0^(m-1).
```

This module contains a complete slice, so its Hom-dimension matrix `H=H(G)`
has determinant one by the preceding section. In the right-module convention
used for the calculation,

```text
dim Hom(L_x^a,L_y^b)
 = #{r : max(0,b-a)<=r<=b-1 and y+r=x mod n}.
```

Order the vertical summands by the lengths `1,...,m-1`, followed by the `n`
indecomposable projectives. For `m>n`, direct multiplication using this Hom
formula gives the following exact formula for the vertical-by-vertical block
`K` of `H^(-1)`:

```text
K_(a,b) = [b=a] - [b=a-1]
          + [b=a+n-1] - [b=a+n]
          + [b=a+n-m-1] - [b=a+n-m],
```

where an indicator with an index outside `1,...,m-1` is zero. In particular,

```text
K_(a,a)=1,
K_(a,b)=0 when 0<b-a<n-1.
```

Thus every principal block of `K` supported on at most `n-1` consecutive
vertical lengths is lower triangular with diagonal one.

After removing repeated or zero summands, `S_t^delta` is obtained from `G` by
deleting exactly the consecutive lengths

```text
t+1, t+2, ..., t+delta-1.
```

For `delta<=1` this set is empty. For `2<=delta<=n` it has `delta-1<=n-1`
members, so the corresponding principal block of `H^(-1)` has determinant
one. Jacobi's complementary-minor identity now gives

```text
det H(S_t^delta)
 = det H(G) * det H^(-1)[deleted lengths, deleted lengths]
 = 1.
```

Hu--Yin connect `S_t^delta` and `N_t^delta` by knitting both to the common
enlargement displayed in their proof (arXiv:2311.12697v1, source lines
760--774). The determinant-preservation result above therefore gives

```text
det H(N_t^delta)=det H(S_t^delta)=1.
```

This proves determinant one for both families in every parameter range of
their Proposition `gldimM`: when `m=n`, only `delta=0,1` occur; when `m>n`,
the preceding complementary-minor argument covers all `delta<=n`.

## Campaign consequence

This closes a broad theoretical compiler, not just a finite list of examples:
finite global dimension obtained by adding Auslander--Reiten mesh vertices
from a complete slice cannot carry the Cartan form into the negative
determinant component. A successful endomorphism-algebra construction must
use a finite-global-dimension mechanism not connected to an Auslander algebra
by these knitting additions, or must introduce genuinely different
determinant-changing data.

## Canonical implications

- Add Claim 63: Auslander--Reiten knitting preserves the Cartan determinant;
  complete-slice resolution algebras have determinant one; and Hu--Yin's
  gapped `S/N` Nakayama families have determinant one by the complementary-
  minor calculation.
- Remove the Hu--Yin self-injective Nakayama `S/N` families from the active
  counterexample construction lane.
- Retain noncommutative resolutions as a general lane, but require a mechanism
  outside determinant-neutral almost-split additions.
