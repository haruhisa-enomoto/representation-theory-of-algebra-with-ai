# Asai's conjecture for geometrically irreducible algebras

Date: 2026-08-10T21:04:16+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra over an algebraically closed field.
If `A` is geometrically irreducible, then every bicompact torsion class in
`mod A` is functorially finite.  Thus Asai's bicompact-torsion conjecture holds
for every geometrically irreducible algebra.

Here geometrically irreducible has its standard meaning: for every `d`, every
connected component of the affine scheme of `d`-dimensional `A`-modules is
irreducible.  After replacing `A` by a Morita-equivalent basic bound-quiver
algebra, this is equivalent to irreducibility of `rep(A,d)` for every quiver
dimension vector `d`.  See Bobiński--Schröer, *Algebras with irreducible module
varieties I*, arXiv:1709.05841v1, source lines 286--354.

## Proof

Let `(T,F)` be a bicompact torsion pair.  Suppose that it is not numerically
disjoint.  Then there are nonzero modules

```text
X in T,  Y in F,  with dim(X)=dim(Y)=d.
```

Geometric irreducibility says that `rep(A,d)` is itself one irreducible
component.  It meets `T` at `X` and `F` at `Y`.  This contradicts Asai's
component-separation proposition: for a bicompact torsion pair and a nonzero
irreducible component `Z` of a fixed-dimension representation variety, at
least one of `Z intersect T` and `Z intersect F` is empty.  The proposition and
its proof are at arXiv:2604.04505v1, source lines 1080--1121.

Thus `T` is numerically disjoint.  Asai's Theorem `Thm_bicom_num_dis` says that
a torsion class is functorially finite if and only if it is bicompact and
numerically disjoint; see the same source, lines 927--958 and 1044--1060.
Therefore `T` is functorially finite.

## Nonhereditary scope

This genuinely extends the hereditary theorem.  Bobiński--Schröer show that
the geometrically irreducible local algebras are precisely

```text
k[x]/(x^m),  m >= 1,
```

so the result includes all truncated polynomial algebras, including
`m>=3`, which are neither hereditary nor radical-square-zero.  Their source
lines 409--438 give the local classification.  The known geometrically
irreducible two-vertex families provide further nonlocal examples.

The geometric and sign-decomposition extensions are independent: arbitrary
radical-square-zero algebras need not have irreducible representation
varieties, while truncated polynomial algebras of Loewy length at least three
do not have radical square zero.

## Canonical implications

- Asai's conjecture holds for every geometrically irreducible algebra over an
  algebraically closed field.
- Any counterexample must have a reducible representation variety in some
  dimension vector, and its two halves must occupy different irreducible
  components in a common dimension vector.
- The natural next geometric target is a class for which the component graph
  is connected strongly enough that bicompact open loci cannot be separated,
  even though the whole representation variety is reducible.
