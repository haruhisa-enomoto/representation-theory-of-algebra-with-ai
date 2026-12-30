# Tau-tilting reduction preserves bicompact counterexamples

Date: 2026-08-10T21:08:57+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra and let `U` be a basic tau-rigid
`A`-module.  Put

```text
a = Fac U,
b = ^perp(tau U),
C = C_U
```

for Jasso's tau-tilting reduction algebra.  Jasso's reduction is a complete
lattice isomorphism

```text
Phi : [a,b] -> tors(C)                                      (1)
```

and it restricts to a bijection on functorially finite torsion classes.  Under
(1), the globally bicompact non-functorially-finite torsion classes in the
interval correspond exactly to the bicompact non-functorially-finite torsion
classes of `C`.

Consequently, if `(A,T)` is a counterexample to Asai's conjecture with `A`
having the minimum possible number of simple modules, then there is no nonzero
tau-rigid module `U` satisfying

```text
Fac U subset T subset ^perp(tau U).                         (2)
```

In particular, `T` contains no nonzero projective module.  Dually, its
torsion-free complement contains no nonzero injective module.

## A two-ended interval lemma

Let `L` be a bi-algebraic complete lattice, let `a<=b`, assume that `a` is
compact and `b` is cocompact, and put `I=[a,b]`.  For `x in I`, the following
are equivalent:

```text
x is compact and cocompact in L;
x is compact and cocompact in I.                            (3)
```

The forward implication holds because joins and meets of subsets of an
interval are computed in the ambient lattice.

For the reverse compact implication, algebraicity gives `x=join c`, where
`c` runs through the compact elements below `x`.  Inside `I`, the elements
`a join c` have join `x`.  Relative compactness reduces this to finitely many
`c`, expressing `x` as a finite join of compact elements, including `a`.

Dually, write `x=meet d` over the cocompact elements `d>=x`.  The elements
`b meet d` lie in `I` and have meet `x`.  Relative cocompactness reduces to a
finite meet, and this is cocompact because `b` and the selected `d` are
cocompact.  This proves (3).

## Application to Jasso reduction

Jasso proves

```text
[Fac U, ^perp(tau U)]  isomorphic to  tors(C_U)
```

for every basic tau-rigid `U`, with the correspondence restricting to the
functorially finite torsion classes.  See Gustavo Jasso, *Reduction of
tau-tilting modules and torsion pairs*, arXiv:1302.2709v4,
`source/sections/main-results.tex`, lines 365--421.  The two endpoints are
functorially finite: `Fac U` is the torsion class associated to the tau-rigid
module's support-tau-tilting completion, and `^perp(tau U)` is the Bongartz
torsion class; see the same source, lines 1--66, and
`source/sections/preliminaries.tex`, lines 240--258.  Hence `a` is compact and
`b` is cocompact.

If `T in [a,b]` is globally bicompact in `tors(A)`, then it is bicompact
relative to the interval, and (1) makes `Phi(T)` bicompact in `tors(C)`.
Conversely, if `V` is bicompact in `tors(C)`, then `Phi^{-1}(V)` is relatively
bicompact and the two-ended interval lemma makes it globally bicompact in
`tors(A)`.  Jasso's functorial-finiteness compatibility proves the claimed
correspondence of counterexamples.

The reduction algebra has

```text
number of simples of C_U
  = number of simples of A - number of indecomposable summands of U.
```

Therefore a nonzero `U` satisfying (2) would turn a minimal-rank
counterexample into one of smaller rank, which is impossible.  If a nonzero
projective `P` belonged to `T`, take its basic version as `U`; then
`tau U=0`, so (2) holds automatically.  This proves the projective exclusion.

Apply vector-space duality to the bicompact torsion class `D(T^perp)` in
`mod(A^op)`.  Functorial finiteness and bicompactness are preserved, and an
injective in `T^perp` dualizes to a projective.  This gives the dual exclusion.

## Interpretation

The residual counterexample is not merely non-functorially-finite.  It cannot
contain even one tau-rigid direction whose Bongartz interval contains the
whole torsion class.  Equivalently, every nonzero tau-rigid `U in T` must admit
some `X in T` with a nonzero map `X -> tau U`.  Dually, every candidate
tau-minus-rigid direction on the torsion-free side is obstructed.

This dovetails with the canonical-boundary picture: in a minimal
counterexample the finite lower and upper labels cannot conceal an ordinary
projective or injective summand that could be removed by reduction.

## Canonical implications

- Tau-tilting reduction preserves and reflects counterexamples inside its
  Bongartz interval.
- A minimum-rank counterexample has no compatible nonzero tau-rigid reduction;
  in particular its torsion half contains no projective and its torsion-free
  half contains no injective.
- A universal proof can proceed by showing that every bicompact nontrivial
  pair has a compatible tau-rigid direction; the only remaining case is the
  explicitly tau-coreless regime above.
