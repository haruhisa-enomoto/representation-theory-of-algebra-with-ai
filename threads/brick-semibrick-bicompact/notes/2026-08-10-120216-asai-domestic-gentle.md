# Asai's conjecture for domestic gentle algebras

Date: 2026-08-10T12:02:16+09:00
Agent: codex

## Result

Let `A=kQ/I` be a finite-dimensional gentle algebra. Assume that every
one-sided string over `(Q,I)` is eventually periodic. Then every bicompact
torsion class in `mod A` is functorially finite. Consequently, Asai's
bicompact-torsion conjecture holds for finite-dimensional domestic gentle
algebras.

The eventual-periodicity hypothesis and the conclusion are independent of
whether `k` is algebraically closed. Puninski--Prest work over an
algebraically closed field, but the characterization of domestic string
algebras used below is a statement about strings in the bound quiver and its
proof has no scalar parameter. Thus the argument applies over an arbitrary
field when domesticity is understood in the usual combinatorial string-algebra
sense.

The proof has two parts. The first applies to every finite-dimensional gentle
algebra and removes all band-parameter coordinates from a bicompact torsion
class. Domesticity then says that every remaining unbounded string has an
eventually periodic tail, whose periodic limit would have to occur in the
same maximal noncrossing collection. This rules out all unbounded strings and
leaves precisely the support-tau-tilting part of the gentle classification.

## Compactness in the torsion lattice

For a module `M`, the torsion class `T(M)` is a compact element of the complete
lattice `tors A`. Indeed, if

```text
T(M) <= join_i T_i,
```

then `M` lies in the join. A module in a join of torsion classes is obtained
by a finite filtration whose factors are quotients of finite direct sums of
modules from the `T_i`. Only finitely many indices occur in this construction,
so `T(M)` already lies below a finite subjoin.

Dually, `F(N)` is compact in the complete lattice of torsion-free classes.
The order-reversing bijection

```text
tors A  ->  torf A,       T |-> T^perp
```

therefore makes a torsion class `T` with `T^perp=F(N)` a cocompact lattice
element. Thus Asai's module-theoretic compactness and cocompactness imply the
ordinary lattice properties needed below.

## Band coordinates cannot occur

Chan--Demonet, *Classifying torsion classes of gentle algebras*,
arXiv:2009.10266v1, give a complete lattice isomorphism

```text
(S,lambda) |-> Tr_A(S,lambda)
```

from parametrized maximal noncrossing sets of infinite strings to `tors A`;
see source lines 2683--2707. Here `S^p` is the set of non-null periodic
strings in `S`,

```text
B = irr k[T,T^{-1}],       lambda(gamma) subset B  for gamma in S^p,
```

and joins and meets use union and intersection, respectively, in every fixed
periodic coordinate; see lines 2345--2377.

**Lemma.** If `T=Tr_A(S,lambda)` is compact, then every
`lambda(gamma)` is finite. If `T` is cocompact, then every complement
`B\lambda(gamma)` is finite.

**Proof.** Fix `gamma in S^p` and leave `S` and all other coordinates fixed.
The coordinate `lambda(gamma)` is the union of its finite subsets. The join
formula therefore writes `T` as a join of the corresponding torsion classes.
Lattice compactness reduces this to a finite subjoin, so `lambda(gamma)` is
finite.

For the dual assertion, there is nothing to prove if the complement is
finite. If it is infinite, write `lambda(gamma)` as the intersection of the
co-singletons `B\{b}` over `b in B\lambda(gamma)`, again keeping everything
else fixed. Cocompactness reduces this meet to finitely many terms, so the
complement is finite, a contradiction. QED.

The set `B` is infinite over every field. If `k` is infinite, the modules
defined by `T-a`, for `a in k^x`, already give infinitely many elements. If
`k` is finite, there are irreducible polynomials of arbitrarily large degree,
and all except `T` define simple `k[T,T^{-1}]`-modules. Hence a subset of `B`
cannot be both finite and cofinite. We obtain:

**Corollary.** For every finite-dimensional gentle algebra, the maximal
noncrossing set underlying a bicompact torsion class satisfies `S^p=empty`.

This corollary does not use domesticity.

## Domesticity eliminates the remaining unbounded strings

Puninski--Prest, *Ringel's conjecture for domestic string algebras*,
arXiv:1407.7470v2, recall that a string algebra is domestic exactly when every
one-sided string is almost periodic; consequently every two-sided string is
periodic or biperiodic (source lines 377--390), and they reiterate that every
string over a domestic string algebra is almost periodic at lines 582--583.

**Asymptotic-period lemma.** Let `S` be a maximal noncrossing set of infinite
strings over a domestic finite-dimensional gentle algebra. If `S` contains an
unbounded string, then `S^p` is nonempty.

**Proof.** Take an unbounded `gamma in S`. On at least one unbounded end,
finite dimensionality rules out a null tail consisting entirely of direct
arrows or entirely of inverse arrows. Domesticity therefore gives an
expression

```text
gamma = (finite or one-sided part) D D D ...
```

up to inversion, where `D` is a primitive band word. Let

```text
delta = ... D D D ...
```

be the associated two-sided periodic string.

We claim that `delta` is noncrossing with every member of `S`, including
itself. A crossing in the sense of Chan--Demonet has a maximal overlap with a
boundary letter on both sides of both rows (source lines 1497--1521), hence it
is witnessed on a finite segment. If `delta` crossed `eta in S`, periodicity
would let us translate the occurrence in the `delta` row far enough along the
eventually `D`-periodic tail of `gamma`; the same finite diagram would then be
a crossing between `gamma` and `eta`. If `eta=gamma`, translate the periodic
occurrence away from the original occurrence to obtain a self-crossing of
`gamma`. Similarly, any self-crossing of `delta` can be translated in both
rows into the periodic tail of `gamma`, again producing a self-crossing of
`gamma`. All possibilities contradict that `S` is noncrossing.

Thus `S union {delta}` is noncrossing. Maximality forces `delta in S`, and it
is a non-null periodic string, so `delta in S^p`. QED.

Combining the corollary with the asymptotic-period lemma shows that the
maximal noncrossing set of a bicompact torsion class over a domestic gentle
algebra contains no unbounded strings.

## Completion of the proof

For a finite-dimensional gentle algebra, the bounded infinite strings in the
Chan--Demonet model are exactly the long strings used in the non-kissing model
(Chan--Demonet, lines 1334--1358). Consequently `S` is now a maximal
non-kissing collection of long strings.

Brustle--Douville--Mousavand--Thomas--Yildirim, *On the combinatorics of gentle
algebras*, arXiv:1707.07665v2, Theorem 5.1 in the published numbering, identify
maximal non-kissing collections of long strings with basic support
tau-tilting modules (source lines 1109--1143). The AIR correspondence then
identifies these modules with functorially finite torsion classes (lines
671--689). Chan--Demonet explicitly describe this finite-dimensional
functorially finite classification as the bounded submodel refined by their
classification of all torsion classes (source lines 691--692 and 741--750).
Therefore `Tr_A(S,lambda)` is functorially finite. Since `S^p=empty`, there are
no remaining parameters, and the proof is complete.

## What remains beyond the domestic case

The argument isolates the obstruction to extending the theorem to all gentle
algebras. The band-parameter lemma still removes every periodic string, but a
non-domestic gentle algebra may have genuinely aperiodic one- or two-sided
infinite strings. A full gentle proof would follow from either of the
following statements for the Chan--Demonet torsion class of a maximal
noncrossing collection containing such a string:

- it is not compact; or
- it is not cocompact.

Equivalently, one should extract an infinite family of lower or upper brick
labels from an aperiodic leaf. This is a representation-theoretic next step:
the finite factors of the leaf are string bricks, and the task is to orient
their factor/extension behavior so that they label infinitely many adjacent
torsion classes.

## Canonical implications

- Asai's bicompact-torsion conjecture holds for finite-dimensional domestic
  gentle algebras.
- For every finite-dimensional gentle algebra, a bicompact torsion class has
  no periodic string in its Chan--Demonet maximal noncrossing datum.
- For arbitrary gentle algebras, the remaining obstruction is entirely the
  aperiodic infinite-string stratum, not the band-parameter stratum.
