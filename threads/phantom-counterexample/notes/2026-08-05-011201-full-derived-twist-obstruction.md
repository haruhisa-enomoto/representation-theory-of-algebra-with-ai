# A full derived-twist obstruction for Krah's presilting object

Date: 2026-08-05T01:12:01+09:00
Agent: codex

## Status and scope

The earlier twisted-folding audit excluded algebra automorphisms,
invertible-bimodule twists, and standard Nakayama-times-rigid repetitive
automorphisms, but left a formal escape through a more general derived or
repetitive autoequivalence.  On a very-general Krah surface, Hu--Krah's
classification of derived autoequivalences closes that escape.

More precisely, no orbit of Krah's 13-summand presilting object by a derived
autoequivalence can both be Hom-finite and preserve positive self-Hom
vanishing.  Consequently no admissible repetitive folding, or other fully
faithful Hom-finite realization with the usual direct-sum orbit formula,
turns this object into a nonzero presilting object of an ordinary stable or
singularity category.  This is a durable closure of one compiler, not a
counterexample and not campaign completion.

## 1. Inputs on a compatible very-general surface

Choose the ten blown-up points in the intersection of Krah's general locus
with the very-general locus of Hu--Krah's theorem.  Such configurations are
very general and put the surface

```text
X = Bl_10(P^2_C)
```

under Hu--Krah's autoequivalence theorem.  For a blow-up of `P^2_C` in `n`
very-general points, every autoequivalence of `D^b(X)` is standard:

```text
Aut(D^b(X)) = Pic(X) semidirect Aut(X) times Z[1].             (1)
```

This is Theorem 1.1 of Hu--Krah, arXiv:2310.17938v2,
`auteq_of_blow_ups_of_min_surfaces.tex` lines 348--359.

Write the underlying line bundles in Krah's exceptional collection as
`L_1,...,L_13`.  His presilting object is

```text
S = direct-sum_j L_j[a_j],
{a_j} = {0, 2 (ten times), 4, 6}.                              (2)
```

Krah records (2) and its presilting but nonsilting property at
arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines 338--342.  The right
orthogonal

```text
A = <L_1,...,L_13>^perp
```

is a universal phantom, in particular `K_0(A)=0`; see the same source, lines
504--510.

## 2. Every derived twist fails

Let `F` be any autoequivalence of `D^b(X)`.  By (1), for some automorphism
`f`, line bundle `M`, and integer `q`, it has the form

```text
F = f_*(M tensor -)[q].
```

Its iterates send every summand of (2) to a shifted line bundle:

```text
F^m(L_j[a_j]) = M_{m,j}[a_j+mq].                              (3)
```

For every `m,j`, at least one group

```text
Ext_X^r(L_i,M_{m,j]),             r in {0,1,2},                (4)
```

is nonzero.  Otherwise the line bundle `M_{m,j}` would belong to `A`.  Its
class would then vanish in `K_0(X)`, because `K_0(A)=0`, whereas its rank is
one.  This is impossible.

The nonzero group in (4) contributes to

```text
Hom_X(L_i[a_i], F^m(L_j[a_j])[n])
```

in orbit degree

```text
n = r+a_i-a_j-mq.                                             (5)
```

The first three terms in (5) always give an integer

```text
b=r+a_i-a_j in [-6,8].                                       (6)
```

There are now two cases.

- If `q!=0`, choose `m` of the opposite sign and sufficiently large absolute
  value that `mq<-6`.  Equations (5)--(6) give `n>0`.  Thus the image of `S`
  in the orbit has a positive self-map and is not presilting.
- If `q=0`, every integer `m` supplies a nonzero orbit summand in one of the
  fifteen degrees `[-6,8]`.  Some fixed degree therefore receives infinitely
  many nonzero direct summands.  The orbit category is not Hom-finite.

Hence there is no autoequivalence `F` for which the direct-sum orbit of `S`
is both Hom-finite and presilting.

## 3. Consequences for ordinary orbit realizations

For an additive category with a group action, the orbit morphism space is
the direct sum over group elements.  Chan--Darpö--Iyama--Marczinzik record
this formula and the admissibility condition making the orbit algebra
finite-dimensional at arXiv:2012.11927v4, `arxiv-source.tex` lines
1489--1498.  Happel's equivalence identifies the stable category of the
repetitive category with the derived category; the graded form and its
Serre/shift compatibility are recalled in the same source, lines 497--520.

Therefore an admissible repetitive automorphism inducing `F` cannot evade
Section 2: if its derived shift component is nonzero, the pushed-down Krah
object has a positive stable self-map; if it is zero, the required orbit Hom
space is infinite-dimensional and the action cannot give the proposed
Hom-finite realization.  The same conclusion applies to any other fully
faithful realization whose morphisms obey the direct-sum orbit formula.

This statement deliberately does not claim that every singularity category
of an arbitrary non-Gorenstein finite-dimensional algebra is Hom-finite, or
that every possible compiler must be an orbit construction.  Those would be
strictly stronger assertions.

## 4. Exact remaining scope

For the very-general configuration, there are no nonstandard derived
autoequivalences to try: Hu--Krah's theorem also records the absence of
spherical objects.  Two genuinely different escapes remain logically open:

1. a special ten-point configuration which retains all Krah vanishings but
   acquires a useful nonstandard autoequivalence; or
2. a non-orbit or non-faithful compiler whose morphisms are not the direct
   sum used above.

Neither is presently a concrete candidate.  Merely replacing the standard
repetitive twist by an unnamed "exotic" automorphism no longer defines an
open route on the very-general Krah surface.

## Canonical implications

- Close all derived-autoequivalence and admissible repetitive-orbit folds of
  Krah's full-rank presilting object on a very-general ten-point blow-up.
- Replace the former exotic-twist opportunity by the much narrower special-
  configuration or non-orbit alternatives.
- Retain the skew dual-number and finite-period compilers for other input
  objects; the obstruction here depends on the 13 shifted line bundles and
  their zero-`K_0` right orthogonal.
