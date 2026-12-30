# Asai's conjecture for piecewise-hereditary algebras of quiver type

Date: 2026-08-10T22:26:44+09:00
Agent: codex

## Result

Let `k` be algebraically closed and let `A` be a finite-dimensional
`k`-algebra such that

```text
D^b(mod A) ~= D^b(mod H)
```

for a finite-dimensional hereditary `k`-algebra `H`. Then every bicompact
torsion class in `mod A` is functorially finite. Thus Asai's conjecture holds
for every piecewise-hereditary algebra of quiver type, including tilted and
iterated tilted algebras.

The proof gives the following intrinsic strengthening.

**Theorem.** Let `B` be a bounded heart in `D^b(mod H)`. Assume that

1. `B` has only finitely many isomorphism classes of simple objects;
2. every nonzero object of `B` has a simple subobject; and
3. every nonzero object of `B` has a simple quotient.

Then `B` is a length category.

The point is that this is not a finite-simple argument alone. The wild
weighted-projective-line example in claim 18 has a non-length bounded heart
with finitely many simples. Both one-sided existence conditions are used
below when passing to the hereditary factors.

## A recollement descent lemma

Consider a recollement of triangulated categories equipped with a glued
bounded t-structure. Write `B_1`, `B_2`, and `B` for the two component hearts
and the glued heart. If `B` satisfies conditions 1--3 of the theorem, then so
do `B_1` and `B_2`.

Indeed, the heart recollement identifies `B_1` with the Serre subcategory
`im(^p i_*)` of `B` and identifies `B_2` with the quotient by that Serre
subcategory. The simple objects of `B` are exactly

```text
^p i_* S_1                 and                 j_!* S_2
```

for simple objects `S_1` of `B_1` and `S_2` of `B_2`. Hence finiteness of
simple objects descends to both factors.

For a nonzero `X in B_1`, the object `^p i_* X` has a simple subobject and a
simple quotient in `B`. Since `im(^p i_*)` is Serre, both lie in that image
and give the required simple subobject and quotient of `X`.

Now take nonzero `Y in B_2`. The fully faithful object `^p j_*Y` has a simple
subobject `S`. It cannot be of the form `^p i_*S_1`, since

```text
Hom_B(^p i_*S_1, ^p j_*Y)=0.
```

Thus `S=j_!*S_2`; applying the exact quotient functor `^p j^*` gives a simple
subobject `S_2 -> Y`. Dually, a simple quotient of `^p j_!Y` cannot lie in
`im(^p i_*)`, because

```text
Hom_B(^p j_!Y, ^p i_*S_1)=0.
```

Applying `^p j^*` gives a simple quotient of `Y`. This proves the lemma.

The heart-recollement statements and the classification of its simple
objects are recorded by Chao Sun, *Bounded t-structures on the bounded
derived category of coherent sheaves over a weighted projective line*,
arXiv:1708.05274v3, source lines 671--689. The fact that a glued heart is a
length category exactly when both component hearts are length is proved
there at source lines 691--703.

## Refined t-sequences split a hereditary heart into HRS factors

Put `C=mod H`, `D=D^b(C)`, and let `U` be the aisle of `B`. For every integer
`n`, set

```text
N(n) = H^{-n}(U),
W(n) = the wide closure of N(n),
C(n) = W(n) intersect ^perp W(n-1),
t(n) = N(n) intersect ^perp W(n-1).
```

Stanley--van Roosmalen's refined-t-sequence classification says that `W(n)`
is a nondecreasing sequence of coreflective wide subcategories and `t(n)` is
a tilting torsion class in `C(n)`. Each `C(n)` is equivalent to `mod H_n` for
a finite-dimensional hereditary algebra `H_n`. See *t-structures for
hereditary categories*, arXiv:1202.4803v1, source
`NarrowAdjoint.tex`, lines 109--128 and 250--256, and the restatement in
Stanley--van Roosmalen, *Derived equivalences for hereditary Artin algebras*,
arXiv:1402.3685v2, source `Weight.tex`, lines 387--417.

Because `U` is bounded, `W(n)=0` for `n << 0` and `W(n)=C` for `n >> 0`.
Discarding repetitions gives a finite admissible filtration of `D` by the
categories `D^b(W(n))`, whose successive factors are `D^b(C(n))`.

This filtration is compatible with the t-structure. More explicitly,
`thick N(n)=D^b(W(n))`, and Stanley--van Roosmalen prove

```text
U = (U intersect ^perp D^b(W(n))) * (U intersect D^b(W(n))).
```

Thus `U` is the glued aisle for this recollement. See
arXiv:1202.4803v1, source `Preliminaries.tex`, lines 147--155, and
`Criterium.tex`, lines 146--158. Compatibility with the resulting finite
admissible filtration may then be read successively using
arXiv:1708.05274v3, source lines 628--648.

The aisle induced on the factor `D^b(C(n))` is, up to shift, the HRS aisle of
the torsion pair with torsion class `t(n)`. Its standard cohomology sequence
is

```text
0              in levels m<n,
t(n)           in level  m=n,
C(n)           in levels m>n.
```

For `m<n`, this follows from `N(m) subset W(m) subset W(n-1)`. At `m=n` it
is the definition of `t(n)`. For `m>n`, the refined sequence property
`W(m-1) subset N(m)` gives `C(n) subset N(m)`. This also matches the explicit
single-factor aisle in arXiv:1202.4803v1, source `NarrowAdjoint.tex`, lines
137--145.

## Proof of the theorem

Apply the recollement descent lemma successively along the finite admissible
filtration. Every factor heart therefore has finitely many simple objects,
and every nonzero factor object has a simple subobject and a simple quotient.
Each factor is a shifted HRS heart of the torsion pair determined by `t(n)`
inside `mod H_n`. By claim 2, these three properties say exactly that `t(n)`
is bicompact.

Asai proves that every bicompact torsion class over an algebraically closed
hereditary algebra is functorially finite in *Bicompact torsion classes and
conjectures on brick infinite algebras*, arXiv:2604.04505v1, source lines
1123--1145. Hence every factor heart is a length category. The recollement
length criterion cited above, iterated over the finite filtration, now shows
that `B` itself is a length category.

Finally, let `T` be a bicompact torsion class in `mod A`. Its HRS heart has
precisely the three properties in the theorem by claim 2. Transporting that
heart through the derived equivalence to `D^b(mod H)` preserves all three
intrinsic abelian properties, so the transported heart, and hence the
original HRS heart, is length. Claim 2 then identifies `T` as functorially
finite.

## Scope and significance

This is a derived-closure theorem for Asai's hereditary result: the property
is no longer restricted to torsion classes in the hereditary standard heart,
but holds in every bounded heart with the intrinsic two-sided boundary
property. It is independent of the domestic/tubular weighted-projective-line
theorem in claim 19. Neither result contains the other: wild acyclic quivers
occur here, while tubular canonical algebras occur in claim 19.

The argument also identifies the remaining piecewise-hereditary boundary.
For hereditary categories of quiver type, the refined t-sequence has only
finite-dimensional hereditary module factors, so Asai's theorem closes every
factor. In wild weighted-projective-line type, nonclassical finite-simple
hearts survive and no analogous finite hereditary factorization is available.

## Canonical implications

- Asai's conjecture holds for every piecewise-hereditary algebra of quiver
  type over an algebraically closed field.
- In `D^b(mod H)` for hereditary `H`, every bounded heart with a finite
  two-sided simple boundary is a length heart.
- A counterexample cannot occur in the module category of any algebra derived
  equivalent to a finite-dimensional hereditary algebra.
