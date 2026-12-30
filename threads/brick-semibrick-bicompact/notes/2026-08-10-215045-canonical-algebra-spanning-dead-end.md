# A full-rank spanning semibrick can generate a compact torsion dead end

Date: 2026-08-10T21:50:45+09:00
Agent: codex

## Purpose

This note tests whether a finite nonclassical spanning class can be converted
into a counterexample to Asai's bicompact-torsion conjecture.  The answer is
negative for a natural and quite general tilting construction: the resulting
compact torsion class has no upper neighbor at all.  A concrete canonical
algebra of weight type `(2,6,6)` realizes the obstruction with a full-rank
semibrick.

Throughout this note, a *spanning class* means a finite set `S` such that
`RHom(S,X)=0` implies `X=0`; this is also called a weak generator.  It need
not classically generate the derived category.

## The tilting-heart dead-end lemma

Let `H` be a Hom-finite hereditary abelian category, let `P` be a tilting
object, and put

```text
Lambda = End_H(P),
T_P = {Y in H | Ext^1(P,Y)=0} = Gen(P),
F_P = {Z in H | Hom(P,Z)=0}.
```

Let `S` be a finite semibrick contained in `T_P`.  Under the derived
equivalence

```text
Phi = RHom_H(P,-): D^b(H) -> D^b(mod Lambda),
```

each `S in S` goes to the module `Hom(P,S)`.  Write `D=Phi(S)` and
`T=T(D)`.

**Lemma.**  Suppose `S` is a spanning class of `D^b(H)` but does not
classically generate it.  Then `T` is a proper compact torsion class and has
no upper neighbor.  In particular, `T` is not cocompact.

**Proof.**  The derived equivalence shows that `D` is a finite semibrick of
modules.  Ringel's finite-semibrick theorem makes `T(D)` compact, and his
neighbor theorem identifies the elements of `D` with all lower-neighbor
labels of `T`.

If `T=mod Lambda`, uniqueness in the finite-semibrick correspondence would
identify `D` with the standard simple modules.  Those modules classically
generate `D^b(mod Lambda)`, contrary to the assumption on `S`.  Thus `T` is
proper.

Suppose that `T` had an upper neighbor with brick label `U`.  For every
`D in D`, the lower- and upper-label properties give

```text
Hom_Lambda(D,U)=0=Ext^1_Lambda(D,U).
```

The inverse image of the indecomposable module `U` under the derived
equivalence is indecomposable.  The standard module heart transports to the
HRS heart `F_P[1]*T_P`: explicitly, resolve `U` by a monomorphism between
modules corresponding to objects of `T_P`; after applying the inverse
equivalence, its cone has `H^0` in `T_P` and `H^{-1}` in `F_P`.  Since `H`
is hereditary, every derived object splits as the direct sum of its shifted
cohomology objects.  Thus indecomposability makes the inverse image either a
sheaf `Y in T_P` or a shifted sheaf `Z[1]` with `Z in F_P`.

In the first case, the displayed vanishing becomes
`Hom_H(S,Y)=0=Ext^1_H(S,Y)` for every `S in S`.  This contradicts that `S`
is spanning.  In the second case, `Hom_Lambda(D,U)=0` becomes
`Ext^1_H(S,Z)=0` for every `S`.  Spanning and heredity then give a nonzero
map `S -> Z` for some `S`.  Since `S in Gen(P)`, an epimorphism
`P^r -> S` produces a nonzero map `P^r -> Z`, contradicting
`Z in F_P`.  Hence no such `U` exists.

A proper cocompact torsion class has a nonempty finite upper-label
semibrick generating its nonzero perpendicular torsion-free class.  Therefore
`T` is not cocompact.  QED.

For the tilting equivalence and the equality
`T_P=Gen(P)`, see Chen--Krause, *Introduction to coherent sheaves on
weighted projective lines*, arXiv:0911.4473v3, source lines 1618--1628,
1671--1674, and 1755--1761.  For the finite-semibrick and neighbor theorems,
see Ringel, *Brick chain filtrations*, arXiv:2411.18427v4, source lines
295--328 and 410--418.

## A full-rank canonical-algebra example

Work over `C`.  Let `X` be the weighted projective line of type `(2,6,6)`.
Its twisted companion is a smooth curve `C` of genus two, and

```text
coh(X) = coh_G(C),
G = (mu_2 x mu_6 x mu_6)/mu_6,
|G|=12.
```

This follows from Lenzing, *Weighted projective lines and Riemann surfaces*,
arXiv:1612.02960v1: the equivariant realization is at source lines 167--170
and 230--232, the twisted-companion group is at lines 338--349, and the
`(2,6,6)` genus-two example is at lines 351--356.

Choose a degree-one line bundle `L` on `C` such that

```text
H^0(C,L)=0
```

and the `G`-stabilizer of `L` is trivial.  Such an `L` exists: the effective
degree-one locus is a proper curve in the surface `Pic^1(C)`, and the fixed
locus of each nonidentity element of the faithful finite `G`-action is
proper.  Thus their finite union is proper.

Let `Ghat` be the character group and let `Ind` be equivariant induction.
In `coh_G(C)` consider

```text
S = {O_C tensor chi | chi in Ghat} disjoint-union {Ind(L)}.
```

This is a 13-element semibrick.  The twelve equivariant trivial bundles are
pairwise Hom-orthogonal character summands.  They are Hom-orthogonal in both
directions to `Ind(L)` because all orbit bundles `g^*L` have no sections and
positive degree.  Finally,

```text
End_G(Ind(L))
  = direct-sum_{g in G} Hom_C(L,g^*L)
  = C,
```

because the stabilizer of `L` is trivial and distinct line bundles of the
same degree admit no nonzero morphism.

The set `S` is a spanning class.  Indeed, if `RHom_G(S,X)=0`, then induction,
coinduction, and the decomposition of the regular representation give

```text
RHom_C(O_C direct-sum L, Forget(X))=0.
```

The object `O_C direct-sum L` is a spanning class on a genus-two curve.  It
is not a classical generator: `O_C` and `L` are Hom-orthogonal bricks, and
their finite extension closure consists of vector bundles and therefore
misses every skyscraper sheaf.  These facts are proved in Pirozhkov,
*Generators vs. classical generators in derived categories of curves*,
arXiv:2510.25558v1, source lines 210--238, 277--282, 317--393, and
503--550.  Applying the forgetful functor shows that the equivariant set
`S` is also nonclassical: its underlying objects are the pairwise
Hom-orthogonal vector bundles `O_C` and `g^*L`, whose thick closure still
misses skyscraper sheaves.  Serre duality upgrades right spanning to
two-sided spanning.

Let `P_0` be the canonical tilting bundle on `X`.  After tensoring it by a
sufficiently negative power of an ample line bundle, Serre vanishing gives a
tilting bundle `P` with `Ext^1(P,S)=0` for every `S in S`; its endomorphism
algebra is still the canonical algebra `Lambda` of type `(2,6,6)`.  Thus

```text
D = {Hom(P,S) | S in S}
```

is a semibrick of 13 actual `Lambda`-modules to which the dead-end lemma
applies.  Chen--Krause give the canonical tilting equivalence at source lines
4434--4449 and 4606--4625.  Their rank formula at lines 4455--4460 gives

```text
rank K_0(Lambda) = 2+(2-1)+(6-1)+(6-1)=13=|D|.
```

Consequently `D` has every naive numerical and detection feature one might
have expected from a candidate canonical boundary: it is finite, full-rank,
and two-sided spanning.  Nevertheless, it does not classically generate,
and `T(D)` is a proper compact torsion class with no upper cover.  It is not
bicompact and hence is not a counterexample to Asai's conjecture.

## Canonical implications

- A finite full-rank two-sided spanning semibrick of modules need not be a
  two-term simple-minded collection, even for a canonical algebra of finite
  global dimension.
- Importing a weak nonclassical generator through one side of a hereditary
  tilting heart systematically produces a one-sided torsion dead end, not a
  bicompact counterexample.
- Any counterexample construction must manufacture the finite nonempty lower
  and upper boundaries simultaneously; complementary torsion generation is
  genuinely load-bearing and cannot be replaced by rank or spanning alone.
