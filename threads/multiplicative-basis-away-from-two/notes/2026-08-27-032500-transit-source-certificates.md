# The two transit source categories are representation-infinite

Date: 2026-08-27T03:25:00+09:00
Agent: codex

## Result

This note defines two finite thin source categories, denoted `D` and `E`, and
proves directly that both are representation-infinite.  They are the two
universal occurrence shapes needed in the inward-port transit argument.

The proofs use only dimensions of representation spaces and base-change
orbits.  No affine-quiver classification, two-object classification, or
general theorem on Tits forms of bound quivers is used.

## 1. The four-arm source `D`

Let `D=kQ_D`, where `Q_D` has five vertices

```text
                 u
                 |
                 v
        l  →    c    →  r
                 |
                 v
                 d
```

and four arrows

```text
l→c,             u→c,             c→r,             c→d.
```

There are no relations.  Take dimension two at `c` and dimension one at
each arm.  The affine space of representations has dimension

```text
4·2=8,                                                       (1.1)
```

while the base-change group has dimension

```text
2²+4·1²=8.                                               (1.2)
```

Simultaneous scalar matrices act trivially because the support is connected.
Every orbit therefore has dimension at most `7`.  The eight-dimensional
representation space cannot be a finite union of such orbits.  Hence there
are infinitely many isomorphism classes of `D`-modules with this dimension
vector.  Krull--Schmidt then implies that `D` has infinitely many
indecomposable modules.

Equivalently, the displayed vector has elementary quadratic value

```text
2²+4·1²-4·2=0,
```

in agreement with Claim 12.

## 2. The one-relation source `E`

Let `E` have seven vertices

```text
                  u → u'
                  |
                  v
        l  →    c    → r
                  |
                  v
        l' →    d
```

and the six displayed arrows.  Impose the single relation

```text
(l→c)(c→r)=0.                                           (2.1)
```

No other path is killed or identified.  This is a thin normed category.

Choose dimensions

```text
dim c=3,             dim u=dim d=2,
dim l=dim r=dim u'=dim l'=1.                            (2.2)
```

Before the relation is imposed, the six arrow matrices have total dimension

```text
2·1 + 2·3 + 1·3 + 3·1 + 3·2 + 1·2 =22.    (2.3)
```

Here the terms correspond, in order, to `u→u'`, `u→c`, `l→c`,
`c→r`, `c→d`, and `l'→d`.

Relation `(2.1)` is one scalar equation: a row `B:k³→k` must annihilate
a column `A:k→k³`.  On the locus `A≠0`, the vector `A` varies in a
three-dimensional open set and `B` varies in its two-dimensional annihilator.
The other four arrow matrices are free and contribute `16` dimensions.
Thus the representation variety contains a constructible subset of dimension

```text
3+2+16=21.                                                (2.4)
```

The base-change group for `(2.2)` has dimension

```text
3²+2·2²+4·1²=21.                                  (2.5)
```

Again the common scalar subgroup fixes every representation on the connected
support, so every orbit has dimension at most `20`.  A constructible set of
dimension `21` cannot be a finite union of these orbits.  There are therefore
infinitely many isomorphism classes of `E`-modules with vector `(2.2)`, and
Krull--Schmidt makes `E` representation-infinite.

The same count can be remembered as

```text
Σ vertices d_v² - Σ arrows d_s d_t
                    + d_l d_r
 =21-22+1=0,                                             (2.6)
```

but `(2.3)`--`(2.5)` are the complete proof and do not invoke a bound-quiver
Tits theorem.

## 3. Exact use in the transit argument

For an inward pair

```text
μ:b→c,             τ:c→c,             ν:c→a,
```

the source `D` maps its four arrows to

```text
μ,                 τ,                 ν,                 τ.
```

Its four length-two paths map to `μν`, `μτ`, `τν`, and `τ²`.
It is therefore available when these are the required nonzero distinguished
images.

When representatives have been chosen with `μν=0`, the source `E` maps
its two copies of the first arm to `μ`, its two copies of the second arm to
`ν`, and its two vertical arrows to `τ`.  Its sole relation maps to
`μν=0`.  The assumed nonvanishing of the deeper arms is used only to verify
the finite protection table, not to prove the source category infinite.

Claim 26 now gives the exact remaining interface: either occurrence
contradicts representation-finiteness as soon as its finite table `(1.2)` is
verified.

## Canonical implications

- The infinite-type half of the inward-port transit lemma is reduced to two
  dimension counts of five and seven vertices.
- Future work must prove only the occurrence protection noncontainments and
  the reduction of outer-object factorizations; it must not repeat an affine
  or two-object classification.
- Both certificates are characteristic-independent.

