# Interface factorization categories and crowns

Date: 2026-08-25T10:25:37+09:00
Agent: codex

## Purpose

The source-block exact sequence leaves `H₁(L(F,B))` as an obstruction. This
note interprets the interface as a factorization category and proves a simple
vanishing criterion. It shows that interface homology can persist only
through one of two structural defects: a crown in a thin factorization poset,
or competing factorizations which make the category non-thin.

## The category of cross factorizations

Retain the source-block decomposition `P=F∪B` of Proposition 20. Define
`E(F,B)` as follows.

- An object is a nonzero cross morphism `μ:f→b`, with `f∈F` and `b∈B`.
- A morphism from `μ:f→b` to `ν:f'→b'` is a pair of internal morphisms
  `a:f'→f` in `F` and `c:b→b'` in `B` such that

  `ν=c μ a≠0`,

  with the evident adjustment if composition is written from left to right.
- Composition is componentwise composition of the two factors.

Zero-producing pairs are simply omitted. Radical depth shows that a
nonidentity factor strictly increases the depth of the cross morphism, so
there are no nontrivial endomorphism cycles in `E`.

The interface complex is the two-sided nonzero bar construction for the
cross-morphism pointed profunctor. The classifying space of `E` is the
corresponding category-of-elements model.

### Proposition 21(a)

There is a natural homotopy equivalence

`|L(F,B)| ≃ |N E(F,B)|`.

Here `|L|` means the realization of the semisimplicial interface whose
normalized chains are those of Proposition 20. In particular,
`H_*(L)≅H_*(E)`.

**Status:** `proved/agent`.

### Proof

An interface simplex consists of a string in `F`, one nonzero cross morphism,
and a string in `B`, with nonzero total product. Record all partial cross
products obtained by successively absorbing factors from the two strings.
Any shuffle of the left and right absorptions gives a simplex of `N E`.

Conversely, a simplex of `N E` is a sequence of pairs of left and right
factors. Expand each pair and choose a shuffle. Different shuffles are the
vertices of a product of simplices; adjacent shuffles differ by commuting one
left absorption past one right absorption. The mixed `3`-simplices in the
interface supply exactly these commuting squares. Thus the choices form
contractible shuffle complexes, and forgetting the shuffle gives mutually
inverse subdivision equivalences after realization.

Equivalently, this is the elementary category-of-elements equivalence between
a two-sided bar construction and the Grothendieck construction of its
profunctor. The description above identifies all simplices and the
contractible fibers in the present nonzero convention.

## Thin interfaces

Call the interface thin when `E(F,B)` has at most one morphism between any two
objects. It is then the category of a finite poset, ordered by two-sided
factorization.

A crown in a finite poset is an induced even cycle

`u₁>l₁<u₂>l₂<⋯>l_r<u₁`, with `r≥2`,

whose displayed comparisons are the only comparisons among its vertices.

### Proposition 21(b)

If the interface is thin and its factorization poset has no crown, then

`H₁(L(F,B);ℤ)=0`.

**Status:** `proved/agent`.

### Proof

By part (a), it suffices to consider the order complex of the factorization
poset. Suppose its first homology is nonzero. Express a nonboundary integral
one-cycle as a sum of simple graph cycles and choose a nonboundary simple
cycle of minimal length.

It has no chord: a chord splits it into two shorter cycles, at least one of
which remains nonzero in homology. Three consecutive vertices cannot form a
chain, since that chain spans a `2`-simplex and replaces two edges by the
chord joining the endpoints, again shortening the cycle modulo a boundary.
Therefore the comparison directions around the cycle alternate. The cycle is
even, and chordlessness says that there are no other comparisons among its
vertices. It is an induced crown, contrary to the hypothesis.

## Structural interpretation

Propositions 20 and 21 reduce the interface gate to two cases.

1. **Thin case.** A nonzero `H₁` produces an induced factorization crown. The
   remaining representation-theoretic task is to turn this crown into an
   explicit band family or cleaving witness.
2. **Non-thin case.** Two different pairs of endpoint factors carry one cross
   morphism to the same larger cross morphism. Their equality is a competing
   factorization, hence a contour-type defect. The contour/support structure
   theory must classify and normalize it.

This is the desired meeting point of the homological and relation-functional
architectures. The scalar obstruction does not create a third independent
classification: after source-block decomposition it is controlled by crowns
and by the same competing factorizations already present in the contour gate.

It remains open to prove that representation-finiteness excludes every thin
interface crown and that the permitted non-thin interfaces reduce to the
ordinary, dumb-bell, diamond, and penny local configurations. Those are now
the load-bearing structural assertions.

