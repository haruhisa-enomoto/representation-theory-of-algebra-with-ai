# The canonical semibrick pair of a bicompact torsion class

Date: 2026-08-10T11:45:56+09:00
Agent: codex

## Purpose

This note reformulates Asai's bicompact-torsion conjecture entirely in terms
of the canonical brick labels adjacent to a torsion class.  It also records
two properties that distinguish the resulting semibrick pair from an
arbitrary maximal semibrick pair and strengthens the existing cover-transfer
lemma.  The reformulation does not resolve the conjecture.

Let `A` be a finite-dimensional algebra, let `T` be a torsion class in
`mod A`, and put `F=T^perp`.  Following Barnard--Hanson, write

```text
D(T) = {brick labels of the lower covers of T},
U(T) = {brick labels of the upper covers of T}.
```

Equivalently, `D(T)` consists of the minimal coextending modules for `F`,
whereas `U(T)` consists of the minimal extending modules for `T`.
Barnard--Hanson, *Pairwise compatibility for 2-simple minded collections*,
arXiv:2010.08645v3, gives the definitions and label interpretation at source
lines 465--512 and proves that each of these sets is a semibrick at lines
519--529.

## Compactness identifies the canonical generators

Ringel's finite-semibrick theorem and neighbor theorem imply

```text
T compact     <=> D(T) is finite and T = T(D(T)),
T cocompact   <=> U(T) is finite and F = F(U(T)).
```

For the first equivalence, see *Brick chain filtrations*,
arXiv:2411.18427v4, source lines 295--328, 372--418, and 794--800; the
second is its dual.  In particular, if `T` is bicompact, then both canonical
label sets are finite and they generate the two halves of the original
torsion pair.

## The canonical pair is a maximal semibrick pair

**Proposition.**  If `T` is bicompact, then

```text
X(T) = D(T) disjoint-union U(T)[1]
```

is a maximal semibrick pair.

**Proof.**  We first verify the cross orthogonality.  For `D in D(T)` and
`U in U(T)`, one has `D in T` and `U in F`, hence `Hom(D,U)=0`.  Consider an
extension

```text
0 -> U -> E -> D -> 0.
```

If it is nonsplit, the minimal-extending property of `U` puts `E` in `T`,
while the minimal-coextending property of `D` puts `E` in `F`.  This is
impossible.  Thus `Ext^1(D,U)=0`, proving that `X(T)` is a semibrick pair.

Suppose a nonzero brick `X` could be added to either half of `X(T)`.  In
either color, the semibrick-pair orthogonality includes

```text
Hom(D(T),X)=0=Hom(X,U(T)).
```

Since `T=T(D(T))`, the first equality implies `X in T^perp=F`.  Since
`F=F(U(T))`, the second implies `X in ^perp F=T`.  Hence `X` lies in
`T intersect F=0`, a contradiction.  QED.

The proof is the canonical-generation version of Barnard--Hanson,
Proposition 2.4 (source lines 538--548).  Arbitrary maximal semibrick pairs
need not be 2-simple-minded collections, so maximality alone is not enough.
The extra load-bearing condition here is

```text
(T(D(T)), F(U(T))) = (T,F).
```

## Exact simple-minded reformulation of Asai's conjecture

Hanson--Igusa, *Pairwise compatibility for 2-simple minded collections*,
arXiv:1904.03166v5, source lines 219--237, records that a semibrick pair is a
2-term simple-minded collection exactly when it thickly generates
`D^b(mod A)`.  Asai's bijection in *Semibricks*, arXiv:1610.05860v5, source
lines 2510--2605 and 2701--2762, identifies 2-term simple-minded collections
with functorially finite torsion pairs.

Consequently, for a bicompact `T`, the following are equivalent:

1. `T` is functorially finite;
2. `X(T)=D(T) disjoint-union U(T)[1]` is a 2-term simple-minded collection;
3. `thick(X(T))=D^b(mod A)`.

Indeed, functorial finiteness gives the 2-term simple-minded collection whose
positive and negative semibricks generate `T` and `F`; uniqueness of the
semibrick generators identifies them with `D(T)` and `U(T)`.  Conversely, a
2-term simple-minded collection `D(T) disjoint-union U(T)[1]` corresponds to
the torsion pair `(T(D(T)),F(U(T)))=(T,F)`, which is therefore functorially
finite.

Thus Asai's conjecture is exactly the assertion:

> Every finite canonical semibrick pair whose two halves generate the two
> complementary classes of a torsion pair thickly generates `D^b(mod A)`.

This condition is strictly more specialized than being a finite maximal
semibrick pair.  In particular, the known maximal non-completable pairs in
the semibrick-pair literature do not furnish counterexamples unless their
two halves also satisfy the displayed complementary-generation equality.

## Pairwise morphisms across the boundary

The canonical origin supplies one further elementary constraint.

**Lemma.**  If `D in D(T)` and `U in U(T)`, every nonzero morphism
`f:U -> D` is either a monomorphism or an epimorphism.

**Proof.**  If `f` is neither, then `im f` is both a proper factor of `U`
and a proper submodule of `D`.  The minimal-extending property puts the
former in `T`, and the minimal-coextending property puts the latter in `F`.
Thus `im f=0`, a contradiction.  QED.

This resembles the pairwise mutation-compatibility criterion, but it does
not by itself produce mutation.  Mutation requires a minimal
`Filt(D)`-approximation of `U`, whose target can involve several copies and
self-extensions of `D`; the lemma only controls maps between individual
canonical labels.  This approximation gap is a genuine remaining issue.

## Stronger propagation across a cover

Let `T' < T` be a lower cover with brick label `B`.  If `T` is cocompact,
write `F=T^perp=F(U)` for a finite module or finite semibrick `U`.  The dual
brick-label theorem gives

```text
T'^perp = Filt(F union {B}) = F(U union {B}).
```

Hence **every lower cover of a cocompact torsion class is cocompact**.  By
combining this observation with the Sentieri exchange argument in the
previous note, one obtains:

> If `T` is bicompact and `T'` is a widely generated lower cover of `T`,
> then `T'` is bicompact.

Dually, every upper cover of a compact torsion class is compact, and a
widely cogenerated upper cover of a bicompact torsion class is bicompact.

This is only a local propagation theorem.  It does not yet yield induction
to the zero torsion class: wide generation can fail at the next cover, and
even an indefinitely propagating choice could in principle follow an
infinite descending cover chain.  A successful mutation proof therefore
needs either a cover selected by a decreasing representation-theoretic
invariant or a direct argument that the canonical pair thickly generates.

## Canonical implications

- Asai's conjecture is equivalent to thick generation by the finite
  canonical semibrick pair `D(T) disjoint-union U(T)[1]`.
- This pair is automatically maximal and every nonzero cross-boundary map
  `U -> D` is monic or epic.
- Lower covers preserve cocompactness automatically; a widely generated
  lower cover of a bicompact torsion class is again bicompact, and dually.
- The remaining mutation obstruction lies in finite-semibrick
  approximations, not in maps between individual boundary bricks.
